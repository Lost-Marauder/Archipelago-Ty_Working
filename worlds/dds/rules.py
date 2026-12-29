from __future__ import annotations

from typing import TYPE_CHECKING

# from .options import deathlink

from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, Rule, HasAny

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
    gun_Unlock = world.get_entrance("Apartment to Gun")
    hack_Unlock = world.get_entrance("Apartment to Hack")
    stupid_Unlock = world.get_entrance("Stupid")

    is_Stupid = Has("Apartment Key")
    can_Hack = Has("Terminal Unlock")
    can_Kill = HasAny("Gun Unlock","Melee Unlock")
    world.set_rule(gun_Unlock, can_Kill)
    world.set_rule(hack_Unlock, can_Hack)
    world.set_rule(stupid_Unlock, is_Stupid)

def set_all_location_rules(world: DDSWorld) -> None:

    victory_con = world.get_location("Testing Complete")
    testing_Conditions = HasAll("Jester", "Technician", "Chronomancer")
    world.set_rule(victory_con, testing_Conditions)

def set_completion_condition(world: DDSWorld) -> None:
    # In our case, we went for the Victory event design pattern (see create_events() in locations.py).
    # So lets undo what we just did, and instead set the completion condition to:
    world.set_completion_rule(Has("Victory"))