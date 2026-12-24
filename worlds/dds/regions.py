from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Region

if TYPE_CHECKING:
    from .world import DDSWorld


def create_and_connect_regions(world: DDSWorld) -> None:
    create_all_regions(world)
    connect_regions(world)


def create_all_regions(world: DDSWorld) -> None:
    # Creating a region is as simple as calling the constructor of the Region class.
    room = Region("Room", world.player, world.multiworld)
    gunSet = Region("Gun", world.player, world.multiworld)
    hackSet = Region("Hack", world.player, world.multiworld)

    # Let's put all these regions in a list.
    # regions = [room, gunSet, hackSet]

    # shop = Region("Shop", world.player, world.multiworld)
    # regions.append(shop)

def connect_regions(world: CornerpondWorld) -> None:
    # We have regions now, but still need to connect them to each other.
    # But wait, we no longer have access to the region variables we created in create_all_regions()!
    # Luckily, once you've submitted your regions to multiworld.regions,
    # you can get them at any time using world.get_region(...).
    room = world.get_region("Room")
    gunSet = world.get_region("Gun")
    hackSet = world.get_region("Hack")

    room.connect(gunSet, "Base to Gun")
    room.connect(hackSet, "Base to Hack")
    # room.connect(catacombsGen, "Lake to Catacombs")