from classes import *
from Forging.cards import *
from buildCardPool import *

BASE_FORGING_POOL = {
    Ignite: CardSpec(Ignite, 0, 1),
    Forge: CardSpec(Forge, 0, 1),
    HeatUp: CardSpec(HeatUp, 0, 1),
    ForgeExpert: CardSpec(ForgeExpert, 0, 1),
    Charge: CardSpec(Charge, 0, 1),
    MultiForge: CardSpec(MultiForge, 0, 1),
    ReForge: CardSpec(ReForge, 0, 1),
    Sharpening: CardSpec(Sharpening, 0, 1),
    Pyroburst: CardSpec(Pyroburst, 0, 1),
    Soulbind: CardSpec(Soulbind, 0, 1),
}

POOL_FORGING_BASE_STEPS = {
    1: [Modify(Ignite, max_count_delta=1), Modify(Forge, max_count_delta=3)],
    3: [Modify(HeatUp, max_count_delta=1)],
    4: [Modify(HeatUp, max_count_delta=1), Modify(ForgeExpert, max_count_delta=2)],
    5: [Modify(Charge, max_count_delta=2), Modify(ForgeExpert, max_count_delta=1)],
    6: [Modify(ForgeExpert, max_count_delta=1)],
    8: [Modify(MultiForge, max_count_delta=2)],
    10: [Modify(ReForge, max_count_delta=2)],
    11: [Modify(Sharpening, max_count_delta=1)],
    12: [Modify(Pyroburst, max_count_delta=2)],
    14: [Modify(Soulbind, max_count_delta=2)]
}

POOL_FORGING_UPGRADE_STEPS = {
    2: [Modify(Forge, level_delta=+1)],
    3: [Modify(Forge, level_delta=+1)],
    5: [Modify(Forge, level_delta=+1), Modify(ForgeExpert, level_delta=+1)],
    6: [Modify(HeatUp, level_delta=+1), Modify(ForgeExpert, level_delta=+1)],
    7: [Modify(Charge, level_delta=+1)],
    8: [Modify(ForgeExpert, level_delta=+1)],
    9: [Modify(HeatUp, level_delta=+1), Modify(Charge, level_delta=+1)],
    10: [Modify(Forge, level_delta=+1), Modify(ForgeExpert, level_delta=+1)],
    11: [Modify(Forge, level_delta=+1), Modify(ReForge, level_delta=+1)],
    13: [Modify(HeatUp, level_delta=+1), Modify(Charge, level_delta=+1)],
    14: [Modify(Sharpening, level_delta=+1)],
    15: [Modify(MultiForge, level_delta=+1)],
    16: [Modify(Forge, level_delta=+1), Modify(HeatUp, level_delta=+1)],
    17: [Modify(ReForge, level_delta=+1)],
    18: [Modify(Soulbind, level_delta=+1)],
    19: [Modify(ForgeExpert, level_delta=+1)],
    20: [Modify(Pyroburst, level_delta=+1), Modify(Pyroburst, max_count_delta=+1)]
}

def build_forging_pool(level: int, upgraded: bool):
    return build_pool(
        BASE_FORGING_POOL,
        POOL_FORGING_BASE_STEPS,
        POOL_FORGING_UPGRADE_STEPS,
        level,
        upgraded,
    )