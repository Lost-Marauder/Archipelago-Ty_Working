# Unimplemented YAML options to be added back in later.

class LevelSanity(Toggle):
    """
    Each level is a location.
    Unimplemented.
    """
    display_name = "Level Sanity"

class QuestSanity(Toggle):
    """
    Each quest completed is a location.
    Unimplemented.
    """
    display_name = "Quest Sanity"

class TrapChance(Range):
    """
    Percentage chance that any given Generic Fish will be replaced by a Trap.
    No traps currently defined.
    """
    display_name = "Trap Chance"
    range_start = 0
    range_end = 100
    default = 0

class Deathlink(Toggle):
    """
    Sends a deathlink if you fail a catch.
    On receive, may fail your next catch, wipe fish or money, or just kill you dead IRL.
    Feature in development.
    """
    display_name = "Deathlink"

class PlayerCosmetic(Choice):
    """
    Choose your appearance.
    Does not have any bearing on Secret fish if enabled.
    In development.
    May be better refined as either choices per cosmetic slot?
    """

    display_name = "Cosmetics"
    option_Outfit1 = 0
    option_Outfit2 = 1
    option_Outfit3 = 2



    trap_chance: TrapChance
    deathlink: Deathlink
    level_sanity: LevelSanity
    quest_sanity: QuestSanity
    player_cosmetics: PlayerCosmetic


OptionGroup(
        "In Development",
        [LevelSanity, QuestSanity, Deathlink, PlayerCosmetic],
    )