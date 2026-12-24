from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle

# In this file, we define the options the player can pick.
# The most common types of options are Toggle, Range and Choice.

# Options will be in the game's template yaml.
# They will be represented by checkboxes, sliders etc. on the game's options page on the website.
# (Note: Options can also be made invisible from either of these places by overriding Option.visibility.
#  APQuest doesn't have an example of this, but this can be used for secret / hidden / advanced options.)

# For further reading on options, you can also read the Options API Document:
# https://github.com/ArchipelagoMW/Archipelago/blob/main/docs/options%20api.md


# The first type of Option we'll discuss is the Toggle.
# A toggle is an option that can either be on or off. This will be represented by a checkbox on the website.
# The default for a toggle is "off".
# If you want a toggle to be on by default, you can use the "DefaultOnToggle" class instead of the "Toggle" class.
class FishCatchMode(Choice):
    """
    Per Fish: Any rank of fish counts for one location. Adds ~150 fish locations. Fine for syncs.
        With enough ducks, you may not have much money filler.
    Per Rank: Each rank of fish (7 ranks) is its own location. Adds ~1000 fish locations. Fine for asyncs... unless you're crazy.
        The next rank is considered in logic as you upgrade your baits. E Rank is always in logic.
    """

    display_name = "Fish Location Mode"
    option_per_fish = 0
    option_per_rank = 1

class TotalDucks(Range):
    """
    Number of total Rubber Duckies in the pool.
    If not enough locations are available, your ducky count will be lowered accordingly.
    """
    display_name = "Total Rubber Duckies"
    range_start = 0
    range_end = 100
    default = 50

class ReqDucks(Range):
    """
    Number of Rubber Duckies needed to goal.
    If this exceeds your total ducks, it will be adjusted to match.
    """
    display_name = "Required Rubber Duckies"
    range_start = 0
    range_end = 100
    default = 25


class SecretsEnabled(Toggle):
    """
    Adds the Secret Fish locations and a Magnifying Glass item to unlock them.
    """

    display_name = "Enable Secrets"

class RegionUnlock(Choice):
    """
    Vanilla: Levels unlock your regions. Get a new one every 20 levels.
        Adds 100 Progressive Level-Up to the itempool.
    Progressive: Find Progressive Regions to unlock in order.
        Adds 5 Progressive Region Unlock to the itempool
    Individual: Find special items to get to each zone.
        Adds Flip Flops, Winter Coat, Flashlight, Parachute and Spacesuit to the itempool.
    """

    display_name = "Region Unlocking"
    option_vanilla = 0
    option_progressive = 1
    option_individual = 2

class ShopUnlock(Toggle):
    """
    Lock the shop behind finding your Credit Card.
    False: Your card is in your pocket.
    True: You dropped it in the water! Better fish it up.
    """
    display_name = "Shop Lock"

class MoneyToXP(Range):
    """
    Percentage chance that any given Money item will be an XP item instead.
    This does not work if Region Unlocking is set to Vanilla as XP is useless.
    """
    display_name = "Money Replaced By XP"
    range_start = 0
    range_end = 100
    default = 50



# We must now define a dataclass inheriting from PerGameCommonOptions that we put all our options in.
# This is in the format "option_name_in_snake_case: OptionClassName".
@dataclass
class CornerpondOptions(PerGameCommonOptions):
    fish_locations: FishCatchMode
    total_ducks: TotalDucks
    require_ducks: ReqDucks
    secrets_enabled: SecretsEnabled
    money_exp: MoneyToXP
    region_unlock: RegionUnlock
    shop_lock: ShopUnlock


# If we want to group our options by similar type, we can do so as well. This looks nice on the website.
option_groups = [
    OptionGroup(
        "Victory Setup",
        [TotalDucks, ReqDucks]
    ),
    OptionGroup(
        "Gameplay Options",
        [FishCatchMode, RegionUnlock, SecretsEnabled, ShopUnlock]
    ),
    OptionGroup(
        "Filler Options",
        [MoneyToXP]
    ),

]

# Finally, we can define some option presets if we want the player to be able to quickly choose a specific "mode".
option_presets = {}