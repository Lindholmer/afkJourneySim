from classes import *
from Cooking.cards import *
from buildCardPool import *

BASE_COOKING_POOL = {
    HeatControl: CardSpec(HeatControl, 0, 1),
    Cut: CardSpec(Cut, 0, 1),
    Season: CardSpec(Season, 0, 1),
    SlowCook: CardSpec(SlowCook, 0, 1),
    Ferment: CardSpec(Ferment, 0, 1),
    Bake: CardSpec(Bake, 0, 1),
    ExactCook: CardSpec(ExactCook, 0, 1),
    Banquet: CardSpec(Banquet, 0, 1),
}

POOL_COOKING_BASE_STEPS = {
    1: [Modify(Season, max_count_delta=1), Modify(Cut, max_count_delta=2)],
    2: [Modify(HeatControl, max_count_delta=1), Modify(Cut, max_count_delta=1)],
    3: [Modify(HeatControl, max_count_delta=1)],
    4: [Modify(SlowCook, max_count_delta=1), Modify(HeatControl, max_count_delta=1)],
    5: [Modify(SlowCook, max_count_delta=1), Modify(HeatControl, max_count_delta=1)],
    7: [Modify(Ferment, max_count_delta=2)],
    10: [Modify(Bake, max_count_delta=1)],
    13: [Modify(ExactCook, max_count_delta=1)],
    16: [Modify(Banquet, max_count_delta=1)]
}

POOL_COOKING_UPGRADE_STEPS = {
    2: [Modify(Cut, level_delta=+1)],
    3: [Modify(Cut, level_delta=+1)],
    4: [Modify(Cut, level_delta=+1)],
    5: [Modify(HeatControl, level_delta=+1), Modify(SlowCook, level_delta=+1)],
    6: [Modify(HeatControl, level_delta=+1), Modify(Cut, level_delta=+1)],
    7: [Modify(HeatControl, level_delta=+1)],
    8: [Modify(SlowCook, level_delta=+1), Modify(Ferment, level_delta=+1)],
    9: [Modify(HeatControl, level_delta=+1), Modify(Cut, level_delta=+1)],
    10: [Modify(HeatControl, level_delta=+1)],
    11: [Modify(Cut, level_delta=+1)],
    12: [Modify(SlowCook, level_delta=+1)],
    13: [Modify(Cut, level_delta=+1)],
    14: [Modify(Bake, level_delta=+1)],
    15: [Modify(Cut, max_count_delta=+1), Modify(HeatControl, level_delta=+1)],
    16: [Modify(Cut, level_delta=+1)],
    17: [Modify(HeatControl, level_delta=+1)],
    18: [Modify(SlowCook, level_delta=+1)],
    19: [Modify(Ferment, level_delta=+1)],
    20: [Modify(ExactCook, level_delta=+1)]
}

def build_cooking_pool(level: int, upgraded: bool):
    return build_pool(
        BASE_COOKING_POOL,
        POOL_COOKING_BASE_STEPS,
        POOL_COOKING_UPGRADE_STEPS,
        level,
        upgraded,
    )