from state import *
from classes import Card
from math import floor

def midnigtTeaBonus(state: State, rng: random.Random):
        return (1 if state.midnight_tea_played and rng.random() < 0.25 else 0)

class HeatControl(Card):
    name = "HeatControl"
    BONUS = {
    1: 3,
    2: 4,
    3: 6,
    4: 8,
    5: 10,
    6: 12,
    7: 15,
    8: 18
    }
    def play(self, state: State, rng: random.Random):
        count = 1
        count += state.ferment_bonus
        count += midnigtTeaBonus(state, rng)
        state.heat_control_triggers = 0
        for _ in range(count):
            state.modifyRandom(self.BONUS[self.level], rng)
            state.heat_control_triggers += 1
        while rng.random() > 0.5:
            state.modifyRandom(self.BONUS[self.level], rng)
            state.heat_control_triggers += 1
        state.totel_heat_control_triggers += state.heat_control_triggers
        
class Cut(Card):
    name = "Cut"
    BONUS = {
        1: (1, 1),
        2: (2, 2),
        3: (3, 3),
        4: (4, 8),
        5: (8, 12),
        6: (10, 15),
        7: (10, 15),
        8: (13, 18),
        9: (13, 18),
    }
    STREAK_BONUS = {
        1: 0,
        2: 0,
        3: 0,
        4: 0,
        5: 0,
        6: 0,
        7: 1,
        8: 1,
        9: 2,
    }
    def play(self, state: State, rng: random.Random):
        low, high = self.BONUS[self.level]
        streak_counter = state.count_streak(self.name, state.current_index)
        cut_always_max_check = state.cut_always_max
        cut_affects_lowest_check = state.cut_affects_lowest
        for _ in range(streak_counter * self.STREAK_BONUS[self.level] + midnigtTeaBonus(state, rng) + 1):
            if cut_always_max_check:
                state.modifyRandom(high, rng)
            elif cut_affects_lowest_check:
                state.modifyLowest(rng.randint(low, high))
            else:
                state.modifyRandom(rng.randint(low, high), rng)

class Season(Card):
    name = "Season"
    def play(self, state: State, rng: random.Random):
        for i in range(1 + midnigtTeaBonus(state, rng)):
            state.multiplyRandom(2, rng)

class SlowCook(Card):
    name = "SlowCook"
    BONUS = {
    1: 4,
    2: 2,
    3: 4,
    4: 5,
    5: 6
    }
    RANDOM_BONUS = {
    1: True,
    2: False,
    3: False,
    4: False,
    5: False
    }
    def play(self, state: State, rng: random.Random):
        def hook(card: Card):
            if isinstance(card, HeatControl):
                for _ in range(state.heat_control_triggers):
                    if self.RANDOM_BONUS[self.level]:
                        state.modifyRandom(self.BONUS[self.level], rng)
                    else:
                        state.modifyBoth(self.BONUS[self.level])
        state.hooks.insert(0, hook)

class Ferment(Card):
    name = "Ferment"
    BONUS = {
    1: 1,
    2: 2,
    3: 3
    }
    def play(self, state: State, rng: random.Random):
        state.ferment_bonus = self.BONUS[self.level]


class Bake(Card):
    name = "Bake"
    BONUS = {
    1: 0,
    2: 10
    }
    def play(self, state: State, rng: random.Random):
        for i in range(1 + midnigtTeaBonus(state, rng)):
            state.modifyRandom(self.BONUS[self.level], rng)
        def finalizer():
            totalBonus: int = getattr(state, "a") + getattr(state, "b")
            state.set("a", floor(totalBonus / 2))
            state.set("b", floor(totalBonus / 2))
        state.finalizers.insert(0, finalizer)

class ExactCook(Card):
    name = "ExactCook"
    REQUIREMENT = {
    1: 3,
    2: 2
    }
    def play(self, state: State, rng: random.Random):
        def finalizer():
            n = self.REQUIREMENT[self.level]
            window = state.deck[-n:]
            if len(set((card.name) for card in window)) == 1:
                for i in range(1 + midnigtTeaBonus(state, rng)):
                    state.multiplyRandom(2, rng)
        state.finalizers.insert(0, finalizer)

class Banquet(Card):
    name = "Banquet"
    def play(self, state: State, rng: random.Random):
        state.deck[state.current_index - 1].play(state, rng)
        state.deck[state.current_index] = state.deck[state.current_index - 1]