from collections.abc import Mapping
from typing import (Any, ClassVar, Dict, Set, TYPE_CHECKING)

# Imports of base Archipelago modules must be absolute.
from worlds.AutoWorld import World



# Imports of your world's files must be relative.
from . import items, locations, options, regions, rules, webworld

class CornerpondWorld(World):
    """
    Cornerpond is an idle fishing game on the corner of your desktop.
    Catch fish, buy upgrades and cosmetics, and see what happens.
    """

    # The docstring should contain a description of the game, to be displayed on the WebHost.

    # You must override the "game" field to say the name of the game.
    game = "Cornerpond"

    # The WebWorld is a definition class that governs how this world will be displayed on the website.
    web = webworld.CornerpondWebWorld()

    # This is how we associate the options defined in our options.py with our world.
    options_dataclass = options.CornerpondOptions
    options: options.CornerpondOptions  # Common mistake: This has to be a colon (:), not an equals sign (=).

    # Our world class must have a static location_name_to_id and item_name_to_id defined.
    # We define these in regions.py and items.py respectively, so we just set them here.
    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_to_id = items.ITEM_NAME_TO_ID

    # There is always one region that the generator starts from & assumes you can always go back to.
    # This defaults to "Menu", but you can change it by overriding origin_region_name.
    origin_region_name = "Lake"


    # Define item groups in items.py and populate them accordingly here.

    # Our world class must have certain functions ("steps") that get called during generation.
    # The main ones are: create_regions, set_rules, create_items.
    # For better structure and readability, we put each of these in their own file.
    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    location_name_groups: ClassVar[Dict[str, Set[str]]] = {
        "Lake Fish": locations.lakeFishLocations,
        "Beach Fish": locations.beachFishLocations,
        "Arctic Fish": locations.arcticFishLocations,
        "Catacombs Fish": locations.catacombFishLocations,
        "Sky Fish": locations.skyFishLocations,
        "Cosmos Fish": locations.cosmicFishLocations,
        "Secret Fish": locations.secretFishLocations,
        "Rank S+": locations.rankSPlus,
        "Rank S": locations.rankS,
        "Rank A": locations.rankA,
        "Rank B": locations.rankB,
        "Rank C": locations.rankC,
        "Rank D": locations.rankD,
        "Rank E": locations.rankE,
        "Unranked": locations.rankNone,

    }

    def set_rules(self) -> None:
        rules.set_all_rules(self)

    def create_items(self) -> None:
        items.create_all_items(self)

    # Our world class must also have a create_item function that can create any one of our items by name at any time.
    # We also put this in a different file, the same one that create_items is in.
    def create_item(self, name: str) -> items.CornerpondItem:
        return items.create_item_with_correct_classification(self, name)

    # For features such as item links and panic-method start inventory, AP may ask your world to create extra filler.
    # The way it does this is by calling get_filler_item_name.
    # For this purpose, your world *must* have at least one infinitely repeatable item (usually filler).
    # You must override this function and return this infinitely repeatable item's name.
    # In our case, we defined a function called get_random_filler_item_name for this purpose in our items.py.
    def get_filler_item_name(self) -> str:
        return items.get_random_filler_item_name(self)

    # There may be data that the game client will need to modify the behavior of the game.
    # This is what slot_data exists for. Upon every client connection, the slot's slot_data is sent to the client.
    # slot_data is just a dictionary using basic types, that will be converted to json when sent to the client.
    # UT Support, hopefully?
    def fill_slot_data(self) -> Mapping[str, Any]:
        return {
            "options": self.options.as_dict('fish_locations', 'total_ducks', 'require_ducks',
                                            'secrets_enabled', 'money_exp', 'region_unlock'),
        }