import random
from dataclasses import dataclass, field

@dataclass
class State:
    a: int
    b: int
    deckSize: int
    deck: list[Card]
    current_index = 0
    hooks: List[Callable] = field(default_factory=list)
    finalizers: List[Callable] = field(default_factory=list)
    ferment_bonus = 0
    heat_control_triggers = 0
    totel_heat_control_triggers = 0
    cut_always_max = False
    cut_affects_lowest = False
    midnight_tea_played = False
    heat_up_bonus = 0
    forge_expert_bonus = 0
    multi_forge_bonus = 0
    charge_counters = 0
    artisan_triggers = 0
    forge_expert_retrigger_30 = False
    forge_charge_counter = 0
    total_artisan_triggers = 0
    protective_pick_hammer_played = False
    armored_body_suit_charge = 0
    retrigger_unseen = False
    overcharge_charges = 0
    overcharge_bonus = 0
    harmonia_played = False
    reversal_played = False
    reversal_bonus = 0
    harmonia_first = False
    earth_antidote_multiplier = 1
    counter = 0

    def lowest(self):
        return "a" if self.a <= self.b else "b"

    def highest(self):
        return "a" if self.a > self.b else "b"

    def score(self):
        return self.a * self.b

    def modify(self, attr: str, delta: int):
        current = getattr(self, attr)
        setattr(self, attr, max(1, current + delta))

    def modifyLowest(self, delta: int):
        current = getattr(self, self.lowest())
        setattr(self, self.lowest(), max(1, current + delta))

    def modifyHighest(self, delta: int):
        current = getattr(self, self.highest())
        setattr(self, self.highest(), max(1, current + delta))

    def modifyRandom(self, delta: int, rng: random.Random):
        randomAttribute = "a" if rng.random() > 0.5 else "b"
        current = getattr(self, randomAttribute)
        setattr(self, randomAttribute, max(1, current + delta))

    def modifyBoth(self, delta: int):
        self.modify("a", delta)
        self.modify("b", delta)

    def multiplyRandom(self, multiplier: int, rng: random.Random):
        randomAttribute = "a" if rng.random() > 0.5 else "b"
        current = getattr(self, randomAttribute)
        setattr(self, randomAttribute, max(1, current * multiplier))

    def multiplyLowest(self, multiplier: int):
        current = getattr(self, self.lowest())
        setattr(self, self.lowest(), max(1, current * multiplier))

    def multiplyHighest(self, multiplier: int):
        current = getattr(self, self.highest())
        setattr(self, self.highest(), max(1, current * multiplier))

    def set(self, attr: str, value: int):
        setattr(self, attr, max(1, value))

    def count_streak(self, name, current_index):
        streak = 0

        for i in range(current_index - 1, -1, -1):
            if self.deck[i].name == name:
                streak += 1
            else:
                break
        return streak

