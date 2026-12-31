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
    # Hand or Neither
    "ADVANCED ASSIGNMENT": 107,
    "SHOPPING MALL": 108,
    "SWAMP OP": 109,
    # Choose Concierge
    "NEGOTIATION FAILURE": 110,
    "PRISON BREAK": 111,
    "HOSTILE TAKEOVER": 112,

    "I NEED YOU": 113,
    "CHAMPION": 114,
    "THE CLIMB": 115,
    "VACATION": 116,
    # Might need to convert this to an event for UT compatibility.

    # Hand
    "OPTIONAL ASSIGNMENT": 201,
    "DESERT OP": 202,
    "PEST CONTROL": 203,

    # Duvet
    "DEEP DIVE": 301,
    "APARTMENT": 302,
    "GO TIME BABY": 303,
    "OPPORTUNITY": 304,
    # "PARTY TIME": 305,
    "GO TIME": 306,

    # Starbucc
    "A TASTE": 401,
    "ORGANIC SECTOR": 402,
    "BELLAGAMBA": 403,
    "EMPLOYEE SOCIAL 2": 404,
    "STARBUCC RECOVERY": 405,
    "FRIENDS FOREVER": 406,
    # "ARMED ROBBERY": 407,
    # "COFFEE HOUR": 408,

    # Procedural Generation
    "TEST 1": 501,
    "TEST 2": 502,
    "TEST 3": 503,
    "INVITATION": 504,

    # flybynight
    "OOPS LOST MY PACKAGE": 601,

    # Angel
    "OUTPOST RECOVERY": 701,
    "CRITICAL STRUCTURE": 702,
    "GIVE AND TAKE": 703,
    "EXODUS": 704,

    # Chiplet Pickups, chipups if you will.
    # Apartment Pickups
    "APARTMENT: CHIPLET 1": 9990,
    "APARTMENT: CHIPLET 2": 9991,
    # "APARTMENT: CHIPLET 3": 9992,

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
    # "GO TIME BABY: CHIPLET": 3030,
    # "OPPORTUNITY: CHIPLET 1": 3040,
    # "OPPORTUNITY: CHIPLET 2": 3041,
    # "OPPORTUNITY: CHIPLET 3": 3042,
    # "OPPORTUNITY: CHIPLET 4": 3043,

    # Starbucc
    # "A TASTE: CHIPLET": 4010,
    # "ORGANIC SECTOR: CHIPLET": 4020,
    # "BELLAGAMBA: CHIPLET": 4030,
    # "STARBUCC RECOVERY: CHIPLET": 4050,
    # "FRIENDS FOREVER: CHIPLET": 4060,
    # "ARMED ROBBERY: CHIPLET": 4070,
    # "COFFEE HOUR: CHIPLET": 4080,

    # PGD
    # "TEST 1: CHIPLET": 5010,
    # "TEST 2: CHIPLET": 5020,
    # "TEST 3: CHIPLET": 5030,
    # "INVITATION: CHIPLET": 5040,

    # flybynight
    # "OOPS LOST MY PACKAGE: CHIPLET 1": 6010,
    # "OOPS LOST MY PACKAGE: CHIPLET 2": 6011,

    # Angel
    # "OUTPOST RECOVERY: CHIPLET": 7010,
    # "CRITICAL STRUCTURE: CHIPLET": 7020,
    # "GIVE AND TAKE: CHIPLET": 7030,
    # "EXODUS: CHIPLET": 7040,
}
    # Add location groups for each mission set, and chiplets.

    # Group by questline time.
concierge_questline = {
    # Concierge
    "OFF SITE TASK": 101,
    "ABANDONED SITE": 102,
    "ON SITE TASK": 103,
    "MOVING TARGET": 104,
    "CABIN IN THE WOODS": 105,
    "MALICIOUS EMAILS": 106,
    # Hand or Neither
    "ADVANCED ASSIGNMENT": 107,
    "SHOPPING MALL": 108,
    "SWAMP OP": 109,
    # Choose Concierge
    "NEGOTIATION FAILURE": 110,
    "PRISON BREAK": 111,
    "HOSTILE TAKEOVER": 112,

    "I NEED YOU": 113,
    "CHAMPION": 114,
    "THE CLIMB": 115,
    "VACATION": 116,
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
}

hand_questline = {
    "OPTIONAL ASSIGNMENT": 201,
    "DESERT OP": 202,
    "PEST CONTROL": 203,
    # "OPTIONAL ASSIGNMENT: CHIPLET": 2010,
    # "PEST CONTROL: CHIPLET": 2030,
}

duvet_questline = {
    "DEEP DIVE": 301,
    "APARTMENT": 302,
    "GO TIME BABY": 303,
    "OPPORTUNITY": 304,
    # "PARTY TIME": 305,
    "GO TIME": 306,
    # "DEEP DIVE: CHIPLET 1": 3010,
    # "DEEP DIVE: CHIPLET 2": 3011,
    # "GO TIME BABY: CHIPLET": 3030,
    # "OPPORTUNITY: CHIPLET 1": 3040,
    # "OPPORTUNITY: CHIPLET 2": 3041,
    # "OPPORTUNITY: CHIPLET 3": 3042,
    # "OPPORTUNITY: CHIPLET 4": 3043,
}

starbucc_questline = {
    "A TASTE": 401,
    "ORGANIC SECTOR": 402,
    "BELLAGAMBA": 403,
    "EMPLOYEE SOCIAL 2": 404,
    "STARBUCC RECOVERY": 405,
    "FRIENDS FOREVER": 406,
    # "ARMED ROBBERY": 407,
    # "COFFEE HOUR": 408,
    # "A TASTE: CHIPLET": 4010,
    # "ORGANIC SECTOR: CHIPLET": 4020,
    # "BELLAGAMBA: CHIPLET": 4030,
    # "STARBUCC RECOVERY: CHIPLET": 4050,
    # "FRIENDS FOREVER: CHIPLET": 4060,
    # "ARMED ROBBERY: CHIPLET": 4070,
    # "COFFEE HOUR: CHIPLET": 4080,
}

pgd_questline = {
    "TEST 1": 501,
    "TEST 2": 502,
    "TEST 3": 503,
    "INVITATION": 504,
    # "TEST 1: CHIPLET": 5010,
    # "TEST 2: CHIPLET": 5020,
    # "TEST 3: CHIPLET": 5030,
    # "INVITATION: CHIPLET": 5040,
}

flybynight_questline = {
    "OOPS LOST MY PACKAGE": 601,
    # "OOPS LOST MY PACKAGE: CHIPLET 1": 6010,
    # "OOPS LOST MY PACKAGE: CHIPLET 2": 6011,
}

angel_questline = {
    "OUTPOST RECOVERY": 701,
    "CRITICAL STRUCTURE": 702,
    "GIVE AND TAKE": 703,
    "EXODUS": 704,
    # "OUTPOST RECOVERY: CHIPLET": 7010,
    # "CRITICAL STRUCTURE: CHIPLET": 7020,
    # "GIVE AND TAKE: CHIPLET": 7030,
    # "EXODUS: CHIPLET": 7040,
}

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
        ["APARTMENT: CHIPLET 1", "APARTMENT: CHIPLET 2"]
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
