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
    lake_to_beach = world.get_entrance("Lake to Beach")
    lake_to_arctic = world.get_entrance("Lake to Arctic")
    lake_to_catacombs = world.get_entrance("Lake to Catacombs")
    lake_to_sky = world.get_entrance("Lake to Sky")
    lake_to_cosmos = world.get_entrance("Lake to Cosmos")
    lake_to_shop = world.get_entrance("Lake to Shop")


    # An access rule is a function. We can define this function like any other function.
    # This function must accept exactly one parameter: A "CollectionState".
    # A CollectionState describes the current progress of the players in the multiworld, i.e. what items they have,
    # which regions they've reached, etc.
    # In an access rule, we can ask whether the player has a collected a certain item.
    # We can do this via the state.has(...) function.
    # This function takes an item name, a player number, and an optional count parameter (more on that below)
    # Since a rule only takes a CollectionState parameter, but we also need the player number in the state.has call,
    # our function needs to be locally defined so that it has access to the player number from the outer scope.
    # In our case, we are inside a function that has access to the "world" parameter, so we can use world.player.

    # Because the function has to be defined locally, most worlds prefer the lambda syntax.
    set_rule(lake_to_shop,
             lambda state: state.has("Credit Card", world.player))
    if world.options.region_unlock == RegionUnlock.option_vanilla:
        # If you have multiple conditions, you can obviously chain them via "or" or "and".
        # However, there are also the nice helper functions "state.has_any" and "state.has_all".
        set_rule(lake_to_beach,
                 lambda state: state.has("Progressive Level-Up", world.player, 19))
        set_rule(lake_to_arctic,
                 lambda state: state.has("Progressive Level-Up", world.player, 39))
        set_rule(lake_to_catacombs,
                 lambda state: state.has("Progressive Level-Up", world.player, 49))
        set_rule(lake_to_sky,
                 lambda state: state.has("Progressive Level-Up", world.player, 79))
        set_rule(lake_to_cosmos,
                 lambda state: state.has("Progressive Level-Up", world.player, 99))

    elif world.options.region_unlock == RegionUnlock.option_progressive:
        set_rule(lake_to_beach,
                 lambda state:state.has("Progressive Region Access", world.player, 1))
        set_rule(lake_to_arctic,
                 lambda state: state.has("Progressive Region Access", world.player, 2))
        set_rule(lake_to_catacombs,
                 lambda state: state.has("Progressive Region Access", world.player, 3))
        set_rule(lake_to_sky,
                 lambda state: state.has("Progressive Region Access", world.player, 4))
        set_rule(lake_to_cosmos,
                 lambda state: state.has("Progressive Region Access", world.player, 5))

    elif world.options.region_unlock == RegionUnlock.option_individual:
        set_rule(lake_to_beach,
                 lambda state: state.has("Flip Flops", world.player))
        set_rule(lake_to_arctic,
                 lambda state: state.has("Winter Coat", world.player))
        set_rule(lake_to_catacombs,
                 lambda state: state.has("Flashlight", world.player))
        set_rule(lake_to_sky,
                 lambda state: state.has("Parachute", world.player))
        set_rule(lake_to_cosmos,
                 lambda state: state.has("Spacesuit", world.player))

    if world.options.fish_locations == FishCatchMode.option_per_rank:
        lake_to_s_plus = world.get_entrance("Lake Rank S+")
        lake_to_s = world.get_entrance("Lake Rank S")
        lake_to_a = world.get_entrance("Lake Rank A")
        lake_to_b = world.get_entrance("Lake Rank B")
        lake_to_c = world.get_entrance("Lake Rank C")
        lake_to_d = world.get_entrance("Lake Rank D")
        lake_to_e = world.get_entrance("Lake Rank E")

        beach_to_s_plus = world.get_entrance("Beach Rank S+")
        beach_to_s = world.get_entrance("Beach Rank S")
        beach_to_a = world.get_entrance("Beach Rank A")
        beach_to_b = world.get_entrance("Beach Rank B")
        beach_to_c = world.get_entrance("Beach Rank C")
        beach_to_d = world.get_entrance("Beach Rank D")
        beach_to_e = world.get_entrance("Beach Rank E")

        arctic_to_s_plus = world.get_entrance("Arctic Rank S+")
        arctic_to_s = world.get_entrance("Arctic Rank S")
        arctic_to_a = world.get_entrance("Arctic Rank A")
        arctic_to_b = world.get_entrance("Arctic Rank B")
        arctic_to_c = world.get_entrance("Arctic Rank C")
        arctic_to_d = world.get_entrance("Arctic Rank D")
        arctic_to_e = world.get_entrance("Arctic Rank E")

        catacombs_to_s_plus = world.get_entrance("Catacombs Rank S+")
        catacombs_to_s = world.get_entrance("Catacombs Rank S")
        catacombs_to_a = world.get_entrance("Catacombs Rank A")
        catacombs_to_b = world.get_entrance("Catacombs Rank B")
        catacombs_to_c = world.get_entrance("Catacombs Rank C")
        catacombs_to_d = world.get_entrance("Catacombs Rank D")
        catacombs_to_e = world.get_entrance("Catacombs Rank E")

        sky_to_s_plus = world.get_entrance("Sky Rank S+")
        sky_to_s = world.get_entrance("Sky Rank S")
        sky_to_a = world.get_entrance("Sky Rank A")
        sky_to_b = world.get_entrance("Sky Rank B")
        sky_to_c = world.get_entrance("Sky Rank C")
        sky_to_d = world.get_entrance("Sky Rank D")
        sky_to_e = world.get_entrance("Sky Rank E")

        cosmos_to_s_plus = world.get_entrance("Cosmos Rank S+")
        cosmos_to_s = world.get_entrance("Cosmos Rank S")
        cosmos_to_a = world.get_entrance("Cosmos Rank A")
        cosmos_to_b = world.get_entrance("Cosmos Rank B")
        cosmos_to_c = world.get_entrance("Cosmos Rank C")
        cosmos_to_d = world.get_entrance("Cosmos Rank D")
        cosmos_to_e = world.get_entrance("Cosmos Rank E")


        set_rule(lake_to_e, lambda state: state.can_reach_region("Lake", world.player))
        set_rule(lake_to_d, lambda state: state.has("Progressive Bait Unlock", world.player, 1))
        set_rule(lake_to_c, lambda state: state.has("Progressive Bait Unlock", world.player, 2))
        set_rule(lake_to_b, lambda state: state.has("Progressive Bait Unlock", world.player, 3))
        set_rule(lake_to_a, lambda state: state.has("Progressive Bait Unlock", world.player, 4))
        set_rule(lake_to_s, lambda state: state.has("Progressive Bait Unlock", world.player, 5))
        set_rule(lake_to_s_plus, lambda state: state.has("Progressive Bait Unlock", world.player, 6))

        set_rule(beach_to_e, lambda state: state.can_reach_region("Beach", world.player))
        set_rule(beach_to_d, lambda state: state.has("Progressive Bait Unlock", world.player, 1))
        set_rule(beach_to_c, lambda state: state.has("Progressive Bait Unlock", world.player, 2))
        set_rule(beach_to_b, lambda state: state.has("Progressive Bait Unlock", world.player, 3))
        set_rule(beach_to_a, lambda state: state.has("Progressive Bait Unlock", world.player, 4))
        set_rule(beach_to_s, lambda state: state.has("Progressive Bait Unlock", world.player, 5))
        set_rule(beach_to_s_plus, lambda state: state.has("Progressive Bait Unlock", world.player, 6))

        set_rule(arctic_to_e, lambda state: state.can_reach_region("Arctic", world.player))
        set_rule(arctic_to_d, lambda state: state.has("Progressive Bait Unlock", world.player, 1))
        set_rule(arctic_to_c, lambda state: state.has("Progressive Bait Unlock", world.player, 2))
        set_rule(arctic_to_b, lambda state: state.has("Progressive Bait Unlock", world.player, 3))
        set_rule(arctic_to_a, lambda state: state.has("Progressive Bait Unlock", world.player, 4))
        set_rule(arctic_to_s, lambda state: state.has("Progressive Bait Unlock", world.player, 5))
        set_rule(arctic_to_s_plus, lambda state: state.has("Progressive Bait Unlock", world.player, 6))

        set_rule(catacombs_to_e, lambda state: state.can_reach_region("Catacombs", world.player))
        set_rule(catacombs_to_d, lambda state: state.has("Progressive Bait Unlock", world.player, 1))
        set_rule(catacombs_to_c, lambda state: state.has("Progressive Bait Unlock", world.player, 2))
        set_rule(catacombs_to_b, lambda state: state.has("Progressive Bait Unlock", world.player, 3))
        set_rule(catacombs_to_a, lambda state: state.has("Progressive Bait Unlock", world.player, 4))
        set_rule(catacombs_to_s, lambda state: state.has("Progressive Bait Unlock", world.player, 5))
        set_rule(catacombs_to_s_plus, lambda state: state.has("Progressive Bait Unlock", world.player, 6))

        set_rule(sky_to_e, lambda state: state.can_reach_region("Sky", world.player))
        set_rule(sky_to_d, lambda state: state.has("Progressive Bait Unlock", world.player, 1))
        set_rule(sky_to_c, lambda state: state.has("Progressive Bait Unlock", world.player, 2))
        set_rule(sky_to_b, lambda state: state.has("Progressive Bait Unlock", world.player, 3))
        set_rule(sky_to_a, lambda state: state.has("Progressive Bait Unlock", world.player, 4))
        set_rule(sky_to_s, lambda state: state.has("Progressive Bait Unlock", world.player, 5))
        set_rule(sky_to_s_plus, lambda state: state.has("Progressive Bait Unlock", world.player, 6))

        set_rule(cosmos_to_e, lambda state: state.can_reach_region("Cosmos", world.player))
        set_rule(cosmos_to_d, lambda state: state.has("Progressive Bait Unlock", world.player, 1))
        set_rule(cosmos_to_c, lambda state: state.has("Progressive Bait Unlock", world.player, 2))
        set_rule(cosmos_to_b, lambda state: state.has("Progressive Bait Unlock", world.player, 3))
        set_rule(cosmos_to_a, lambda state: state.has("Progressive Bait Unlock", world.player, 4))
        set_rule(cosmos_to_s, lambda state: state.has("Progressive Bait Unlock", world.player, 5))
        set_rule(cosmos_to_s_plus, lambda state: state.has("Progressive Bait Unlock", world.player, 6))

    # Some entrance rules may only apply if the player enabled certain options.
    # In our case, if the hammer option is enabled, we need to add the Hammer requirement to the Entrance from
    # Overworld to the Top Middle Room.
    if world.options.secrets_enabled:
        lake_to_secret = world.get_entrance("Lake to Secrets")
        set_rule(lake_to_secret, lambda state: state.has("Magnifying Glass", world.player))

def set_all_location_rules(world: CornerpondWorld) -> None:


    victory_con = world.get_location("Collected All Duckies")
    add_rule(victory_con, lambda state: state.has("Rubber Ducky", world.player, world.reqducks))


def set_completion_condition(world: CornerpondWorld) -> None:
    # In our case, we went for the Victory event design pattern (see create_events() in locations.py).
    # So lets undo what we just did, and instead set the completion condition to:
    world.multiworld.completion_condition[world.player] = lambda state: state.has("Victory", world.player)