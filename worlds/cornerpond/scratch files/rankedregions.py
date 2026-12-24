genList = [lakeGen, beachGen, arcticGen, catacombsGen, skyGen, cosmosGen]
        rankList = [rankSPlus, rankS, rankA, rankB, rankC, rankD, rankE]
        locName = ["Lake ", "Beach ", "Arctic ", "Catacombs ", "Sky ", "Cosmos "]
        rankName = ["Rank S+", "Rank S", "Rank A", "Rank B", "Rank C", "Rank D", "Rank E"]

        connectList = [lakeSPlus, lakeS, lakeA, lakeB, lakeC, lakeD, lakeE,
                   beachSPlus, beachS, beachA, beachB, beachC, beachD, beachE,
                   arcticSPlus, arcticS, arcticA, arcticB, arcticC, arcticD, arcticE,
                   catacombsSPlus, catacombsS, catacombsA, catacombsB, catacombsC, catacombsD, catacombsE,
                   skySPlus, skyS, skyA, skyB, skyC, skyD, skyE,
                   cosmosSPlus, cosmosS, cosmosA, cosmosB, cosmosC, cosmosD, cosmosE]

        for i in range(len(genList)):
            for r in range(rankName):
                entName = locName[i] + "to " + rankName[r]
                genList[i].connect(rankList[r], entName)

        for i in range(len(rankList)):
            for r in range(6):
                connecting = (r) * 7
                entName = locName[i] + rankName[r]
                rankList[i].connect(connectList[connecting], entName)