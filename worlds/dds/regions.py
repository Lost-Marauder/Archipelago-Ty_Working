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
    menu = Region("Menu", world.player, world.multiworld)
    apartment = Region("Apartment", world.player, world.multiworld)
    gunSet = Region("Gun Stuff", world.player, world.multiworld)
    hackSet = Region("Hack Stuff", world.player, world.multiworld)

    # Let's put all these regions in a list.
    regions = [menu, apartment, gunSet, hackSet]

    # shop = Region("Shop", world.player, world.multiworld)
    # regions.append(shop)

    world.multiworld.regions += regions


def connect_regions(world: DDSWorld) -> None:
    # We have regions now, but still need to connect them to each other.
    # But wait, we no longer have access to the region variables we created in create_all_regions()!
    # Luckily, once you've submitted your regions to multiworld.regions,
    # you can get them at any time using world.get_region(...).
    menu = world.get_region("Menu")
    apartment = world.get_region("Apartment")
    gunSet = world.get_region("Gun Stuff")
    hackSet = world.get_region("Hack Stuff")

    menu.connect(apartment, "Stupid")
    apartment.connect(gunSet, "Apartment to Gun")
    apartment.connect(hackSet, "Apartment to Hack")
    # startingRoom.connect(catacombsGen, "Lake to Catacombs")