from __future__ import annotations

import re

from typing import (ClassVar, Dict, Set, TYPE_CHECKING)

from BaseClasses import ItemClassification, Location

from . import items, location_groups

if TYPE_CHECKING:
    from .world import DDSWorld

LOCATION_NAME_TO_ID = {}

LOCATION_NAME_TO_ID.update(location_groups.tutorial_and_apartment)
LOCATION_NAME_TO_ID.update(location_groups.concierge_questline)
LOCATION_NAME_TO_ID.update(location_groups.hand_questline)
LOCATION_NAME_TO_ID.update(location_groups.duvet_questline)
LOCATION_NAME_TO_ID.update(location_groups.starbucc_questline)
LOCATION_NAME_TO_ID.update(location_groups.pgd_questline)
LOCATION_NAME_TO_ID.update(location_groups.flybynight_questline)
LOCATION_NAME_TO_ID.update(location_groups.angel_questline)
LOCATION_NAME_TO_ID.update(location_groups.tutorial_and_apartment)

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
    con_lvl1 = world.get_region("Concierge Level 1")
    duv_lvl1 = world.get_region("Duvet Level 1")
    pgd_lvl1 = world.get_region("PGD Level 1")
    con_lvl2 = world.get_region("Concierge Level 2")
    con_lvl3 = world.get_region("Concierge Level 3")
    han_lvl3 = world.get_region("Hand Level 3")
    ang_lvl3 = world.get_region("Angel Level 3")
    con_lvl4 = world.get_region("Concierge Level 4")
    han_lvl4 = world.get_region("Hand Level 4")
    duv_lvl4 = world.get_region("Duvet Level 4")
    ang_lvl4 = world.get_region("Angel Level 4")
    con_lvl5 = world.get_region("Concierge Level 5")
    duv_lvl5 = world.get_region("Duvet Level 5")
    sta_lvl5 = world.get_region("Starbucc Level 5")
    fly_lvl5 = world.get_region("xX_flybynight_Xx Level 5")
    ang_lvl5 = world.get_region("Angel Level 5")
    con_lvl6 = world.get_region("Concierge Level 6")
    sta_lvl6 = world.get_region("Starbucc Level 6")
    con_lvl7 = world.get_region("Concierge Level 7")
    sta_lvl7 = world.get_region("Starbucc Level 7")
    con_lvl8 = world.get_region("Concierge Level 8")
    pgd_lvl8 = world.get_region("PGD Level 8")
    ang_lvl9 = world.get_region("Angel Level 9")

    apartment_locations = get_location_names_with_ids(
        ["TUTORIAL: CHIPLET 1", "TUTORIAL: CHIPLET 2", "TUTORIAL: CHIPLET 3",
         "APARTMENT: FLOOR CHIPLET", "APARTMENT: SHOWER CHIPLET", "APARTMENT: DAEMONS CHIPLET"]
    )
    apartment.add_locations(apartment_locations, DDSLocation)
    con_lvl1_locations = get_location_names_with_ids(
        ["OFF SITE TASK", "THE CLIMB"]
    )
    con_lvl1.add_locations(con_lvl1_locations, DDSLocation)
    duv_lvl1_locations = get_location_names_with_ids(
        ["GO TIME BABY"]
    )
    duv_lvl1.add_locations(duv_lvl1_locations, DDSLocation)
    pgd_lvl1_locations = get_location_names_with_ids(
        ["TEST 1", "TEST 2", "TEST 3"]
    )
    pgd_lvl1.add_locations(pgd_lvl1_locations, DDSLocation)
    con_lvl2_locations = get_location_names_with_ids(
        ["ABANDONED SITE", "ON SITE TASK"]
    )
    con_lvl2.add_locations(con_lvl2_locations, DDSLocation)
    con_lvl3_locations = get_location_names_with_ids(
        ["MOVING TARGET", "CABIN IN THE WOODS"]
    )
    con_lvl3.add_locations(con_lvl3_locations, DDSLocation)
    han_lvl3_locations = get_location_names_with_ids(
        ["OPTIONAL ASSIGNMENT"]
    )
    han_lvl3.add_locations(han_lvl3_locations, DDSLocation)
    ang_lvl3_locations = get_location_names_with_ids(
        ["OUTPOST RECOVERY"]
    )
    ang_lvl3.add_locations(ang_lvl3_locations, DDSLocation)
    con_lvl4_locations = get_location_names_with_ids(
        ["MALICIOUS EMAILS"]
    )
    con_lvl4.add_locations(con_lvl4_locations, DDSLocation)
    han_lvl4_locations = get_location_names_with_ids(
        ["DESERT OP", "PEST CONTROL"]
    )
    han_lvl4.add_locations(han_lvl4_locations, DDSLocation)
    duv_lvl4_locations = get_location_names_with_ids(
        ["DEEP DIVE", "APARTMENT", "OPPORTUNITY"]
    )
    duv_lvl4.add_locations(duv_lvl4_locations, DDSLocation)
    ang_lvl4_locations = get_location_names_with_ids(
        ["EXODUS"]
    )
    ang_lvl4.add_locations(ang_lvl4_locations, DDSLocation)
    con_lvl5_locations = get_location_names_with_ids(
        ["ADVANCED ASSIGNMENT", "SHOPPING MALL", "NEGOTIATION FAILURE",
         "PRISON BREAK"]
    )
    con_lvl5.add_locations(con_lvl5_locations, DDSLocation)
    duv_lvl5_locations = get_location_names_with_ids(
        ["GO TIME"]
    )
    duv_lvl5.add_locations(duv_lvl5_locations, DDSLocation)
    sta_lvl5_locations = get_location_names_with_ids(
        ["A TASTE"]
    )
    sta_lvl5.add_locations(sta_lvl5_locations, DDSLocation)
    fly_lvl5_locations = get_location_names_with_ids(
        ["OOPS LOST MY PACKAGE"]
    )
    fly_lvl5.add_locations(fly_lvl5_locations, DDSLocation)
    ang_lvl5_locations = get_location_names_with_ids(
        ["CRITICAL STRUCTURE"]
    )
    ang_lvl5.add_locations(ang_lvl5_locations, DDSLocation)
    con_lvl6_locations = get_location_names_with_ids(
        ["HOSTILE TAKEOVER"]
    )
    con_lvl6.add_locations(con_lvl6_locations, DDSLocation)
    sta_lvl6_locations = get_location_names_with_ids(
        ["ORGANIC SECTOR", "BELLAGAMBA",
         "STARBUCC RECOVERY", "FRIENDS FOREVER"]
    )
    sta_lvl6.add_locations(sta_lvl6_locations, DDSLocation)
    con_lvl7_locations = get_location_names_with_ids(
        ["I NEED YOU"]

    )
    con_lvl7.add_locations(con_lvl7_locations, DDSLocation)
    sta_lvl7_locations = get_location_names_with_ids(
        ["EMPLOYEE SOCIAL 2"]

    )
    sta_lvl7.add_locations(sta_lvl7_locations, DDSLocation)
    con_lvl8_locations = get_location_names_with_ids(
        ["CHAMPION"]
    )
    con_lvl8.add_locations(con_lvl8_locations, DDSLocation)
    pgd_lvl8_locations = get_location_names_with_ids(
        ["INVITATION"]
    )
    pgd_lvl8.add_locations(pgd_lvl8_locations, DDSLocation)
    ang_lvl9_locations = get_location_names_with_ids(
        ["GIVE AND TAKE"]
    )
    ang_lvl9.add_locations(ang_lvl9_locations, DDSLocation)


def create_events(world: DDSWorld) -> None:
    apartment = world.get_region("Apartment")
    apartment.add_event(
        "Testing Complete", "Victory", location_type=DDSLocation, item_type=items.DDSItem
    )
    # Remove Exodus and Champion as permanent locations, swap them in with events depending on victory condition in options