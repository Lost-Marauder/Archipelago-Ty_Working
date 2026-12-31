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
    apartment = Region("Apartment", world.player, world.multiworld)
    lvl1 = Region("Mission Level 1", world.player, world.multiworld)
    lvl2 = Region("Mission Level 2", world.player, world.multiworld)
    lvl3 = Region("Mission Level 3", world.player, world.multiworld)
    lvl4 = Region("Mission Level 4", world.player, world.multiworld)
    lvl5 = Region("Mission Level 5", world.player, world.multiworld)
    lvl6 = Region("Mission Level 6", world.player, world.multiworld)
    lvl7 = Region("Mission Level 7", world.player, world.multiworld)
    lvl8 = Region("Mission Level 8", world.player, world.multiworld)
    lvl9 = Region("Mission Level 9", world.player, world.multiworld)

    con_lvl1 = Region("Concierge Level 1", world.player, world.multiworld)
    duv_lvl1 = Region("Duvet Level 1", world.player, world.multiworld)
    pgd_lvl1 = Region("PGD Level 1", world.player, world.multiworld)

    con_lvl2 = Region("Concierge Level 2", world.player, world.multiworld)

    con_lvl3 = Region("Concierge Level 3", world.player, world.multiworld)
    han_lvl3 = Region("Hand Level 3", world.player, world.multiworld)
    ang_lvl3 = Region("Angel Level 3", world.player, world.multiworld)

    con_lvl4 = Region("Concierge Level 4", world.player, world.multiworld)
    han_lvl4 = Region("Hand Level 4", world.player, world.multiworld)
    duv_lvl4 = Region("Duvet Level 4", world.player, world.multiworld)
    ang_lvl4 = Region("Angel Level 4", world.player, world.multiworld)

    con_lvl5 = Region("Concierge Level 5", world.player, world.multiworld)
    duv_lvl5 = Region("Duvet Level 5", world.player, world.multiworld)
    sta_lvl5 = Region("Starbucc Level 5", world.player, world.multiworld)
    fly_lvl5 = Region("xX_flybynight_Xx Level 5", world.player, world.multiworld)
    ang_lvl5 = Region("Angel Level 5", world.player, world.multiworld)

    con_lvl6 = Region("Concierge Level 6", world.player, world.multiworld)
    sta_lvl6 = Region("Starbucc Level 6", world.player, world.multiworld)

    con_lvl7 = Region("Concierge Level 7", world.player, world.multiworld)
    sta_lvl7 = Region("Starbucc Level 7", world.player, world.multiworld)

    con_lvl8 = Region("Concierge Level 8", world.player, world.multiworld)
    pgd_lvl8 = Region("PGD Level 8", world.player, world.multiworld)

    ang_lvl9 = Region("Angel Level 9", world.player, world.multiworld)

    concierge = Region("Concierge Missions", world.player, world.multiworld)
    hand = Region("Hand Missions", world.player, world.multiworld)
    duvet = Region("Duvet Missions", world.player, world.multiworld)
    starbucc = Region("Starbucc Missions", world.player, world.multiworld)
    pgd = Region("PGD Missions", world.player, world.multiworld)
    flybynight = Region("xX_flybynight_Xx Missions", world.player, world.multiworld)
    angel = Region("Angel Missions", world.player, world.multiworld)

    # Let's put all these regions in a list.
    regions = [apartment, lvl1, lvl2, lvl3, lvl4, lvl5, lvl6, lvl7, lvl8, lvl9, con_lvl1,
               duv_lvl1, pgd_lvl1, con_lvl2, con_lvl3, han_lvl3, ang_lvl3, con_lvl4, han_lvl4,
               duv_lvl4, ang_lvl4, con_lvl5, duv_lvl5, sta_lvl5, fly_lvl5, ang_lvl5, con_lvl6,
               sta_lvl6, con_lvl7, sta_lvl7, con_lvl8, pgd_lvl8, ang_lvl9, concierge, hand, duvet,
               starbucc, pgd, flybynight, angel]

    # shop = Region("Shop", world.player, world.multiworld)
    # regions.append(shop)

    world.multiworld.regions += regions


def connect_regions(world: DDSWorld) -> None:
    # We have regions now, but still need to connect them to each other.
    # But wait, we no longer have access to the region variables we created in create_all_regions()!
    # Luckily, once you've submitted your regions to multiworld.regions,
    # you can get them at any time using world.get_region(...).
    # shop = world.get_region("Shop")
    apartment = world.get_region("Apartment")
    lvl1 = world.get_region("Mission Level 1")
    lvl2 = world.get_region("Mission Level 2")
    lvl3 = world.get_region("Mission Level 3")
    lvl4 = world.get_region("Mission Level 4")
    lvl5 = world.get_region("Mission Level 5")
    lvl6 = world.get_region("Mission Level 6")
    lvl7 = world.get_region("Mission Level 7")
    lvl8 = world.get_region("Mission Level 8")
    lvl9 = world.get_region("Mission Level 9")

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

    concierge = world.get_region("Concierge Missions")
    hand = world.get_region("Hand Missions")
    duvet = world.get_region("Duvet Missions")
    starbucc = world.get_region("Starbucc Missions")
    pgd = world.get_region("PGD Missions")
    flybynight = world.get_region("xX_flybynight_Xx Missions")
    angel = world.get_region("Angel Missions")

    # apartment.connect(shop, "Vocation Shop")
    apartment.connect(lvl1, "Unlock Level 1")
    lvl1.connect(lvl2, "Unlock Level 2")
    lvl2.connect(lvl3, "Unlock Level 3")
    lvl3.connect(lvl4, "Unlock Level 4")
    lvl4.connect(lvl5, "Unlock Level 5")
    lvl5.connect(lvl6, "Unlock Level 6")
    lvl6.connect(lvl7, "Unlock Level 7")
    lvl7.connect(lvl8, "Unlock Level 8")
    lvl8.connect(lvl9, "Unlock Level 9")

    # Don't.... just... just don't....
    lvl1.connect(con_lvl1, "Concierge Level 1")
    lvl1.connect(duv_lvl1, "Duvet Level 1")
    lvl1.connect(pgd_lvl1, "PGD Level 1")

    lvl2.connect(con_lvl2, "Concierge Level 2")

    lvl1.connect(con_lvl3, "Concierge Level 3")
    lvl1.connect(han_lvl3, "Hand Level 3")
    lvl1.connect(ang_lvl3, "Angel Level 3")

    lvl1.connect(con_lvl4, "Concierge Level 4")
    lvl1.connect(han_lvl4, "Hand Level 4")
    lvl1.connect(duv_lvl4, "Duvet Level 4")
    lvl1.connect(ang_lvl4, "Angel Level 4")

    lvl1.connect(con_lvl5, "Concierge Level 5")
    lvl1.connect(duv_lvl5, "Duvet Level 5")
    lvl1.connect(sta_lvl5, "Starbucc Level 5")
    lvl1.connect(fly_lvl5, "xX_flybynight_Xx Level 5")
    lvl1.connect(ang_lvl5, "Angel Level 5")

    lvl1.connect(con_lvl6, "Concierge Level 6")
    lvl1.connect(sta_lvl6, "Starbucc Level 6")

    lvl1.connect(con_lvl7, "Concierge Level 7")
    lvl1.connect(sta_lvl7, "Starbucc Level 7")

    lvl1.connect(con_lvl8, "Concierge Level 8")
    lvl1.connect(pgd_lvl8, "PGD Level 8")

    lvl9.connect(ang_lvl9, "Angel Level 9")

    apartment.connect(concierge, "Unlock Concierge")
    apartment.connect(hand, "Unlock Hand")
    apartment.connect(duvet, "Unlock Duvet")
    apartment.connect(starbucc, "Unlock Starbucc")
    apartment.connect(pgd, "Unlock PGD")
    apartment.connect(flybynight, "Unlock xX_flybynight_Xx")
    apartment.connect(angel, "Unlock Angel")
