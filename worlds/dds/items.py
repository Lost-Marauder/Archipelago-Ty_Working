from __future__ import annotations

import logging
import math
from typing import TYPE_CHECKING

# from .options import RegionUnlock, FishCatchMode

from BaseClasses import Item, ItemClassification



if TYPE_CHECKING:
    from .world import DDSWorld

# Every item must have a unique integer ID associated with it.
# We will have a lookup from item name to ID here that, in world.py, we will import and bind to the world class.
# Even if an item doesn't exist on specific options, it must be present in this lookup.
ITEM_NAME_TO_ID = {
    "Gun Unlock": 1,
    "Terminal Unlock": 2,
    "Melee Unlock": 3,

    "Infiltrator": 11,
    "Gunmeister": 12,
    "Acrobat": 13,
    "Medic": 14,
    "Technician": 15,
    "Chronomancer": 16,
    "Esper": 17,
    "Hacker": 18,
    "Empath": 19,
    "Knight": 20,
    "Necromancer": 21,
    "Jester": 22,

    "The Concierge Unlock": 101,
    "The Hand Unlock": 102,
    "Duvet Unlock": 103,
    "PGD Unlock": 104,
    "Starbucc Unlock": 105,
    "xX_flybynight_Xx Unlock": 106,
    "Angel Unlock": 107,

    # "Progressive Concierge": 111,
    # "Progressive Hand": 112,
    # "Progressive Duvet": 113,
    # "Progressive Starbucc": 114,

    "Mission Level Up": 90,
    "Chiplet": 91,
    # "Ligma": 99,
}

vocation_unlock = {
    "Infiltrator": 11,
    "Gunmeister": 12,
    "Acrobat": 13,
    "Medic": 14,
    "Technician": 15,
    "Chronomancer": 16,
    "Esper": 17,
    "Hacker": 18,
    "Empath": 19,
    "Knight": 20,
    "Necromancer": 21,
    "Jester": 22,
}

quest_unlock = {
    "The Concierge Unlock": 101,
    "The Hand Unlock": 102,
    "Duvet Unlock": 103,
    "PGD Unlock": 104,
    "Starbucc Unlock": 105,
    "xX_flybynight_Xx Unlock": 106,
    "Angel Unlock": 107,
}

utility_unlock = {
    "Gun Unlock": 1,
    "Terminal Unlock": 2,
    "Melee Unlock": 3,
}


# Items should have a defined default classification.
# In our case, we will make a dictionary from item name to classification.
DEFAULT_ITEM_CLASSIFICATIONS = {
    "Gun Unlock": ItemClassification.progression | ItemClassification.useful,
    "Terminal Unlock": ItemClassification.progression | ItemClassification.useful,
    "Melee Unlock": ItemClassification.progression | ItemClassification.useful,
    "The Concierge Unlock": ItemClassification.progression,
    "The Hand Unlock": ItemClassification.progression,
    "Duvet Unlock": ItemClassification.progression,
    "Starbucc Unlock": ItemClassification.progression,
    "PGD Unlock": ItemClassification.progression,
    "xX_flybynight_Xx Unlock": ItemClassification.progression,
    "Angel Unlock": ItemClassification.progression,
    "Infiltrator": ItemClassification.progression,
    "Gunmeister": ItemClassification.progression,
    "Acrobat": ItemClassification.progression,
    "Medic": ItemClassification.progression,
    "Technician": ItemClassification.progression,
    "Chronomancer": ItemClassification.progression,
    "Esper": ItemClassification.progression,
    "Hacker": ItemClassification.progression,
    "Empath": ItemClassification.progression,
    "Knight": ItemClassification.progression,
    "Necromancer": ItemClassification.progression,
    "Jester": ItemClassification.progression,
    "Mission Level Up": ItemClassification.progression,
    "Chiplet": ItemClassification.filler,
}


# Each Item instance must correctly report the "game" it belongs to.
# To make this simple, it is common practice to subclass the basic Item class and override the "game" field.
class DDSItem(Item):
    game = "Deadeye Deepfake Simulacrum"


# Ontop of our regular itempool, our world must be able to create arbitrary amounts of filler as requested by core.
# To do this, it must define a function called world.get_filler_item_name(), which we will define in world.py later.
# For now, let's make a function that returns the name of a random filler item here in items.py.
def get_random_filler_item_name(world: DDSWorld) -> str:
    return "Chiplet"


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
    #    classification = ItemClassification.progression
    return DDSItem(name, classification, ITEM_NAME_TO_ID[name], world.player)


def create_all_items(world: DDSWorld) -> None:

    itempool: list[Item] = [
        world.create_item("Gun Unlock"),
        world.create_item("Terminal Unlock"),
        world.create_item("Melee Unlock"),
        world.create_item("The Concierge Unlock"),
        world.create_item("The Hand Unlock"),
        world.create_item("Duvet Unlock"),
        world.create_item("Starbucc Unlock"),
        world.create_item("PGD Unlock"),
        world.create_item("xX_flybynight_Xx Unlock"),
        world.create_item("Angel Unlock"),
        world.create_item("Infiltrator"),
        world.create_item("Gunmeister"),
        world.create_item("Acrobat"),
        world.create_item("Medic"),
        world.create_item("Technician"),
        world.create_item("Chronomancer"),
        world.create_item("Esper"),
        world.create_item("Hacker"),
        world.create_item("Empath"),
        world.create_item("Knight"),
        world.create_item("Necromancer"),
        world.create_item("Jester"),
    ]

    for l in range(9):
        itempool.append(world.create_item("Mission Level Up"))

    number_of_items = len(itempool)

    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))

    # Now, we just subtract the number of items from the number of locations to get the number of empty item slots.
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items

    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]

    world.multiworld.itempool += itempool