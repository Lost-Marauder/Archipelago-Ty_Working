from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle

class Deathlink(Toggle):
    """
    Don't die.
    """

    # The docstring of an option is used as the description on the website and in the template yaml.

    # You'll also want to set a display name, which will determine what the option is called on the website.
    display_name = "Deathlink"
    

@dataclass
class DDSOptions(PerGameCommonOptions):
    deathlink: Deathlink

option_groups = [
    OptionGroup(
        "Placeholder",
        [Deathlink]
    ),
]

option_presets = {}