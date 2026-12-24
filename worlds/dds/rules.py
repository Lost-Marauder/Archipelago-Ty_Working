from __future__ import annotations

from typing import TYPE_CHECKING

from .options import RegionUnlock, FishCatchMode

from BaseClasses import CollectionState
from worlds.generic.Rules import add_rule, set_rule

if TYPE_CHECKING:
    from .world import CornerpondWorld


def set_all_rules(world: CornerpondWorld) -> None:
    # In order for AP to generate an item layout that is actually possible for the player to complete,
    # we need to define rules for our Entrances and Locations.
    # Note: Regions do not have rules, the Entrances connecting them do!
    # We'll do entrances first, then locations, and then finally we set our victory condition.

    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)

def set_all_entrance_rules(world: CornerpondWorld) -> None:
    # First, we need to actually grab our entrances. Luckily, there is a helper method for this.
    gun_Unlock = world.get_entrance("Base to Gun")
    hack_Unlock = world.get_entrance("Base to Hack")

    set_rule(gun_Unlock,
             lambda state: state.has("Gun Unlocked", world.player))
    set_rule(hack_Unlock,
             lambda state: state.has("Hack Unlocked", world.player))

def set_all_location_rules(world: CornerpondWorld) -> None:


    victory_con = world.get_location("Collected All Duckies")
    add_rule(victory_con, lambda state: state.has("Rubber Ducky", world.player, world.reqducks))


def set_completion_condition(world: CornerpondWorld) -> None:
    # In our case, we went for the Victory event design pattern (see create_events() in locations.py).
    # So lets undo what we just did, and instead set the completion condition to:
    world.multiworld.completion_condition[world.player] = lambda state: state.has("Victory", world.player)