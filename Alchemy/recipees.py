from classes import Recipe, Card
from Alchemy.pools import build_alchemy_pool
from Alchemy.cards import Grind, Ingredients

class StormEmblem(Card):
    name = "StormEmblem"
    def play(self, state: State, rng: random.Random):
        pass

StormEmblem = Recipe(
    name="StormEmblem",
    level=20,
    thresholds = [13200, 26000, 49900, 151000],
    deck_size=7,
    recipe_card_cls=StormEmblem,
    pool_builder=build_alchemy_pool,
)

class AquaticIncense(Card):
    name = "AquaticIncense"
    def play(self, state: State, rng: random.Random):
        pass

AquaticIncense = Recipe(
    name="AquaticIncense",
    level=19,
    thresholds = [12500, 28600, 59800, 152000],
    deck_size=7,
    recipe_card_cls=AquaticIncense,
    pool_builder=build_alchemy_pool,
)

class WoodIncense(Card):
    name = "WoodIncense"
    def play(self, state: State, rng: random.Random):
        def finalizer():
            if max(state.a, state.b) > min(state.a, state.b) * 5:
                state.multiplyLowest(3)
        state.finalizers.insert(0, finalizer)   

WoodIncense = Recipe(
    name="WoodIncense",
    level=19,
    thresholds = [27800, 86700, 154000, 547000],
    deck_size=8,
    recipe_card_cls=WoodIncense,
    pool_builder=build_alchemy_pool,
)

class AntiItchRoller(Card):
    name = "AntiItchRoller"
    def play(self, state: State, rng: random.Random):
        pass

AntiItchRoller = Recipe(
    name="AntiItchRoller",
    level=18,
    thresholds = [606, 3670, 7840, 43200],
    deck_size=5,
    recipe_card_cls=AntiItchRoller,
    pool_builder=build_alchemy_pool,
)

class ColdSealGel(Card):
    name = "ColdSealGel"
    def play(self, state: State, rng: random.Random):
        pass

ColdSealGel = Recipe(
    name="ColdSealGel",
    level=17,
    thresholds = [9990, 18300, 34900, 107000],
    deck_size=7,
    recipe_card_cls=ColdSealGel,
    pool_builder=build_alchemy_pool,
    star_goal=4
)

class BottledBlizard(Card):
    name = "BottledBlizard"
    def play(self, state: State, rng: random.Random):
        pass

BottledBlizard = Recipe(
    name="BottledBlizard",
    level=16,
    thresholds = [5100, 13000, 23300, 66500],
    deck_size=6,
    recipe_card_cls=BottledBlizard,
    pool_builder=build_alchemy_pool,
)

class FrostAntidote(Card):
    name = "FrostAntidote"
    def play(self, state: State, rng: random.Random):
        def finalizer():
            if max(state.a, state.b) > min(state.a, state.b) * 3:
                state.multiplyLowest(2)
        state.finalizers.insert(0, finalizer)        

FrostAntidote = Recipe(
    name="FrostAntidote",
    level=16,
    thresholds = [2450, 11600, 35800, 133000],
    deck_size=6,
    recipe_card_cls=FrostAntidote,
    pool_builder=build_alchemy_pool,
)

class RepellentSachet(Card):
    name = "RepellentSachet"
    def play(self, state: State, rng: random.Random):
        pass

RepellentSachet = Recipe(
    name="RepellentSachet",
    level=15,
    thresholds = [5280, 11800, 21200, 53000],
    deck_size=7,
    recipe_card_cls=RepellentSachet,
    pool_builder=build_alchemy_pool,
)

class CompoundAntidote(Card):
    name = "CompoundAntidote"
    def play(self, state: State, rng: random.Random):
        pass

CompoundAntidote = Recipe(
    name="CompoundAntidote",
    level=14,
    thresholds = [4100, 7660, 10900, 26000],
    deck_size=6,
    recipe_card_cls=CompoundAntidote,
    pool_builder=build_alchemy_pool,
)

class EarthAntidote(Card):
    name = "EarthAntidote"
    def play(self, state: State, rng: random.Random):
        state.earth_antidote_multiplier = 2

EarthAntidote = Recipe(
    name="EarthAntidote",
    level=14,
    thresholds = [6130, 28351, 47100, 107477],
    deck_size=8,
    recipe_card_cls=EarthAntidote,
    pool_builder=build_alchemy_pool,
    star_goal=4
)

class BasicAntidote(Card):
    name = "BasicAntidote"
    def play(self, state: State, rng: random.Random):
        pass

BasicAntidote = Recipe(
    name="BasicAntidote",
    level=13,
    thresholds = [2120, 4500, 8030, 20300],
    deck_size=7,
    recipe_card_cls=BasicAntidote,
    pool_builder=build_alchemy_pool,
)

class EarthEssence(Card):
    name = "EarthEssence"
    def play(self, state: State, rng: random.Random):
        pass

EarthEssence = Recipe(
    name="EarthEssence",
    level=12,
    thresholds = [2980, 4550, 6120, 10000],
    deck_size=6,
    recipe_card_cls=EarthEssence,
    pool_builder=build_alchemy_pool,
)

class ExtractionFlask(Card):
    name = "ExtractionFlask"
    def play(self, state: State, rng: random.Random):
        pass

ExtractionFlask = Recipe(
    name="ExtractionFlask",
    level=12,
    thresholds = [4460, 6270, 8230, 13200],
    deck_size=7,
    recipe_card_cls=ExtractionFlask,
    pool_builder=build_alchemy_pool,
)

class RefinedIllusionPotion(Card):
    name = "RefinedIllusionPotion"
    def play(self, state: State, rng: random.Random):
        pass

RefinedIllusionPotion = Recipe(
    name="RefinedIllusionPotion",
    level=11,
    thresholds = [3530, 5150, 6640, 10900],
    deck_size=7,
    recipe_card_cls=RefinedIllusionPotion,
    pool_builder=build_alchemy_pool,
)


class FirewardRing(Card):
    name = "FirewardRing"
    def play(self, state: State, rng: random.Random):
        state.modifyRandom(15, rng)

FirewardRing = Recipe(
    name="FirewardRing",
    level=10,
    thresholds = [6200, 8000, 10200, 12120],
    deck_size=9,
    recipe_card_cls=FirewardRing,
    pool_builder=build_alchemy_pool,
    star_goal=4
)

class SoothingTonic(Card):
    name = "SoothingTonic"
    def play(self, state: State, rng: random.Random):
        def hook(card: Card):
            state.modifyHighest(3)
        state.hooks.insert(0, hook)

SoothingTonic = Recipe(
    name="SoothingTonic",
    level=9,
    thresholds = [3290, 4300, 5625, 7000],
    deck_size=8,
    recipe_card_cls=SoothingTonic,
    pool_builder=build_alchemy_pool,
    star_goal=2
)

class IllusionPotion(Card):
    name = "IllusionPotion"
    def play(self, state: State, rng: random.Random):
        def hook(card: Card):
            state.modifyLowest(1)
        state.hooks.insert(0, hook)

IllusionPotion = Recipe(
    name="IllusionPotion",
    level=9,
    thresholds = [2200, 3300, 4700, 5570],
    deck_size=8,
    recipe_card_cls=IllusionPotion,
    pool_builder=build_alchemy_pool,
    star_goal=2
)

class WarmingIncense(Card):
    name = "WarmingEssence"
    def play(self, state: State, rng: random.Random):
        def hook(card: Card):
            if isinstance(card, Grind):
                card.play(state, rng)
        state.hooks.insert(0, hook)

WarmingIncense = Recipe(
    name="WarmingIncense",
    level=8,
    thresholds = [1025, 1400, 1650, 2180],
    deck_size=6,
    recipe_card_cls=WarmingIncense,
    pool_builder=build_alchemy_pool,
    star_goal=2
)

class CalmWindIncense(Card):
    name = "CalmWindIncense"
    def play(self, state: State, rng: random.Random):
        def hook(card: Card):
            if isinstance(card, Ingredients):
                card.play(state, rng)
        state.hooks.insert(0, hook)

CalmWindIncense = Recipe(
    name="CalmWindIncense",
    level=8,
    thresholds = [700, 1890, 2470, 3720],
    deck_size=6,
    recipe_card_cls=CalmWindIncense,
    pool_builder=build_alchemy_pool,
    star_goal=2
)

class CalmingWarmdust(Card):
    name = "CalmingWarmdust"
    def play(self, state: State, rng: random.Random):
        def hook(card: Card):
            state.modifyHighest(3)

        state.hooks.insert(0, hook)

CalmingWarmdust = Recipe(
    name="CalmingWarmdust",
    level=7,
    thresholds = [1080, 1800, 2180, 2860],
    deck_size=7,
    recipe_card_cls=CalmingWarmdust,
    pool_builder=build_alchemy_pool,
    star_goal=1
)

class Warmdust(Card):
    name = "Warmdust"
    def play(self, state: State, rng: random.Random):
        def hook(card: Card):
            state.modifyLowest(1)
        state.hooks.insert(0, hook)

Warmdust = Recipe(
    name="Warmdust",
    level=7,
    thresholds = [920, 1230, 1600, 2070],
    deck_size=7,
    recipe_card_cls=Warmdust,
    pool_builder=build_alchemy_pool,
    star_goal=1
)


class CalmingBouquet(Card):
    name = "CalmingBouquet"
    def play(self, state: State, rng: random.Random):
        pass

CalmingBouquet = Recipe(
    name="CalmingBouquet",
    level=6,
    thresholds = [240, 340, 460, 650],
    deck_size=6,
    recipe_card_cls=CalmingBouquet,
    pool_builder=build_alchemy_pool,
    star_goal=2
)


class MagicArrow(Card):
    name = "MagicArrow"
    def play(self, state: State, rng: random.Random):
        pass

MagicArrow = Recipe(
    name="MagicArrow",
    level=4,
    thresholds = [162, 220, 270],
    deck_size=5,
    recipe_card_cls=MagicArrow,
    pool_builder=build_alchemy_pool,
)

class GrowthSerum(Card):
    name = "GrowthSerum"
    def play(self, state: State, rng: random.Random):
        pass

GrowthSerum = Recipe(
    name="GrowthSerum",
    level=1,
    thresholds = [12, 32],
    deck_size=3,
    recipe_card_cls=GrowthSerum,
    pool_builder=build_alchemy_pool,
)
