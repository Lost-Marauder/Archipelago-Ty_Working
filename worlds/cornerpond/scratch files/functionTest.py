from __future__ import annotations

import re


from typing import (ClassVar, Dict, Set)

from worlds.cornerpond.names import locationnames

# declaring lists and sets and shit
type IDDict = dict[str, int | None]
lakeFishID: IDDict = {}
beachFishID: IDDict = {}
arcticFishID: IDDict = {}
catacombFishID: IDDict = {}
skyFishID: IDDict = {}
cosmicFishID: IDDict = {}
secretFishID: IDDict = {}

lakeFishIDRank: IDDict = {}
beachFishIDRank: IDDict = {}
arcticFishIDRank: IDDict = {}
catacombFishIDRank: IDDict = {}
skyFishIDRank: IDDict = {}
cosmicFishIDRank: IDDict = {}
secretFishIDRank: IDDict = {}

lakeFishLocations = set()
beachFishLocations = set()
arcticFishLocations = set()
catacombFishLocations = set()
skyFishLocations = set()
cosmicFishLocations = set()
secretFishLocations = set()

# rankSPlus = set()
# rankS = set()
# rankA = set()
# rankB = set()
# rankC = set()
# rankD = set()
# rankE = set()
# rankNone = set()

# iterable and irritable list lists
ranklessCodeList = [lakeFishID, beachFishID, arcticFishID, catacombFishID, skyFishID, cosmicFishID, secretFishID]
rankedCodeList = [lakeFishIDRank, beachFishIDRank, arcticFishIDRank, catacombFishIDRank, skyFishIDRank, cosmicFishIDRank, secretFishIDRank]
locationGroupList = [lakeFishLocations, beachFishLocations, arcticFishLocations,
                     catacombFishLocations, skyFishLocations, cosmicFishLocations, secretFishLocations]
# rankSetList = [rankE, rankD, rankC, rankB, rankA, rankS, rankSPlus, rankNone]

LOCATION_NAME_TO_ID = {}

for l in range(len(locationnames.locationList)):
    for i in range(len(locationnames.locationList[l])):
        reg = (l + 1) * 10
        fishStr = str(i + 1)
        fishID = fishStr.zfill(2)
        fishLoc = locationnames.locPrefix[l]
        fishRaw = locationnames.locationList[l][i]
        tempHold = set()
        tempHoldID: IDDict = {}
        tempHoldIDRanked: IDDict = {}
        for g in range(8):
            # rankList = rankSetList[g]
            if g == 7:
                uniqID = int(str(reg) + fishID + str(9))
                curFish = fishLoc + " Caught " + fishRaw
                tempHoldID.update({curFish: uniqID})
            else:
                uniqID = int(str(reg) + fishID + str(g))
                fishRank = locationnames.rankList[g]
                curFish =  fishLoc + " Caught " + fishRaw + ": Rank " + fishRank
                tempHoldIDRanked.update({curFish: uniqID})
            # rankList.add(curFish)
            tempHold.add(curFish)
        curList = locationGroupList[l]
        curRankList = rankedCodeList[l]
        curRankless = ranklessCodeList[l]
        curList.update(tempHold)
        curRankList.update(tempHoldIDRanked)
        curRankless.update(tempHoldID)
    # input("Press Enter to continue...")






LOCATION_NAME_TO_ID.update(lakeFishID)
LOCATION_NAME_TO_ID.update(beachFishID)
LOCATION_NAME_TO_ID.update(arcticFishID)
LOCATION_NAME_TO_ID.update(catacombFishID)
LOCATION_NAME_TO_ID.update(skyFishID)
LOCATION_NAME_TO_ID.update(cosmicFishID)
LOCATION_NAME_TO_ID.update(secretFishID)

print("Checking Ranked IDs")
print(lakeFishIDRank)
print(beachFishIDRank)
print(arcticFishIDRank)
print(catacombFishIDRank)
print(skyFishIDRank)
print(cosmicFishIDRank)
print(secretFishIDRank)

print("Checking IDs")
print(lakeFishID)
print(beachFishID)
print(arcticFishID)
print(catacombFishID)
print(skyFishID)
print(cosmicFishID)
print(secretFishID)

# print(lakeFishLocations)
# print(beachFishLocations)
# print(arcticFishLocations)
# print(catacombFishLocations)
# print(skyFishLocations)
# print(cosmicFishLocations)
# print(secretFishLocations)

# print(rankE)
# print(rankSPlus)
# print(rankNone)

print("Check location groups")
for r in range(len(locationnames.locationList)):
    setGroup = locationGroupList[r]
    for k in ranklessCodeList[r].keys():
        setGroup.add(k)
    # print(setGroup)

# print(lakeFishLocations)
# print(beachFishLocations)
# print(arcticFishLocations)
# print(catacombFishLocations)
# print(skyFishLocations)
# print(cosmicFishLocations)
# print(secretFishLocations)


# Initialize suffix


for i in range(len(rankedCodeList)):
    for r in range(len(locationnames.rankList)):
        region = locationnames.rankList[r]
        if region == "S+":
            region = "\+"
    # Use re.search() to check if keys match the pattern
        res = {key: val for key, val in rankedCodeList[i].items() if re.search(f"{region}$", key)}
        print(locationnames.locPrefix[i] + ": " + locationnames.rankList[r] + ":")
        print(str(res))

# printing result
