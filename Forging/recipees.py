from classes import Recipe, Card
from Forging.pools import build_forging_pool

class LightproofBrush(Card):
    name = "LightproofBrush"
    def play(self, state: State, rng: random.Random):
        state.retrigger_unseen = True

LightproofBrush = Recipe(
    name="LightproofBrush",
    level=20,
    thresholds = [813, 52100, 235000, 737000],
    deck_size=6,
    recipe_card_cls=LightproofBrush,
    pool_builder=build_forging_pool,
)

class Dustbrush(Card):
    name = "Dustbrush"
    def play(self, state: State, rng: random.Random):
        pass

Dustbrush = Recipe(
    name="Dustbrush",
    level=20,
    thresholds = [114, 12400, 78100, 178000],
    deck_size=6,
    recipe_card_cls=Dustbrush,
    pool_builder=build_forging_pool,
)

class StoneJar(Card):
    name = "StoneJar"
    def play(self, state: State, rng: random.Random):
        pass

StoneJar = Recipe(
    name="StoneJar",
    level=19,
    thresholds = [150, 5400, 17800, 78000],
    deck_size=5,
    recipe_card_cls=StoneJar,
    pool_builder=build_forging_pool,
    star_goal=4
)

class ArmoredBodysuit(Card):
    name = "ArmoredBodysuit"
    def play(self, state: State, rng: random.Random):
        state.armored_body_suit_charge = 3

ArmoredBodysuit = Recipe(
    name="ArmoredBodysuit",
    level=18,
    thresholds = [3580, 52200, 213000, 724000],
    deck_size=6,
    recipe_card_cls=ArmoredBodysuit,
    pool_builder=build_forging_pool,
)

class ArmoredHelmet(Card):
    name = "ArmoredHelmet"
    def play(self, state: State, rng: random.Random):
        pass

ArmoredHelmet = Recipe(
    name="ArmoredHelmet",
    level=18,
    thresholds = [1460, 16000, 62200, 248000],
    deck_size=7,
    recipe_card_cls=ArmoredHelmet,
    pool_builder=build_forging_pool,
    star_goal=4
)

class WindGaugeStaff(Card):
    name = "WindGaugeStaff"
    def play(self, state: State, rng: random.Random):
        pass

WindGaugeStaff = Recipe(
    name="WindGaugeStaff",
    level=17,
    thresholds = [162, 7650, 56400, 142000],
    deck_size=6,
    recipe_card_cls=WindGaugeStaff,
    pool_builder=build_forging_pool,
    star_goal=4
)

class FrostDagger(Card):
    name = "FrostDagger"
    def play(self, state: State, rng: random.Random):
        pass

FrostDagger = Recipe(
    name="FrostDagger",
    level=16,
    thresholds = [486, 7650, 27300, 59300],
    deck_size=5,
    recipe_card_cls=FrostDagger,
    pool_builder=build_forging_pool,
    star_goal=4
)

class ProtectivePickHammer(Card):
    name = "ProtectivePickHammer"
    def play(self, state: State, rng: random.Random):
        state.protective_pick_hammer_played

ProtectivePickHammer = Recipe(
    name="ProtectivePickHammer",
    level=15,
    thresholds = [1650, 9894, 33666, 129234],
    deck_size=6,
    recipe_card_cls=ProtectivePickHammer,
    pool_builder=build_forging_pool,
)

class PickHammer(Card):
    name = "PickHammer"
    def play(self, state: State, rng: random.Random):
        pass

PickHammer = Recipe(
    name="PickHammer",
    level=15,
    thresholds = [1110, 4640, 20000, 91500],
    deck_size=6,
    recipe_card_cls=PickHammer,
    pool_builder=build_forging_pool,
)

class HerbTray(Card):
    name = "HerbTray"
    def play(self, state: State, rng: random.Random):
        pass

HerbTray = Recipe(
    name="HerbTray",
    level=14,
    thresholds = [234, 11100, 30100, 97000],
    deck_size=7,
    recipe_card_cls=HerbTray,
    pool_builder=build_forging_pool,
    star_goal=4
)

class MitrhilMortar(Card):
    name = "MitrhilMortar"
    def play(self, state: State, rng: random.Random):
        pass

MitrhilMortar = Recipe(
    name="MitrhilMortar",
    level=13,
    thresholds = [450, 6570, 16800, 37200],
    deck_size=5,
    recipe_card_cls=MitrhilMortar,
    pool_builder=build_forging_pool,
    star_goal=4
)

class ThermoChest(Card):
    name = "ThermoChest"
    def play(self, state: State, rng: random.Random):
        pass

ThermoChest = Recipe(
    name="ThermoChest",
    level=12,
    thresholds = [1250, 4490, 24000, 51000],
    deck_size=6,
    recipe_card_cls=ThermoChest,
    pool_builder=build_forging_pool,
    star_goal=4
)


class IronMixingDish(Card):
    name = "IronMixingDish"
    def play(self, state: State, rng: random.Random):
        pass

IronMixingDish = Recipe(
    name="IronMixingDish",
    level=11,
    thresholds = [1490, 11800, 26700, 49000],
    deck_size=7,
    recipe_card_cls=IronMixingDish,
    pool_builder=build_forging_pool,
    star_goal=4
)

class FirefangSword(Card):
    def play(self, state: State, rng: random.Random):
        state.forge_export_retrigger_30 = True

FirefangSword = Recipe(
    name="FirefangSword",
    level=10,
    thresholds = [6940, 22800, 49945, 77000],
    deck_size=8,
    recipe_card_cls=FirefangSword,
    pool_builder=build_forging_pool,
    star_goal=4
)

class FireproofHelm(Card):
    name = "FireproofHelm"
    def play(self, state: State, rng: random.Random):
        state.forge_charge_counter = 3

FireproofHelm = Recipe(
    name="FireproofHelm",
    level=10,
    thresholds = [6600, 20200, 40400, 51300],
    deck_size=8,
    recipe_card_cls=FireproofHelm,
    pool_builder=build_forging_pool,
    star_goal=4
)


class FlameguardPlate(Card):
    name = "FlameguardPlate"
    def play(self, state: State, rng: random.Random):
        pass

FlameguardPlate = Recipe(
    name="FlameguardPlate",
    level=9,
    thresholds = [3480, 10500, 20530, 44500],
    deck_size=8,
    recipe_card_cls=FlameguardPlate,
    pool_builder=build_forging_pool,
    star_goal=3
)


class WarmStoneArmor(Card):
    name = "WarmStoneArmor"
    def play(self, state: State, rng: random.Random):
        low = state.lowest()
        high = state.highest()
        def finalizer():
            if state.total_artisan_triggers > 5:
                state.modifyBoth(3)
        state.finalizers.insert(0, finalizer)

WarmStoneArmor = Recipe(
    name="WarmStoneArmor",
    level=8,
    thresholds = [1000, 3860, 7000, 11000],
    deck_size=7,
    recipe_card_cls=WarmStoneArmor,
    pool_builder=build_forging_pool,
)

class StoneArmor(Card):
    name = "StoneArmor"
    def play(self, state: State, rng: random.Random):
        pass

StoneArmor = Recipe(
    name="StoneArmor",
    level=7,
    thresholds = [1100, 1915, 2670, 3510],
    deck_size=7,
    recipe_card_cls=StoneArmor,
    pool_builder=build_forging_pool,
)

class ChillGuardArmor(Card):
    name = "ChillGuardArmor"
    def play(self, state: State, rng: random.Random):
        pass

ChillGuardArmor = Recipe(
    name="ChillGuardArmor",
    level=6,
    thresholds = [220, 550, 750, 1075],
    deck_size=7,
    recipe_card_cls=ChillGuardArmor,
    pool_builder=build_forging_pool,
    star_goal=2
)


class CoperStewPot(Card):
    name = "CoperStewPot"
    def play(self, state: State, rng: random.Random):
        state.forge_export_retrigger_30 = True

CoperStewPot = Recipe(
    name="CoperStewPot",
    level=5,
    thresholds = [240, 425, 555, 1050],
    deck_size=5,
    recipe_card_cls=CoperStewPot,
    pool_builder=build_forging_pool,
    star_goal=2
)

class CarvedBox(Card):
    name = "CarvedBox"
    def play(self, state: State, rng: random.Random):
        state.forge_charge_counter = 1

CarvedBox = Recipe(
    name="CarvedBox",
    level=5,
    thresholds = [100, 133, 180, 261],
    deck_size=4,
    recipe_card_cls=CarvedBox,
    pool_builder=build_forging_pool,
    star_goal=1
)

class FineCarver(Card):
    name = "FineCarver"
    def play(self, state: State, rng: random.Random):
        pass

FineCarver = Recipe(
    name="FineCarver",
    level=3,
    thresholds = [32, 100],
    deck_size=5,
    recipe_card_cls=FineCarver,
    pool_builder=build_forging_pool,
    star_goal=1
)

class CoperMask(Card):
    name = "CoperMask"
    def play(self, state: State, rng: random.Random):
        pass

CoperMask = Recipe(
    name="CoperMask",
    level=2,
    thresholds = [15, 30],
    deck_size=4,
    recipe_card_cls=CoperMask,
    pool_builder=build_forging_pool,
)

class CopperCarver(Card):
    name = "CopperCarver"
    def play(self, state: State, rng: random.Random):
        pass

CopperCarver = Recipe(
    name="CopperCarver",
    level=1,
    thresholds = [6, 8],
    deck_size=3,
    recipe_card_cls=CopperCarver,
    pool_builder=build_forging_pool,
)