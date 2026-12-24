# Placeholder for a file containing all location names. Idea taken from Celeste.

import re

# Lake Fish	
lakeFish = ["Largemouth Bass","Rainbow Trout","Bluegill","Northern Pike","Carp","Chub","Crappie","Yellow Perch","Drum","Spotted Gar","Catfish","Rock Bass","Dirtfish","Goldfish","Burbot","Sauger","Koi","Paddlefish","Emerald Pike","Leafkoi","Rainbow Darter","Muskellunge","Guppy","Arapaima","Glitterfin","Axolotl"]

# Beach Fish
beachFish = ["Flounder","Bluefish","Clownfish","Yellowfin Croaker","Atlantic Mackerel","Pinfish","Butterfish","Atlantic Herring","Black Drum","Cobia","Sheepshead","Snook","Tripletail","Spadefish","Amberjack","Sandfish","Permit","Tarpon","Octopus","Swordfish","Dolphinfish","Sunfish","Bluefin Tuna","Starfish","Hammerhead Shark","Whale Shark"]

# Arctic Fish
arcticFish = ["Arctic Char","Capelin","Arctic Cod","Sculpin","Whitefish","Rainbow Smelt","Saffron Cod","Atlantic Cod","Snow Minnow","Arctic Skate","Snailfish","Snowmanfish","Snow Darter","Rednose Trout","Banded Whitetail","Frostfin","Shiverfin","Beluga Whale","Walrus","Crocodile Icefish","Owlfish","Bearded Santafish","Ice Crab","Fractalfin","Narwhal","Orca"]

# Catacomb Fish
catacombFish = ["Violet Bream","Poisonfish","Wicked Perch","Bloodsnapper","Pinkfin Tuna","Shadow Pike","Phantom Minnow","Devilfin","Piranha","Bonefish","Chomps","Snackfish","Anglerfish","Knifesnout","Hooded Evilfin","Manfish","Spikykoi","Mimicfin","Seeker","Witchfish","Ghostfish","Eyeless Eel","Nightmare","Balleye","Hydrafish","Mass"]

# Sky Fish
skyFish = ["Winged Trout","Birdfish","Raindrop Darter","Sunbeam","Moonlit Cod","Kitefish","Ribbonbody","Mooneye","Suneye","Angelkoi","Cloudtail","Nimbus Eel","Arcwing","Stormpiercer","Puffloon","Gusta","Sky Ray","Thunderfin","Floater","Waverider","Flying Pigfish","Rainbow School","Lanternfish","Aquabody","Celestail","Wyvernfish"]

# Cosmic Fish
cosmicFish = ["Stellarkoi","Starry Bream","Ringer","Starswimmer","Solarsnapper","Prismafin","Stareye","Lovin","Rainbow Sparkler","Moonglider","Beepboop","Empress","Nova","Heliofish","Xfish","Blur","Cometfin","Rocket Pike","Space Serpent","Worldjaw","GLFADOW","Starline","Cubic","Voidfish","Stardust Whale","Constellation"]
	
# Secret Fish
secretFish = ["Whackerfrog","Potionfish","Youfish","Buckaroo","Snowball"]

# Shop Slots
shopSlot = ["Rod Power", "Orb Power", "Fish Inventory", "Favorite Inventory", "Max Bait", "Quest Cap", "Mouse Shop", "Unlock Bait"]

locationList = [lakeFish, beachFish, arcticFish, catacombFish, skyFish, cosmicFish, secretFish]
rankList = ["E", "D", "C", "B", "A", "S", "S+"]
locPrefix = ["[Lake]", "[Beach]", "[Sky]", "[Catacombs]", "[Sky]", "[Cosmos]", "[Secret]"]

type IDDict = dict[str, int | None]
lakeFishID: IDDict = {}
beachFishID: IDDict = {}
arcticFishID: IDDict = {}
catacombFishID: IDDict = {}
skyFishID: IDDict = {}
cosmicFishID: IDDict = {}
secretFishID: IDDict = {}
shopSlotsID: IDDict = {}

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

rankSPlus = set()
rankS = set()
rankA = set()
rankB = set()
rankC = set()
rankD = set()
rankE = set()
rankNone = set()

# iterable and irritable list lists
ranklessCodeList = [lakeFishID, beachFishID, arcticFishID, catacombFishID, skyFishID, cosmicFishID, secretFishID]
rankedCodeList = [lakeFishIDRank, beachFishIDRank, arcticFishIDRank, catacombFishIDRank, skyFishIDRank, cosmicFishIDRank, secretFishIDRank]
locationGroupList = [lakeFishLocations, beachFishLocations, arcticFishLocations,
                     catacombFishLocations, skyFishLocations, cosmicFishLocations, secretFishLocations]
rankSetList = [rankE, rankD, rankC, rankB, rankA, rankS, rankSPlus, rankNone]

for l in range(len(locationList)):
    for i in range(len(locationList[l])):
        reg = (l + 1) * 10
        fishStr = str(i + 1)
        fishID = fishStr.zfill(2)
        fishLoc = locPrefix[l]
        fishRaw = locationList[l][i]
        tempHold = set()
        tempHoldID: IDDict = {}
        tempHoldIDRanked: IDDict = {}
        for g in range(8):
            rankSet = rankSetList[g]
            if g == 7:
                uniqID = int(str(reg) + fishID + str(9))
                curFish = fishLoc + " Caught " + fishRaw
                tempHoldID.update({curFish: uniqID})
            else:
                uniqID = int(str(reg) + fishID + str(g))
                fishRank = rankList[g]
                curFish =  fishLoc + " Caught " + fishRaw + ": Rank " + fishRank
                tempHoldIDRanked.update({curFish: uniqID})
            rankSet.add(curFish)
            tempHold.add(curFish)
        curList = locationGroupList[l]
        curRankList = rankedCodeList[l]
        curRankless = ranklessCodeList[l]
        curList.update(tempHold)
        curRankList.update(tempHoldIDRanked)
        curRankless.update(tempHoldID)


shopHead = "99"
shopSlotID = 1
shopInc = 0
for s in range(8):
    shopInc += 1
    shopIncStr = str(shopInc)
    shopIncID = shopIncStr.zfill(2)
    shopID = int(shopHead + str(shopSlotID) + shopIncID)
    shopItem = int(shopSlotID) - 1
    shopName = "[Shop] " + shopSlot[shopItem] + " Upgrade " + shopIncID
    shopSlotsID.update({shopName: shopID})
shopSlotID += 1
shopInc = 0
for s in range(8):
    shopInc += 1
    shopIncStr = str(shopInc)
    shopIncID = shopIncStr.zfill(2)
    shopID = int(shopHead + str(shopSlotID) + shopIncID)
    shopItem = int(shopSlotID) - 1
    shopName = "[Shop] " + shopSlot[shopItem] + " Upgrade " + shopIncID
    shopSlotsID.update({shopName: shopID})
shopSlotID += 1
shopInc = 0
for s in range(11):
    shopInc += 1
    shopIncStr = str(shopInc)
    shopIncID = shopIncStr.zfill(2)
    shopID = int(shopHead + str(shopSlotID) + shopIncID)
    shopItem = int(shopSlotID) - 1
    shopName = "[Shop] " + shopSlot[shopItem] + " Upgrade " + shopIncID
    shopSlotsID.update({shopName: shopID})
shopSlotID += 1
shopInc = 0
for s in range(11):
    shopInc += 1
    shopIncStr = str(shopInc)
    shopIncID = shopIncStr.zfill(2)
    shopID = int(shopHead + str(shopSlotID) + shopIncID)
    shopItem = int(shopSlotID) - 1
    shopName = "[Shop] " + shopSlot[shopItem] + " Upgrade " + shopIncID
    shopSlotsID.update({shopName: shopID})
shopSlotID += 1
shopInc = 0
for s in range(9):
    shopInc += 1
    shopIncStr = str(shopInc)
    shopIncID = shopIncStr.zfill(2)
    shopID = int(shopHead + str(shopSlotID) + shopIncID)
    shopItem = int(shopSlotID) - 1
    shopName = "[Shop] " + shopSlot[shopItem] + " Upgrade " + shopIncID
    shopSlotsID.update({shopName: shopID})
shopSlotID += 1
shopInc = 0
for s in range(5):
    shopInc += 1
    shopIncStr = str(shopInc)
    shopIncID = shopIncStr.zfill(2)
    shopID = int(shopHead + str(shopSlotID) + shopIncID)
    shopItem = int(shopSlotID) - 1
    shopName = "[Shop] " + shopSlot[shopItem] + " Upgrade " + shopIncID
    shopSlotsID.update({shopName: shopID})
shopSlotID += 1
shopInc = 0
for s in range(3):
    shopInc += 1
    shopIncStr = str(shopInc)
    shopIncID = shopIncStr.zfill(2)
    shopID = int(shopHead + str(shopSlotID) + shopIncID)
    shopItem = int(shopSlotID) - 1
    shopName = "[Shop] " + shopSlot[shopItem] + " Upgrade " + shopIncID
    shopSlotsID.update({shopName: shopID})
shopSlotID += 1
shopInc = 0
for s in range(6):
    shopInc += 1
    shopIncStr = str(shopInc)
    shopIncID = shopIncStr.zfill(2)
    shopID = int(shopHead + str(shopSlotID) + shopIncID)
    shopItem = int(shopSlotID) - 1
    shopName = "[Shop] " + shopSlot[shopItem] + " Upgrade " + shopIncID
    shopSlotsID.update({shopName: shopID})


# print(shopSlotsID)

# Attempting to create sets for subregions
