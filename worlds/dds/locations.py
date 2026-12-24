from __future__ import annotations

import re

from typing import (ClassVar, Dict, Set, TYPE_CHECKING)

from BaseClasses import ItemClassification, Location

from . import items

if TYPE_CHECKING:
    from .world import CornerpondWorld

from .names import locationnames

LOCATION_NAME_TO_ID = {
    # Main missions.
    "sushi": 1,
    "crispmission": 2,
    "paganmission": 3,
    "cabin": 4,
    "conciergedateemail": 5,
    "small_basement": 6,
    "dogmirrorshowdown": 7,
    "cloudofficemission": 8,
    "prisonbreak": 9,
    "compound": 10,
    "mall": 11,
    "angelmission2": 12,
    "train": 13,
    "ruins": 14,
    "acidrainoffice": 15,
    "lilies": 16,
    "maliciousemails": 17,
    "exodusmission": 18,
    "angelmission1": 19,

    # Completion missions, maybe.
    "theclimbmission ": 20,
    "debtendingemail":  21,
    "concierge_apartment_ending": 22,

    #'Events'. Doesn't seem Hammy knows what these are yet.
    # "meet starbucc": 31,
    # "starbucc bar meet": 32,
    # "ambush": 33,

    # Optional missions. Commented out until implementation.
    # "starbucc recovery": 40,
    # "duvetapartmentoffer": 41,
    # "starbucc mission jelly 2": 42,
    # "starbucc mission 1": 43,
    # "hackers": 44,
    # "desertop": 45,
    # "duvetwipedebt": 46,
    # "starbucc mission 2 hax": 47,
    # "devetrain": 48,
    # "pgdtest1": 49,
    # "duvetconsfortress": 50,
    # "starbucc mission 2 hack": 51,
    # "pgdtest2": 52,
    # "duvetchore": 53,
    # "starbucc coffee": 54,
    # "snowfield": 55,
    # "pgdtestfinal": 56,
    # "duvetsewer": 57,
    # "deeplab": 58,
    # "house": 59,
    # "duvetmparty": 60,
    # "museum mission": 61,
}


# Each Location instance must correctly report the "game" it belongs to.
# To make this simple, it is common practice to subclass the basic Location class and override the "game" field.
class DDSLocation(Location):
    game = "Deadeye Deepfake Simulacrum"


def create_all_locations(world: DDSWorld) -> None:
    create_regular_locations(world)
    create_events(world)


def create_regular_locations(world: DDSWorld) -> None:
    room = world.get_region("Room")
    gunSet = world.get_region("Gun Stuff")
    hackSet = world.get_region("Hack Stuff")


def create_events(world: CornerpondWorld) -> None:
    room = world.get_region("Room")
    room.add_event(
        "Testing Complete", "Victory", location_type=CornerpondLocation, item_type=items.CornerpondItem
    )
