from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Region


if TYPE_CHECKING:
    from .world import CornerpondWorld
    
    
def create_and_connect_regions(world: CornerpondWorld) -> None:
    create_all_regions(world)
    connect_regions(world)
    
def create_all_regions(world: CornerpondWorld) -> None:
    # Creating a region is as simple as calling the constructor of the Region class.
    lakeGen = Region("Lake", world.player, world.multiworld)
    beachGen = Region("Beach", world.player, world.multiworld)
    arcticGen = Region("Arctic", world.player, world.multiworld)
    catacombsGen = Region("Catacombs", world.player, world.multiworld)
    skyGen = Region("Sky", world.player, world.multiworld)
    cosmosGen = Region("Cosmos", world.player, world.multiworld)


    # Let's put all these regions in a list.
    regions = [lakeGen, beachGen, arcticGen, catacombsGen, skyGen, cosmosGen]


    shop = Region("Shop", world.player, world.multiworld)
    regions.append(shop)
    # Some regions may only exist if the player enables certain options.
    # In our case, the Hammer locks the top middle chest in its own room if the hammer option is enabled.
    if world.options.secrets_enabled:
        secretGen = Region("Secrets", world.player, world.multiworld)
        regions.append(secretGen)

    if world.options.fish_locations == 1:
        # Rank Parents
        rankSPlus = Region("Rank S+", world.player, world.multiworld)
        rankS = Region("Rank S", world.player, world.multiworld)
        rankA = Region("Rank A", world.player, world.multiworld)
        rankB = Region("Rank B", world.player, world.multiworld)
        rankC = Region("Rank C", world.player, world.multiworld)
        rankD = Region("Rank D", world.player, world.multiworld)
        rankE = Region("Rank E", world.player, world.multiworld)
        rankSet = [rankSPlus, rankS, rankA, rankB, rankC, rankD, rankE]

        # Lake Ranks
        lakeSPlus = Region("Lake S+", world.player, world.multiworld)
        lakeS = Region("Lake S", world.player, world.multiworld)
        lakeA = Region("Lake A", world.player, world.multiworld)
        lakeB = Region("Lake B", world.player, world.multiworld)
        lakeC = Region("Lake C", world.player, world.multiworld)
        lakeD = Region("Lake D", world.player, world.multiworld)
        lakeE = Region("Lake E", world.player, world.multiworld)
        lakeSet = [lakeSPlus, lakeS, lakeA, lakeB, lakeC, lakeD, lakeE]

        beachSPlus = Region("Beach S+", world.player, world.multiworld)
        beachS = Region("Beach S", world.player, world.multiworld)
        beachA = Region("Beach A", world.player, world.multiworld)
        beachB = Region("Beach B", world.player, world.multiworld)
        beachC = Region("Beach C", world.player, world.multiworld)
        beachD = Region("Beach D", world.player, world.multiworld)
        beachE = Region("Beach E", world.player, world.multiworld)
        beachSet = [beachSPlus, beachS, beachA, beachB, beachC, beachD, beachE]

        arcticSPlus = Region("Arctic S+", world.player, world.multiworld)
        arcticS = Region("Arctic S", world.player, world.multiworld)
        arcticA = Region("Arctic A", world.player, world.multiworld)
        arcticB = Region("Arctic B", world.player, world.multiworld)
        arcticC = Region("Arctic C", world.player, world.multiworld)
        arcticD = Region("Arctic D", world.player, world.multiworld)
        arcticE = Region("Arctic E", world.player, world.multiworld)
        arcticSet = [arcticSPlus, arcticS, arcticA, arcticB, arcticC, arcticD, arcticE]

        catacombsSPlus = Region("Catacombs S+", world.player, world.multiworld)
        catacombsS = Region("Catacombs S", world.player, world.multiworld)
        catacombsA = Region("Catacombs A", world.player, world.multiworld)
        catacombsB = Region("Catacombs B", world.player, world.multiworld)
        catacombsC = Region("Catacombs C", world.player, world.multiworld)
        catacombsD = Region("Catacombs D", world.player, world.multiworld)
        catacombsE = Region("Catacombs E", world.player, world.multiworld)
        catacombsSet = [catacombsSPlus, catacombsS, catacombsA, catacombsB, catacombsC, catacombsD, catacombsE]

        skySPlus = Region("Sky S+", world.player, world.multiworld)
        skyS = Region("Sky S", world.player, world.multiworld)
        skyA = Region("Sky A", world.player, world.multiworld)
        skyB = Region("Sky B", world.player, world.multiworld)
        skyC = Region("Sky C", world.player, world.multiworld)
        skyD = Region("Sky D", world.player, world.multiworld)
        skyE = Region("Sky E", world.player, world.multiworld)
        skySet = [skySPlus, skyS, skyA, skyB, skyC, skyD, skyE]

        cosmosSPlus = Region("Cosmos S+", world.player, world.multiworld)
        cosmosS = Region("Cosmos S", world.player, world.multiworld)
        cosmosA = Region("Cosmos A", world.player, world.multiworld)
        cosmosB = Region("Cosmos B", world.player, world.multiworld)
        cosmosC = Region("Cosmos C", world.player, world.multiworld)
        cosmosD = Region("Cosmos D", world.player, world.multiworld)
        cosmosE = Region("Cosmos E", world.player, world.multiworld)
        cosmosSet = [cosmosSPlus, cosmosS, cosmosA, cosmosB, cosmosC, cosmosD, cosmosE]

        regions.extend(rankSet)
        regions.extend(lakeSet)
        regions.extend(beachSet)
        regions.extend(arcticSet)
        regions.extend(catacombsSet)
        regions.extend(skySet)
        regions.extend(cosmosSet)
        if world.options.secrets_enabled:
            secretSPlus = Region("Secret S+", world.player, world.multiworld)
            secretS = Region("Secret S", world.player, world.multiworld)
            secretA = Region("Secret A", world.player, world.multiworld)
            secretB = Region("Secret B", world.player, world.multiworld)
            secretC = Region("Secret C", world.player, world.multiworld)
            secretD = Region("Secret D", world.player, world.multiworld)
            secretE = Region("Secret E", world.player, world.multiworld)
            secretSet = [secretSPlus, secretS, secretA, secretB, secretC, secretD, secretE]
            regions.extend(secretSet)

    # We now need to add these regions to multiworld.regions so that AP knows about their existence.
    world.multiworld.regions += regions


def connect_regions(world: CornerpondWorld) -> None:
    # We have regions now, but still need to connect them to each other.
    # But wait, we no longer have access to the region variables we created in create_all_regions()!
    # Luckily, once you've submitted your regions to multiworld.regions,
    # you can get them at any time using world.get_region(...).
    lakeGen = world.get_region("Lake")
    beachGen = world.get_region("Beach")
    arcticGen = world.get_region("Arctic")
    catacombsGen = world.get_region("Catacombs")
    skyGen = world.get_region("Sky")
    cosmosGen = world.get_region("Cosmos")
    shop = world.get_region("Shop")

    lakeGen.connect(beachGen, "Lake to Beach")
    lakeGen.connect(arcticGen, "Lake to Arctic")
    lakeGen.connect(catacombsGen, "Lake to Catacombs")
    lakeGen.connect(skyGen, "Lake to Sky")
    lakeGen.connect(cosmosGen, "Lake to Cosmos")
    lakeGen.connect(shop, "Lake to Shop")

    if world.options.secrets_enabled:
        secretGen = world.get_region("Secrets")
        lakeGen.connect(secretGen, "Lake to Secrets")

    if world.options.fish_locations == 1:

       # rankSPlus = world.get_region("Rank S+")
       # rankS = world.get_region("Rank S")
       # rankA = world.get_region("Rank A")
       # rankB = world.get_region("Rank B")
       # rankC = world.get_region("Rank C")
       # rankD = world.get_region("Rank D")
       # rankE = world.get_region("Rank E")

        lakeSPlus = world.get_region("Lake S+")
        lakeS = world.get_region("Lake S")
        lakeA = world.get_region("Lake A")
        lakeB = world.get_region("Lake B")
        lakeC = world.get_region("Lake C")
        lakeD = world.get_region("Lake D")
        lakeE = world.get_region("Lake E")

        beachSPlus = world.get_region("Beach S+")
        beachS = world.get_region("Beach S")
        beachA = world.get_region("Beach A")
        beachB = world.get_region("Beach B")
        beachC = world.get_region("Beach C")
        beachD = world.get_region("Beach D")
        beachE = world.get_region("Beach E")

        arcticSPlus = world.get_region("Arctic S+")
        arcticS = world.get_region("Arctic S")
        arcticA = world.get_region("Arctic A")
        arcticB = world.get_region("Arctic B")
        arcticC = world.get_region("Arctic C")
        arcticD = world.get_region("Arctic D")
        arcticE = world.get_region("Arctic E")

        catacombsSPlus = world.get_region("Catacombs S+")
        catacombsS = world.get_region("Catacombs S")
        catacombsA = world.get_region("Catacombs A")
        catacombsB = world.get_region("Catacombs B")
        catacombsC = world.get_region("Catacombs C")
        catacombsD = world.get_region("Catacombs D")
        catacombsE = world.get_region("Catacombs E")

        skySPlus = world.get_region("Sky S+")
        skyS = world.get_region("Sky S")
        skyA = world.get_region("Sky A")
        skyB = world.get_region("Sky B")
        skyC = world.get_region("Sky C")
        skyD = world.get_region("Sky D")
        skyE = world.get_region("Sky E")

        cosmosSPlus = world.get_region("Cosmos S+")
        cosmosS = world.get_region("Cosmos S")
        cosmosA = world.get_region("Cosmos A")
        cosmosB = world.get_region("Cosmos B")
        cosmosC = world.get_region("Cosmos C")
        cosmosD = world.get_region("Cosmos D")
        cosmosE = world.get_region("Cosmos E")

        lakeGen.connect(lakeSPlus, "Lake Rank S+")
        lakeGen.connect(lakeS, "Lake Rank S")
        lakeGen.connect(lakeA, "Lake Rank A")
        lakeGen.connect(lakeB, "Lake Rank B")
        lakeGen.connect(lakeC, "Lake Rank C")
        lakeGen.connect(lakeD, "Lake Rank D")
        lakeGen.connect(lakeE, "Lake Rank E")

        beachGen.connect(beachSPlus, "Beach Rank S+")
        beachGen.connect(beachS, "Beach Rank S")
        beachGen.connect(beachA, "Beach Rank A")
        beachGen.connect(beachB, "Beach Rank B")
        beachGen.connect(beachC, "Beach Rank C")
        beachGen.connect(beachD, "Beach Rank D")
        beachGen.connect(beachE, "Beach Rank E")

        arcticGen.connect(arcticSPlus, "Arctic Rank S+")
        arcticGen.connect(arcticS, "Arctic Rank S")
        arcticGen.connect(arcticA, "Arctic Rank A")
        arcticGen.connect(arcticB, "Arctic Rank B")
        arcticGen.connect(arcticC, "Arctic Rank C")
        arcticGen.connect(arcticD, "Arctic Rank D")
        arcticGen.connect(arcticE, "Arctic Rank E")

        catacombsGen.connect(catacombsSPlus, "Catacombs Rank S+")
        catacombsGen.connect(catacombsS, "Catacombs Rank S")
        catacombsGen.connect(catacombsA, "Catacombs Rank A")
        catacombsGen.connect(catacombsB, "Catacombs Rank B")
        catacombsGen.connect(catacombsC, "Catacombs Rank C")
        catacombsGen.connect(catacombsD, "Catacombs Rank D")
        catacombsGen.connect(catacombsE, "Catacombs Rank E")

        skyGen.connect(skySPlus, "Sky Rank S+")
        skyGen.connect(skyS, "Sky Rank S")
        skyGen.connect(skyA, "Sky Rank A")
        skyGen.connect(skyB, "Sky Rank B")
        skyGen.connect(skyC, "Sky Rank C")
        skyGen.connect(skyD, "Sky Rank D")
        skyGen.connect(skyE, "Sky Rank E")

        cosmosGen.connect(cosmosSPlus, "Cosmos Rank S+")
        cosmosGen.connect(cosmosS, "Cosmos Rank S")
        cosmosGen.connect(cosmosA, "Cosmos Rank A")
        cosmosGen.connect(cosmosB, "Cosmos Rank B")
        cosmosGen.connect(cosmosC, "Cosmos Rank C")
        cosmosGen.connect(cosmosD, "Cosmos Rank D")
        cosmosGen.connect(cosmosE, "Cosmos Rank E")





        if world.options.secrets_enabled:
            secretSPlus = world.get_region("Secret S+")
            secretS = world.get_region("Secret S")
            secretA = world.get_region("Secret A")
            secretB = world.get_region("Secret B")
            secretC = world.get_region("Secret C")
            secretD = world.get_region("Secret D")
            secretE = world.get_region("Secret E")

            secretGen.connect(secretSPlus, "Secret Rank S+")
            secretGen.connect(secretS, "Secret Rank S")
            secretGen.connect(secretA, "Secret Rank A")
            secretGen.connect(secretB, "Secret Rank B")
            secretGen.connect(secretC, "Secret Rank C")
            secretGen.connect(secretD, "Secret Rank D")
            secretGen.connect(secretE, "Secret Rank E")

            # rankSPlus.connect(secretSPlus, "Secret Rank S+")
            # rankS.connect(secretS, "Secret Rank S")
            # rankA.connect(secretA, "Secret Rank A")
            # rankB.connect(secretB, "Secret Rank B")
            # rankC.connect(secretC, "Secret Rank C")
            # rankD.connect(secretD, "Secret Rank D")
            # rankE.connect(secretE, "Secret Rank E")
