from classes import *
from Alchemy.cards import *
from buildCardPool import *

BASE_ALCHEMY_POOL = {
    Grind: CardSpec(Grind, 0, 1),
    Ingredients: CardSpec(Ingredients, 0, 1),
    Distill: CardSpec(Distill, 0, 1),
    Enchant: CardSpec(Enchant, 0, 1),
    Fuse: CardSpec(Fuse, 0, 1),
    Overload: CardSpec(Overload, 0, 1),
    Overcharge: CardSpec(Overcharge, 0, 1),
    Harmonia: CardSpec(Harmonia, 0, 1),
    Crystallize: CardSpec(Crystallize, 1, 1),
    Reversal: CardSpec(Reversal, 0, 1),
    Conflux: CardSpec(Conflux, 0, 1),
}


POOL_ALCHEMY_BASE_STEPS = {
    1: [Modify(Grind, max_count_delta=2), Modify(Ingredients, max_count_delta=2)],
    2: [Modify(Distill, max_count_delta=1)],
    4: [Modify(Enchant, max_count_delta=2)],
    6: [Modify(Grind, max_count_delta=1), Modify(Ingredients, max_count_delta=1)],
    7: [Modify(Grind, max_count_delta=1), Modify(Ingredients, max_count_delta=1)],
    8: [Modify(Fuse, max_count_delta=1)],
    10: [Modify(Overload, max_count_delta=2)],
    11: [Modify(Overcharge, max_count_delta=2)],
    12: [Modify(Harmonia, max_count_delta=1)],
    13: [Modify(Crystallize, max_count_delta=1)],
    14: [Modify(Reversal, max_count_delta=1)],
    15: [Modify(Conflux, max_count_delta=2)]
}

POOL_ALCHEMY_UPGRADE_STEPS = {
    3: [Modify(Grind, level_delta=+1)],
    4: [Modify(Ingredients, level_delta=+1)],
    5: [Modify(Grind, level_delta=+1)],
    6: [Modify(Ingredients, level_delta=+1)],
    7: [Modify(Grind, level_delta=+1), Modify(Enchant, level_delta=+1)],
    8: [Modify(Ingredients, level_delta=+1)],
    9: [Modify(Grind, level_delta=+1), Modify(Enchant, level_delta=+1)],
    10: [Modify(Grind, level_delta=+1), Modify(Ingredients, level_delta=+1), Modify(Fuse, level_delta=+1)],
    12: [Modify(Grind, level_delta=+1), Modify(Fuse, level_delta=+1)],
    13: [Modify(Ingredients, level_delta=+1)],
    14: [Modify(Enchant, level_delta=+1), Modify(Overload, level_delta=+1)],
    15: [Modify(Grind, level_delta=+1)],
    16: [Modify(Overcharge, level_delta=+1)],
    17: [Modify(Ingredients, level_delta=+1), Modify(Fuse, level_delta=+1)],
    18: [Modify(Reversal, level_delta=+1)],
    19: [Modify(Enchant, level_delta=+1)],
    20: [Modify(Overload, level_delta=+1)]
}

def build_alchemy_pool(level: int, upgraded: bool):
    return build_pool(
        BASE_ALCHEMY_POOL,
        POOL_ALCHEMY_BASE_STEPS,
        POOL_ALCHEMY_UPGRADE_STEPS,
        level,
        upgraded,
    )