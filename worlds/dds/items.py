from __future__ import annotations

import logging
import math
from typing import TYPE_CHECKING

from .options import RegionUnlock, FishCatchMode

from BaseClasses import Item, ItemClassification



if TYPE_CHECKING:
    from .world import DDSWorld

# Every item must have a unique integer ID associated with it.
# We will have a lookup from item name to ID here that, in world.py, we will import and bind to the world class.
# Even if an item doesn't exist on specific options, it must be present in this lookup.
ITEM_NAME_TO_ID = {
    "Gun Unlock": 1,
    "Hack Unlock": 2,
    "Infiltrator": 3,
    "Gunmeister": 4,
    "Acrobat": 5,
    "Medic": 6,
    "Technician": 7,
    "Chronomancer": 8,
    "Esper": 9,
    "Hacker": 10,
    "Empath": 11,
    "Knight": 12,
    "Necromancer": 13,
    "Jester": 14,
    "Health Upgrade": 15,
    "Ammo Upgrade": 16,
    "Hacking Upgrade": 17,
    "Ligma": 18,
}

# Items should have a defined default classification.
# In our case, we will make a dictionary from item name to classification.
DEFAULT_ITEM_CLASSIFICATIONS = {
    "Key": ItemClassification.progression,
    "Sword": ItemClassification.progression | ItemClassification.useful,  # Items can have multiple classifications.
    "Shield": ItemClassification.progression,
    "Hammer": ItemClassification.progression,
    "Health Upgrade": ItemClassification.useful,
    "Confetti Cannon": ItemClassification.filler,
    "Math Trap": ItemClassification.trap,
    "Gun Unlock": ItemClassification.progression | ItemClassification.useful,
    "Hack Unlock": ItemClassification.progression | ItemClassification.useful,
    "Infiltrator": ItemClassification.useful,
    "Gunmeister": ItemClassification.useful,
    "Acrobat": ItemClassification.useful,
    "Medic": ItemClassification.useful,
    "Technician": ItemClassification.useful,
    "Chronomancer": ItemClassification.useful,
    "Esper": ItemClassification.useful,
    "Hacker": ItemClassification.useful,
    "Empath": ItemClassification.useful,
    "Knight": ItemClassification.useful,
    "Necromancer": ItemClassification.useful,
    "Jester": ItemClassification.useful,
    "Health Upgrade": ItemClassification.filler,
    "Ammo Upgrade": ItemClassification.filler,
    "Hacking Upgrade": ItemClassification.filler,
    "Ligma": ItemClassification.filler,
}


# Each Item instance must correctly report the "game" it belongs to.
# To make this simple, it is common practice to subclass the basic Item class and override the "game" field.
class DDSItem(Item):
    game = "Deadeye Deepfake Simulacrum"


# Ontop of our regular itempool, our world must be able to create arbitrary amounts of filler as requested by core.
# To do this, it must define a function called world.get_filler_item_name(), which we will define in world.py later.
# For now, let's make a function that returns the name of a random filler item here in items.py.
def get_random_filler_item_name(world: DDSWorld) -> str:
    return "Ligma"


def create_item_with_correct_classification(world: DDSWorld, name: str) -> DDSItem:
    # Our world class must have a create_item() function that can create any of our items by name at any time.
    # So, we make this helper function that creates the item by name with the correct classification.
    # Note: This function's content could just be the contents of world.create_item in world.py directly,
    # but it seemed nicer to have it in its own function over here in items.py.
    classification = DEFAULT_ITEM_CLASSIFICATIONS[name]

    # It is perfectly normal and valid for an item's classification to differ based on the player's options.
    # In our case, Health Upgrades are only relevant to logic (and thus labeled as "progression") in hard mode.
    # Possible use case: Selecting preferred loadouts
    # if name == "Magnifying Glass" and world.options.secrets_enabled:
        classification = ItemClassification.progression
    return DDSItem(name, classification, ITEM_NAME_TO_ID[name], world.player)


def create_all_items(world: CornerpondWorld) -> None:

    itempool: list[Item] = [
        world.create_item("Wet Sockful of Pennies"),
        world.create_item("Someone's Lost Necklace"),
        world.create_item("Sunken Treasure")
    ]
    itempoolReserve = 3
    for l in range(9):
        itempool.append(world.create_item("Progressive Rod Power"))
        itempool.append(world.create_item("Progressive Orb Power"))
        itempoolReserve += 1
    for l in range(12):
        itempool.append(world.create_item("Progressive Fish Inventory"))
        itempool.append(world.create_item("Progressive Favorite Inventory"))
        itempoolReserve += 1
    for l in range(10):
        itempool.append(world.create_item("Progressive Bait Cap"))
        itempoolReserve += 1
    for l in range(6):
        itempool.append(world.create_item("Progressive Quests"))
        itempoolReserve += 1
    for l in range(4):
        itempool.append(world.create_item("Progressive Mouse Shop"))
        itempoolReserve += 1
    for l in range(7):
        itempool.append(world.create_item("Progressive Bait Unlock"))
        itempoolReserve += 1

    if world.options.shop_lock:
        itempool.append(world.create_item("Credit Card"))
        itempoolReserve += 1


    if world.options.secrets_enabled:
        itempool.append(world.create_item("Magnifying Glass"))
        itempoolReserve += 1
    if world.options.region_unlock == RegionUnlock.option_vanilla:
        for l in range(100):
            itempool.append(world.create_item("Progressive Level-Up"))
            itempoolReserve += 1
    elif world.options.region_unlock == RegionUnlock.option_progressive:
        for l in range(5):
            itempool.append(world.create_item("Progressive Region Access"))
            itempoolReserve += 1
    elif world.options.region_unlock == RegionUnlock.option_individual:
        itempool.append(world.create_item("Flip Flops")),
        itempool.append(world.create_item("Winter Coat")),
        itempool.append(world.create_item("Flashlight")),
        itempool.append(world.create_item("Parachute")),
        itempool.append(world.create_item("Spacesuit"))
        itempoolReserve += 5

    freePoolSpace = (len(world.multiworld.get_unfilled_locations(world.player))-itempoolReserve)

    world.reqducks = world.options.require_ducks.value
    world.totalducks = world.options.total_ducks.value

    if world.options.fish_locations == FishCatchMode.option_per_fish:
        if world.totalducks > freePoolSpace:
            print(len(world.multiworld.get_unfilled_locations(world.player)))
            world.totalducks = math.floor(freePoolSpace/2)

            logging.warning(
                f"!! Cornerpond Warning !! "
                f"{world.player_name} has more total worms set than locations left with the selected "
                f"fish location mode. Adjusting worm count to {world.totalducks}."
        )

    if world.reqducks > world.totalducks:
        world.reqducks = world.totalducks

        logging.warning(
            f"!! Cornerpond Warning !! "
            f"{world.player_name} has more worms set as required than exist. "
            f"Adjusting required worms to match total {world.reqducks}. Good luck!"
        )


    for w in range(world.totalducks):
        itempool.append(world.create_item("Rubber Ducky"))


    number_of_items = len(itempool)
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items
    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]

    world.multiworld.itempool += itempool
