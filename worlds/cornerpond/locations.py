from __future__ import annotations

import re

from typing import (ClassVar, Dict, Set, TYPE_CHECKING)

from BaseClasses import ItemClassification, Location

from . import items

if TYPE_CHECKING:
    from .world import CornerpondWorld

from .names import locationnames

# declaring lists and sets and shit

lakeFishID = locationnames.lakeFishID
beachFishID = locationnames.beachFishID
arcticFishID = locationnames.arcticFishID
catacombFishID = locationnames.catacombFishID
skyFishID = locationnames.skyFishID
cosmicFishID = locationnames.cosmicFishID
secretFishID = locationnames.secretFishID
shopSlotsID = locationnames.shopSlotsID

lakeFishIDRank = locationnames.lakeFishIDRank
beachFishIDRank = locationnames.beachFishIDRank
arcticFishIDRank = locationnames.arcticFishIDRank
catacombFishIDRank = locationnames.catacombFishIDRank
skyFishIDRank = locationnames.skyFishIDRank
cosmicFishIDRank = locationnames.cosmicFishIDRank
secretFishIDRank  = locationnames.secretFishIDRank

lakeFishLocations = locationnames.lakeFishLocations
beachFishLocations = locationnames.beachFishLocations
arcticFishLocations = locationnames.arcticFishLocations
catacombFishLocations = locationnames.catacombFishLocations
skyFishLocations = locationnames.skyFishLocations
cosmicFishLocations = locationnames.cosmicFishLocations
secretFishLocations = locationnames.secretFishLocations

rankSPlus = locationnames.rankSPlus
rankS = locationnames.rankS
rankA = locationnames.rankA
rankB = locationnames.rankB
rankC = locationnames.rankC
rankD = locationnames.rankD
rankE = locationnames.rankE
rankNone = locationnames.rankNone


LOCATION_NAME_TO_ID = {}

LOCATION_NAME_TO_ID.update(lakeFishID)
LOCATION_NAME_TO_ID.update(beachFishID)
LOCATION_NAME_TO_ID.update(arcticFishID)
LOCATION_NAME_TO_ID.update(catacombFishID)
LOCATION_NAME_TO_ID.update(skyFishID)
LOCATION_NAME_TO_ID.update(cosmicFishID)
LOCATION_NAME_TO_ID.update(secretFishID)

LOCATION_NAME_TO_ID.update(lakeFishIDRank)
LOCATION_NAME_TO_ID.update(beachFishIDRank)
LOCATION_NAME_TO_ID.update(arcticFishIDRank)
LOCATION_NAME_TO_ID.update(catacombFishIDRank)
LOCATION_NAME_TO_ID.update(skyFishIDRank)
LOCATION_NAME_TO_ID.update(cosmicFishIDRank)
LOCATION_NAME_TO_ID.update(secretFishIDRank)

LOCATION_NAME_TO_ID.update(shopSlotsID)


# Each Location instance must correctly report the "game" it belongs to.
# To make this simple, it is common practice to subclass the basic Location class and override the "game" field.
class CornerpondLocation(Location):
    game = "Cornerpond"
    
def create_all_locations(world: CornerpondWorld) -> None:
    create_regular_locations(world)
    create_events(world)

def create_regular_locations(world: CornerpondWorld) -> None:
    lake = world.get_region("Lake")
    beach = world.get_region("Beach")
    arctic = world.get_region("Arctic")
    catacombs = world.get_region("Catacombs")
    sky = world.get_region("Sky")
    cosmos = world.get_region("Cosmos")
    shop = world.get_region("Shop")
    regionList = [lake,beach,arctic,catacombs,sky,cosmos]

    shop.add_locations(shopSlotsID, CornerpondLocation)

    if world.options.fish_locations == 0:
        lake.add_locations(lakeFishID, CornerpondLocation)
        beach.add_locations(beachFishID, CornerpondLocation)
        arctic.add_locations(arcticFishID, CornerpondLocation)
        catacombs.add_locations(catacombFishID, CornerpondLocation)
        sky.add_locations(skyFishID, CornerpondLocation)
        cosmos.add_locations(cosmicFishID, CornerpondLocation)

        if world.options.secrets_enabled:
            # Once again, it is important to stress that even though the Bottom Left Extra Chest location doesn't always
            # exist, it must still always be present in the world's location_name_to_id.
            # Whether the location actually exists in the seed is purely determined by whether we create and add it here.
            secret = world.get_region("Secrets")
            secret.add_locations(secretFishID, CornerpondLocation)

    elif world.options.fish_locations == 1:
        lakeSPlus = world.get_region("Lake S+")
        lakeS = world.get_region("Lake S")
        lakeA = world.get_region("Lake A")
        lakeB = world.get_region("Lake B")
        lakeC = world.get_region("Lake C")
        lakeD = world.get_region("Lake D")
        lakeE = world.get_region("Lake E")
        lakeSet = [lakeE, lakeD, lakeC, lakeB, lakeA, lakeS, lakeSPlus]

        beachSPlus = world.get_region("Beach S+")
        beachS = world.get_region("Beach S")
        beachA = world.get_region("Beach A")
        beachB = world.get_region("Beach B")
        beachC = world.get_region("Beach C")
        beachD = world.get_region("Beach D")
        beachE = world.get_region("Beach E")
        beachSet = [beachE, beachD, beachC, beachB, beachA, beachS, beachSPlus]

        arcticSPlus = world.get_region("Arctic S+")
        arcticS = world.get_region("Arctic S")
        arcticA = world.get_region("Arctic A")
        arcticB = world.get_region("Arctic B")
        arcticC = world.get_region("Arctic C")
        arcticD = world.get_region("Arctic D")
        arcticE = world.get_region("Arctic E")
        arcticSet = [arcticE, arcticD, arcticC, arcticB, arcticA, arcticS, arcticSPlus]

        catacombsSPlus = world.get_region("Catacombs S+")
        catacombsS = world.get_region("Catacombs S")
        catacombsA = world.get_region("Catacombs A")
        catacombsB = world.get_region("Catacombs B")
        catacombsC = world.get_region("Catacombs C")
        catacombsD = world.get_region("Catacombs D")
        catacombsE = world.get_region("Catacombs E")
        catacombsSet = [catacombsE, catacombsD, catacombsC, catacombsB, catacombsA, catacombsS, catacombsSPlus]

        skySPlus = world.get_region("Sky S+")
        skyS = world.get_region("Sky S")
        skyA = world.get_region("Sky A")
        skyB = world.get_region("Sky B")
        skyC = world.get_region("Sky C")
        skyD = world.get_region("Sky D")
        skyE = world.get_region("Sky E")
        skySet = [skyE, skyD, skyC, skyB, skyA, skyS, skySPlus]

        cosmosSPlus = world.get_region("Cosmos S+")
        cosmosS = world.get_region("Cosmos S")
        cosmosA = world.get_region("Cosmos A")
        cosmosB = world.get_region("Cosmos B")
        cosmosC = world.get_region("Cosmos C")
        cosmosD = world.get_region("Cosmos D")
        cosmosE = world.get_region("Cosmos E")
        cosmosSet = [cosmosE, cosmosD, cosmosC, cosmosB, cosmosA, cosmosS, cosmosSPlus]

        setSets = [lakeSet, beachSet, arcticSet, catacombsSet, skySet, cosmosSet]

        for i in range(len(locationnames.rankedCodeList)):
            if i <= len(setSets) - 1:
                for r in range(len(locationnames.rankList)):
                    region = locationnames.rankList[r]
                    if region == "S+":
                        region = "\+"
                    # Use re.search() to check if keys match the pattern
                    res = {key: val for key, val in locationnames.rankedCodeList[i].items() if re.search(f"{region}$", key)}
                    setSets[i][r].add_locations(res, CornerpondLocation)

        if world.options.secrets_enabled:
            #... do these exist?? Hammy give me your knowledge you sleepy fuck
            secretSPlus = world.get_region("Secret S+")
            secretS = world.get_region("Secret S")
            secretA = world.get_region("Secret A")
            secretB = world.get_region("Secret B")
            secretC = world.get_region("Secret C")
            secretD = world.get_region("Secret D")
            secretE = world.get_region("Secret E")
            secretSet = [secretSPlus, secretS, secretA, secretB, secretC, secretD, secretE]

            for r in range(len(locationnames.rankList)):
                region = locationnames.rankList[r]
                if region == "S+":
                    region = "\+"
                # Use re.search() to check if keys match the pattern
                res = {key: val for key, val in secretFishIDRank.items() if re.search(f"{region}$", key)}
                secretSet[r].add_locations(res, CornerpondLocation)

        # lake.add_locations(lakeFishIDRank, CornerpondLocation)
        # beach.add_locations(beachFishIDRank, CornerpondLocation)
        # arctic.add_locations(arcticFishIDRank, CornerpondLocation)
        # catacombs.add_locations(catacombFishIDRank, CornerpondLocation)
        # sky.add_locations(skyFishIDRank, CornerpondLocation)
        # cosmos.add_locations(cosmicFishIDRank, CornerpondLocation)



def create_events(world: CornerpondWorld) -> None:
    lake = world.get_region("Lake")
    lake.add_event(
        "Collected All Duckies", "Victory", location_type=CornerpondLocation, item_type=items.CornerpondItem
    )

