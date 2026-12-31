from __future__ import annotations

from typing import TYPE_CHECKING

# from .options import deathlink

from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, Rule, HasAny, HasGroup, CanReachRegion, CanReachLocation

from BaseClasses import CollectionState

if TYPE_CHECKING:
    from .world import DDSWorld


def set_all_rules(world: DDSWorld) -> None:
    # In order for AP to generate an item layout that is actually possible for the player to complete,
    # we need to define rules for our Entrances and Locations.
    # Note: Regions do not have rules, the Entrances connecting them do!
    # We'll do entrances first, then locations, and then finally we set our victory condition.

    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)

def set_all_entrance_rules(world: DDSWorld) -> None:
    # First, we need to actually grab our entrances. Luckily, there is a helper method for this.

    # the very basics are just
    # hack required for Concierge, Duvet, PGD, Starbucc, and flybynight
    # any form of damage is required for Hand (melee, gun, hack, vocations)

    
    canDamage = Has("Gun Unlock") | Has("Melee Unlock")
    canHack = Has("Terminal Unlock")

    level1 = world.get_entrance("Unlock Level 1")
    level2 = world.get_entrance("Unlock Level 2")
    level3 = world.get_entrance("Unlock Level 3")
    level4 = world.get_entrance("Unlock Level 4")
    level5 = world.get_entrance("Unlock Level 5")
    level6 = world.get_entrance("Unlock Level 6")
    level7 = world.get_entrance("Unlock Level 7")
    level8 = world.get_entrance("Unlock Level 8")
    level9 = world.get_entrance("Unlock Level 9")

    accessLevel1 = Has("Mission Level Up", 1)
    accessLevel2 = Has("Mission Level Up", 2)
    accessLevel3 = Has("Mission Level Up", 3)
    accessLevel4 = Has("Mission Level Up", 4)
    accessLevel5 = Has("Mission Level Up", 5) & canHack & canDamage
    accessLevel6 = Has("Mission Level Up", 6)
    accessLevel7 = Has("Mission Level Up", 7)
    accessLevel8 = Has("Mission Level Up", 8)
    accessLevel9 = Has("Mission Level Up", 9)



    world.set_rule(level1, accessLevel1)
    world.set_rule(level2, accessLevel2)
    world.set_rule(level3, accessLevel3)
    world.set_rule(level4, accessLevel4)
    world.set_rule(level5, accessLevel5)
    world.set_rule(level6, accessLevel6)
    world.set_rule(level7, accessLevel7)
    world.set_rule(level8, accessLevel8)
    world.set_rule(level9, accessLevel9)

    concierge = world.get_entrance("Unlock Concierge")
    hand = world.get_entrance("Unlock Hand")
    duvet = world.get_entrance("Unlock Duvet")
    starbucc = world.get_entrance("Unlock Starbucc")
    pgd = world.get_entrance("Unlock PGD")
    flybynight = world.get_entrance("Unlock xX_flybynight_Xx")
    angel = world.get_entrance("Unlock Angel")

    conciergeOpen = Has("The Concierge Unlock")
    handOpen = Has("The Hand Unlock")
    duvetOpen = Has("Duvet Unlock")
    starbuccOpen = Has("Starbucc Unlock")
    pgdOpen = Has("PGD Unlock")
    flybynightOpen = Has("xX_flybynight_Xx Unlock")
    angelOpen = Has("Angel Unlock")

    world.set_rule(concierge, conciergeOpen)
    world.set_rule(hand, handOpen)
    world.set_rule(duvet, duvetOpen)
    world.set_rule(starbucc, starbuccOpen)
    world.set_rule(pgd, pgdOpen)
    world.set_rule(flybynight, flybynightOpen)
    world.set_rule(angel, angelOpen)

    con_lvl1 = world.get_entrance("Concierge Level 1")
    duv_lvl1 = world.get_entrance("Duvet Level 1")
    pgd_lvl1 = world.get_entrance("PGD Level 1")

    con_lvl2 = world.get_entrance("Concierge Level 2")

    con_lvl3 = world.get_entrance("Concierge Level 3")
    han_lvl3 = world.get_entrance("Hand Level 3")
    ang_lvl3 = world.get_entrance("Angel Level 3")

    con_lvl4 = world.get_entrance("Concierge Level 4")
    han_lvl4 = world.get_entrance("Hand Level 4")
    duv_lvl4 = world.get_entrance("Duvet Level 4")
    ang_lvl4 = world.get_entrance("Angel Level 4")

    con_lvl5 = world.get_entrance("Concierge Level 5")
    duv_lvl5 = world.get_entrance("Duvet Level 5")
    sta_lvl5 = world.get_entrance("Starbucc Level 5")
    fly_lvl5 = world.get_entrance("xX_flybynight_Xx Level 5")
    ang_lvl5 = world.get_entrance("Angel Level 5")

    con_lvl6 = world.get_entrance("Concierge Level 6")
    sta_lvl6 = world.get_entrance("Starbucc Level 6")

    con_lvl7 = world.get_entrance("Concierge Level 7")
    sta_lvl7 = world.get_entrance("Starbucc Level 7")

    con_lvl8 = world.get_entrance("Concierge Level 8")
    pgd_lvl8 = world.get_entrance("PGD Level 8")

    ang_lvl9 = world.get_entrance("Angel Level 9")

    world.set_rule(con_lvl1, CanReachRegion("Concierge Missions") & CanReachRegion("Mission Level 1"))
    world.set_rule(duv_lvl1, CanReachRegion("Duvet Missions") & CanReachRegion("Mission Level 1"))
    world.set_rule(pgd_lvl1, CanReachRegion("PGD Missions") & CanReachRegion("Mission Level 1"))

    world.set_rule(con_lvl2, CanReachRegion("Concierge Missions") & CanReachRegion("Mission Level 2"))

    world.set_rule(con_lvl3, CanReachRegion("Concierge Missions") & CanReachRegion("Mission Level 3"))
    world.set_rule(han_lvl3, CanReachRegion("Hand Missions") & CanReachRegion("Mission Level 3"))
    world.set_rule(ang_lvl3, CanReachRegion("Angel Missions") & CanReachRegion("Mission Level 3"))

    world.set_rule(con_lvl4, CanReachRegion("Concierge Missions") & CanReachRegion("Mission Level 4"))
    world.set_rule(han_lvl4, CanReachRegion("Hand Missions") & CanReachRegion("Mission Level 4"))
    world.set_rule(duv_lvl4, CanReachRegion("Duvet Missions") & CanReachRegion("Mission Level 4"))
    world.set_rule(ang_lvl4, CanReachRegion("Angel Missions") & CanReachRegion("Mission Level 4"))

    world.set_rule(con_lvl5, CanReachRegion("Concierge Missions") & CanReachRegion("Mission Level 5"))
    world.set_rule(duv_lvl5, CanReachRegion("Duvet Missions") & CanReachRegion("Mission Level 5"))
    world.set_rule(sta_lvl5, CanReachRegion("Starbucc Missions") & CanReachRegion("Mission Level 5"))
    world.set_rule(fly_lvl5, CanReachRegion("xX_flybynight_Xx Missions") & CanReachRegion("Mission Level 5"))
    world.set_rule(ang_lvl5, CanReachRegion("Angel Missions") & CanReachRegion("Mission Level 5"))

    world.set_rule(con_lvl6, CanReachRegion("Concierge Missions") & CanReachRegion("Mission Level 6"))
    world.set_rule(sta_lvl6, CanReachRegion("Starbucc Missions") & CanReachRegion("Mission Level 6"))

    world.set_rule(con_lvl7, CanReachRegion("Concierge Missions") & CanReachRegion("Mission Level 7"))
    world.set_rule(sta_lvl7, CanReachRegion("Starbucc Missions") & CanReachRegion("Mission Level 7"))

    world.set_rule(con_lvl8, CanReachRegion("Concierge Missions") & CanReachRegion("Mission Level 8"))
    world.set_rule(pgd_lvl8, CanReachRegion("PGD Missions") & CanReachRegion("Mission Level 8"))

    world.set_rule(ang_lvl9, CanReachRegion("Angel Missions") & CanReachRegion("Mission Level 9"))


    # can_Hack = Has("Terminal Unlock")
    # can_Kill = HasAny("Gun Unlock","Melee Unlock")
    # world.set_rule(gun_Unlock, can_Kill)
    # world.set_rule(hack_Unlock, can_Hack)


def set_all_location_rules(world: DDSWorld) -> None:
    canComplete = CanReachLocation("CHAMPION")
    victory_con = world.get_location("Testing Complete")
    testing_Conditions = HasGroup("Vocations", 3) & canComplete
    world.set_rule(victory_con, testing_Conditions)

def set_completion_condition(world: DDSWorld) -> None:
    # In our case, we went for the Victory event design pattern (see create_events() in locations.py).
    # So lets undo what we just did, and instead set the completion condition to:
    world.set_completion_rule(Has("Victory"))