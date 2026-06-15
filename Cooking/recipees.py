from classes import Recipe, Card
from Cooking.pools import build_cooking_pool

class MidnightTea(Card):
    name = "MidnightTea"
    def play(self, state: State, rng: random.Random):
        state.midnight_tea_played = True

MidnightTea = Recipe(
    name="MidnightTea",
    level=20,
    thresholds=[21800, 63200, 119000, 265000],
    deck_size=7,
    recipe_card_cls=MidnightTea,
    pool_builder=build_cooking_pool,
)

class PoppingCandy(Card):
    name = "PoppingCandy"
    def play(self, state: State, rng: random.Random):
        pass

PoppingCandy = Recipe(
    name="PoppingCandy",
    level=19,
    thresholds=[13800, 32300, 68700, 118000],
    deck_size=7,
    recipe_card_cls=PoppingCandy,
    pool_builder=build_cooking_pool,
)

class SweetBeanCandy(Card):
    name = "SweetBeanCandy"
    def play(self, state: State, rng: random.Random):
        pass

SweetBeanCandy = Recipe(
    name="SweetBeanCandy",
    level=18,
    thresholds=[11900, 19000, 35000, 73000],
    deck_size=6,
    recipe_card_cls=SweetBeanCandy,
    pool_builder=build_cooking_pool,
)

class SweetBeanJuice(Card):
    name = "SweetBeanJuice"
    def play(self, state: State, rng: random.Random):
        low = state.lowest()
        high = state.highest()
        def finalizer():
            for i in range(len(state.deck) - 3):
                window = state.deck[i:i+4]
                names = {obj.name for obj in window}
                if len(names) == 1:
                    state.modifyBoth(20)
                    break
        state.finalizers.insert(0, finalizer)

SweetBeanJuice = Recipe(
    name="SweetBeanJuice",
    level=17,
    thresholds=[7860, 30300, 45700, 85400],
    deck_size=7,
    recipe_card_cls=SweetBeanJuice,
    pool_builder=build_cooking_pool,
)

class SweetBeanShavedIce(Card):
    name = "SweetBeanShavedIce"
    def play(self, state: State, rng: random.Random):
        pass

SweetBeanShavedIce = Recipe(
    name="SweetBeanShavedIce",
    level=17,
    thresholds=[1800, 11300, 20900, 30800],
    deck_size=5,
    recipe_card_cls=SweetBeanShavedIce,
    pool_builder=build_cooking_pool,
)

class ShavedIce(Card):
    name = "ShavedIce"
    def play(self, state: State, rng: random.Random):
        pass

ShavedIce = Recipe(
    name="ShavedIce",
    level=16,
    thresholds=[4610, 29900, 31400, 71900],
    deck_size=7,
    recipe_card_cls=ShavedIce,
    pool_builder=build_cooking_pool,
    star_goal=4
)

class CoolCandiedSkewer(Card):
    name = "CoolCandiedSkewer"
    def play(self, state: State, rng: random.Random):
        pass

CoolCandiedSkewer = Recipe(
    name="CoolCandiedSkewer",
    level=15,
    thresholds=[5570, 12800, 20500, 30000],
    deck_size=6,
    recipe_card_cls=CoolCandiedSkewer,
    pool_builder=build_cooking_pool,
    star_goal=4
)

class HealthyCandiedSkewer(Card):
    name = "HealthyCandiedSkewer"
    def play(self, state: State, rng: random.Random):
        def finalizer():
            low = state.lowest()
            high = state.highest()
            setattr(state, high, getattr(state, low))
        state.finalizers.insert(0, finalizer)

HealthyCandiedSkewer = Recipe(
    name="HealthyCandiedSkewer",
    level=14,
    thresholds=[2400, 6560, 11200, 21600],
    deck_size=6,
    recipe_card_cls=HealthyCandiedSkewer,
    pool_builder=build_cooking_pool,
    star_goal=4
)

class RoastedCorn(Card):
    name = "RoastedCorn"
    thresholds = [2030, 5190, 8250, 14300]
    def play(self, state: State, rng: random.Random):
        low = state.lowest()
        high = state.highest()
        state.cut_affects_lowest = True

RoastedCorn = Recipe(
    name="RoastedCorn",
    level=13,
    thresholds=[2030, 5190, 8250, 14300],
    deck_size=5,
    recipe_card_cls=RoastedCorn,
    pool_builder=build_cooking_pool,
    star_goal=4
)

class Popcorn(Card):
    name = "Popcorn"
    thresholds = [2080, 5290, 8640, 15200]
    def play(self, state: State, rng: random.Random):
        state.cut_affects_lowest = True

Popcorn = Recipe(
    name="Popcorn",
    level=13,
    thresholds=[2080, 5290, 8640, 15200],
    deck_size=5,
    recipe_card_cls=Popcorn,
    pool_builder=build_cooking_pool,
)

class EarthyFlatbread(Card):
    name = "EarthyFlatbread"
    def play(self, state: State, rng: random.Random):
        pass


EarthyFlatbread = Recipe(
    name="EarthyFlatbread",
    level=12,
    thresholds=[3950, 9630, 15100, 26500],
    deck_size=6,
    recipe_card_cls=EarthyFlatbread,
    pool_builder=build_cooking_pool,
)

class SaltedCornChips(Card):
    name = "SaltedCornChips"
    def play(self, state: State, rng: random.Random):
        pass

SaltedCornChips = Recipe(
    name="SaltedCornChips",
    level=11,
    thresholds=[1810, 4620, 7380, 12300],
    deck_size=5,
    recipe_card_cls=SaltedCornChips,
    pool_builder=build_cooking_pool,
)

class CrispyBlackroot(Card):
    name = "CrispyBlackroot"
    def play(self, state: State, rng: random.Random):
        pass

CrispyBlackroot = Recipe(
    name="CrispyBlackroot",
    level=11,
    thresholds=[5920, 13800, 21100, 36200],
    deck_size=7,
    recipe_card_cls=CrispyBlackroot,
    pool_builder=build_cooking_pool,
)

class OddSweet(Card):
    name = "PinkrootStew"
    def play(self, state: State, rng: random.Random):
        def finalizer():
            if abs(state.a - state.b) < 5:
                state.modifyBoth(5)
        state.finalizers.insert(0, finalizer)

OddSweet = Recipe(
    name="OddSweet",
    level=10,
    thresholds=[3530, 7650, 11440, 20700],
    deck_size=8,
    recipe_card_cls=OddSweet,
    pool_builder=build_cooking_pool,
    star_goal=4
)

class PinkrootStew(Card):
    name = "PinkrootStew"
    def play(self, state: State, rng: random.Random):
        pass

PinkrootStew = Recipe(
    name="PinkrootStew",
    level=9,
    thresholds=[3530, 7650, 11440, 20700],
    deck_size=7,
    recipe_card_cls=PinkrootStew,
    pool_builder=build_cooking_pool,
    star_goal=3
)

class DriedMushroom(Card):
    name = "DriedMushroom"
    def play(self, state: State, rng: random.Random):
        def finalizer():
            if state.totel_heat_control_triggers >= 7:
                state.modifyBoth(3)
        state.finalizers.insert(0, finalizer)

DriedMushroom = Recipe(
    name="DriedMushroom",
    level=8,
    thresholds=[675, 1520, 2560, 5260],
    deck_size=5,
    recipe_card_cls=DriedMushroom,
    pool_builder=build_cooking_pool,
)

class ShroomStirFry(Card):
    name = "ShroomStirFry"
    def play(self, state: State, rng: random.Random):
        pass

ShroomStirFry = Recipe(
    name="ShroomStirFry",
    level=7,
    thresholds=[715, 1400, 2150, 3570],
    deck_size=6,
    recipe_card_cls=ShroomStirFry,
    pool_builder=build_cooking_pool,
    star_goal=2
)

class SpicyDryFruit(Card):
    name = "SpicyDryFruit"
    def play(self, state: State, rng: random.Random):
        pass

SpicyDryFruit = Recipe(
    name="SpicyDryFruit",
    level=6,
    thresholds=[810, 1375, 1980, 3480],
    deck_size=7,
    recipe_card_cls=SpicyDryFruit,
    pool_builder=build_cooking_pool,
)

class SaltedDryFruit(Card):
    name="SaltedDryFruit",
    def play(self, state: State, rng: random.Random):
        pass

SaltedDryFruit = Recipe(
    name="SaltedDryFruit",
    level=6,
    thresholds=[350, 675, 1015, 1715],
    deck_size=5,
    recipe_card_cls=SaltedDryFruit,
    pool_builder=build_cooking_pool,
)

class SaltedRaisin(Card):
    name="SaltedRaisin",
    def play(self, state: State, rng: random.Random):
        state.cut_always_max = True

SaltedRaisin = Recipe(
    name="SaltedRaisin",
    level=5,
    thresholds=[117, 170, 289, 525],
    deck_size=4,
    recipe_card_cls=SaltedRaisin,
    pool_builder=build_cooking_pool,
    star_goal=1
)

class GrapeVinegar(Card):
    name="GrapeVinegar",
    def play(self, state: State, rng: random.Random):
        pass

GrapeVinegar = Recipe(
    name="GrapeVinegar",
    level=5,
    thresholds=[320, 610, 1090, 1740],
    deck_size=6,
    recipe_card_cls=GrapeVinegar,
    pool_builder=build_cooking_pool,
    star_goal=1
)

class SpiceBread(Card):
    name="SpiceBread",
    def play(self, state: State, rng: random.Random):
        pass

SpiceBread = Recipe(
    name="SpiceBread",
    level=4,
    thresholds=[112, 255, 560],
    deck_size=5,
    recipe_card_cls=SpiceBread,
    pool_builder=build_cooking_pool,
)

class Toast(Card):
    name="Toast",
    def play(self, state: State, rng: random.Random):
        pass

Toast = Recipe(
    name="Toast",
    level=3,
    thresholds=[70, 160],
    deck_size=5,
    recipe_card_cls=Toast,
    pool_builder=build_cooking_pool,
)

class Flatbreat(Card):
    name="Flatbreat",
    def play(self, state: State, rng: random.Random):
        pass

Flatbreat = Recipe(
    name="Flatbreat",
    level=2,
    thresholds=[25, 60],
    deck_size=4,
    recipe_card_cls=Flatbreat,
    pool_builder=build_cooking_pool,
)

class RoundBread(Card):
    name="RoundBread",
    def play(self, state: State, rng: random.Random):
        pass

RoundBread = Recipe(
    name="RoundBread",
    level=1,
    thresholds=[6, 8],
    deck_size=3,
    recipe_card_cls=RoundBread,
    pool_builder=build_cooking_pool,
)