from __future__ import annotations

import re

from typing import (ClassVar, Dict, Set, TYPE_CHECKING)

from BaseClasses import ItemClassification, Location

from . import items

if TYPE_CHECKING:
    from .world import DDSWorld

LOCATION_NAME_TO_ID = {
    # Concierge
    "OFF SITE TASK": 101,
    "ABANDONED SITE": 102,
    "ON SITE TASK": 103,
    "MOVING TARGET": 104,
    "CABIN IN THE WOODS": 105,
    "MALICIOUS EMAILS": 106,
    "ADVANCED ASSIGNMENT": 107,
    "SHOPPING MALL": 108,
    "SWAMP OP": 109,
    "I NEED YOU": 110,
    "CHAMPION": 111,
    "THE CLIMB": 112,
    "VACATION": 113,
    # Might need to convert this to an event for UT compatibility.
    # Hand
    "OPTIONAL ASSIGNMENT": 201,
    "DESERT OP": 202,
    "PEST CONTROL": 203,
    # Duvet
    # "DEEP DIVE": 301,
    # "GO TIME BABY": 302,
    # Starbucc
    "A TASTE": 401,
    "ORGANIC SECTOR": 402,
    "BELLAGAMBA": 403,

    # Chiplet Pickups, chipups if you will.
    # Concierge
    # "OFF SITE TASK: CHIPLET": 1010,
    # "ABANDONED SITE: CHIPLET": 1020,
    # "ON SITE TASK: CHIPLET": 1030,
    # "MOVING TARGET: CHIPLET": 1040,
    # "CABIN IN THE WOODS: CHIPLET": 1050,
    # "MALICIOUS EMAILS: CHIPLET": 1060,
    # "ADVANCED ASSIGNMENT: CHIPLET 1": 1070,
    # "ADVANCED ASSIGNMENT: CHIPLET 2": 1071,
    # "SHOPPING MALL: CHIPLET": 1080,
    # "SWAMP OP: CHIPLET": 1090,
    # "I NEED YOU: CHIPLET": 1100,
    # "CHAMPION: CHIPLET": 1110,
    # Might need to convert this to an event for UT compatibility.
    # Hand
    # "OPTIONAL ASSIGNMENT: CHIPLET": 2010,
    # "PEST CONTROL: CHIPLET": 2030,
    # Duvet
    # "DEEP DIVE: CHIPLET 1": 3010,
    # "DEEP DIVE: CHIPLET 2": 3011,
    # "GO TIME BABY: CHIPLET": 3020,

    # Starbucc
    # "A TASTE: CHIPLET": 4010,
    # "ORGANIC SECTOR: CHIPLET": 4020,
    # "BELLAGAMBA: CHIPLET": 4030,
}
    # Add location groups for each mission set, and chiplets.

# Each Location instance must correctly report the "game" it belongs to.
# To make this simple, it is common practice to subclass the basic Location class and override the "game" field.
class DDSLocation(Location):
    game = "Deadeye Deepfake Simulacrum"


def create_all_locations(world: DDSWorld) -> None:
    create_regular_locations(world)
    create_events(world)

def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}

def create_regular_locations(world: DDSWorld) -> None:
    apartment = world.get_region("Apartment")
    gunSet = world.get_region("Gun Stuff")
    hackSet = world.get_region("Hack Stuff")

    apartment_locations = get_location_names_with_ids(
         ["OFF SITE TASK", "ABANDONED SITE", "ON SITE TASK", "MOVING TARGET", "CABIN IN THE WOODS",
    "MALICIOUS EMAILS", "ADVANCED ASSIGNMENT", "SHOPPING MALL", "SWAMP OP", "I NEED YOU", "CHAMPION", "THE CLIMB", "VACATION"]
    )
    apartment.add_locations(apartment_locations, DDSLocation)
    gunSet_locations = get_location_names_with_ids(
        ["OPTIONAL ASSIGNMENT", "DESERT OP", "PEST CONTROL"]
    )
    gunSet.add_locations(gunSet_locations, DDSLocation)
    hackSet_locations = get_location_names_with_ids(
        ["A TASTE", "ORGANIC SECTOR", "BELLAGAMBA"]
    )
    hackSet.add_locations(hackSet_locations, DDSLocation)

def create_events(world: DDSWorld) -> None:
    apartment = world.get_region("Apartment")
    apartment.add_event(
        "Testing Complete", "Victory", location_type=DDSLocation, item_type=items.DDSItem
    )
