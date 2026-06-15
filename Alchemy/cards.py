from state import *
from classes import Card
from math import floor, inf

def checkOvercharge(state, delta: int):
    spend_charge = delta > 0 and state.overcharge_charges > 0
    if spend_charge:
        state.overcharge_charges -= 1
    return spend_charge

def checkHarmonia(state, delta):
    return delta < 0 and state.harmonia_played and state.harmonia_first

def checkReversal(state, delta):
    return delta < 0 and state.reversal_played

def alchemyModifyStat(state, stat, lowest: bool, delta: int):
    if lowest:
        if checkOvercharge(state, delta):
            new_stat = "a" if stat == "b" else "b"
            state.modify(new_stat, delta * state.overcharge_bonus * state.earth_antidote_multiplier)
        elif checkReversal(state, delta):
            new_stat = "a" if stat == "b" else "b"
            state.modify(new_stat, delta * state.reversal_bonus * state.earth_antidote_multiplier)
        else:
            state.modify(stat, delta)
    else:
        state.modify(stat, delta)

def alchemyModifyLowest(state, delta: int):
    if checkOvercharge(state, delta):
        state.modifyHighest(delta * state.overcharge_bonus * state.earth_antidote_multiplier)
    elif checkReversal(state, delta):
        state.modifyHighest(delta * state.reversal_bonus * state.earth_antidote_multiplier)
    else:
        state.modifyLowest(delta)

def alchemyModifyHighest(state, delta: int):
    state.modifyHighest(delta)


def alchemyModifyRandom(state, delta: int, rng: random.Random):
    if checkOvercharge(state, delta):
        random_attribute = "a" if rng.random() > 0.5 else "b"
        if random_attribute == state.lowest():
            state.modifyHighest(delta * state.overcharge_bonus * state.earth_antidote_multiplier)
        else:
            state.modifyHighest(delta * state.earth_antidote_multiplier)
    elif checkReversal(state, delta):
        random_attribute = "a" if rng.random() > 0.5 else "b"
        if random_attribute == state.lowest():
            state.modifyHighest(delta * state.reversal_bonus * state.earth_antidote_multiplier)
        else:
            state.modifyHighest(delta * state.earth_antidote_multiplier)
    else:
        state.modifyRandom(delta, rng)

def alchemyModifyBoth(state, delta: int):
    if checkOvercharge(state, delta):
        state.modifyHighest(delta * state.overcharge_bonus * state.earth_antidote_multiplier)
        state.modifyHighest(delta * state.earth_antidote_multiplier)
    elif checkHarmonia(state, delta):
        state.modifyHighest(delta * state.earth_antidote_multiplier)
    elif checkReversal(state, delta):
        state.modifyHighest(delta * state.reversal_bonus * state.earth_antidote_multiplier)
    else:
        state.modifyLowest(delta)
        state.modifyHighest(delta * state.earth_antidote_multiplier)

def alchemyMultiplyLowest(state, multiplier: int):
    if checkOvercharge(state, multiplier):
        state.multiplyHighest(multiplier * state.overcharge_bonus * state.earth_antidote_multiplier)
    elif checkReversal(state, multiplier):
        state.multiplyHighest(multiplier * state.reversal_bonus * state.earth_antidote_multiplier)
    else:
        state.multiplyLowest(multiplier)

def alchemyMultiplyHighest(state, multiplier: int):
    state.multiplyHighest(multiplier * state.earth_antidote_multiplier)

def alchemyMultiplyRandom(multiplier: int, rng: random.Random):
    if checkOvercharge(state, multiplier):
        random_attribute = "a" if rng.random() > 0.5 else "b"
        if random_attribute == state.lowest():
            state.multiplyHighest(delta * state.overcharge_bonus * state.earth_antidote_multiplier)
        else:
            state.multiplyHighest(delta * state.earth_antidote_multiplier)
    elif checkReversal(state, multiplier):
        random_attribute = "a" if rng.random() > 0.5 else "b"
        if random_attribute == state.lowest():
            state.multiplyHighest(delta * state.reversal_bonus * state.earth_antidote_multiplier)
        else:
            state.multiplyHighest(delta * state.earth_antidote_multiplier)
    else:
        random_attribute = "a" if rng.random() > 0.5 else "b"
        if random_attribute == state.lowest():
            state.multiplyHighest(delta * state.earth_antidote_multiplier)
        else:
            state.multiplyLowest(delta)

class Grind(Card):
    name = "Grind"
    BONUS = {
    1: 3,
    2: 4,
    3: 6,
    4: 8,
    5: 11,
    6: 15,
    7: 20,
    8: 35
    }
    PENALTY = {
    1: 0,
    2: 0,
    3: -2,
    4: -3,
    5: -4,
    6: -5,
    7: -6,
    8: -7
    }
    def play(self, state: State, rng: random.Random):
        low = state.lowest()
        high = state.highest()
        alchemyModifyStat(state, high, False, self.PENALTY[self.level])
        alchemyModifyStat(state, low, True, self.BONUS[self.level])
        
class Ingredients(Card):
    name = "Ingredients"
    BONUS = {
    1: 4,
    2: 6,
    3: 10,
    4: 15,
    5: 20,
    6: 30,
    7: 50
    }
    PENALTY = {
    1: 0,
    2: 0,
    3: -2,
    4: -3,
    5: -4,
    6: -5,
    7: -7
    }
    def play(self, state: State, rng: random.Random):
        low = state.lowest()
        high = state.highest()
        alchemyModifyStat(state, low, True, self.PENALTY[self.level])
        alchemyModifyStat(state, high, False, self.BONUS[self.level])

class Distill(Card):
    name = "Distill"
    def play(self, state: State, rng: random.Random):
        state.overcharge_charges =- 1
        alchemyMultiplyHighest(state, 2)


class Enchant(Card):
    name = "Enchant"
    BONUS = {
    1: 12,
    2: 20,
    3: 30,
    4: 40,
    5: 60
    }
    PENALTY = {
    1: -1,
    2: -1,
    3: -1,
    4: -2,
    5: -3
    }
    RANDOM_PENALTY = {
    1: True,
    2: False,
    3: False,
    4: False,
    5: False
    }
    def play(self, state: State, rng: random.Random):
        alchemyModifyLowest(state, self.BONUS[self.level])
        def hook(card: Card):
            if self.RANDOM_PENALTY[self.level]:
                alchemyModifyRandom(state, self.PENALTY[self.level], rng)
            else:
                alchemyModifyBoth(state, self.PENALTY[self.level])
        state.hooks.insert(0, hook)
        
        
class Fuse(Card):
    name = "Fuse"
    BONUS = {
    1: 5,
    2: 10,
    3: 20,
    4: 30
    }
    REQUIREMENT = {
    1: 10,
    2: 20,
    3: 50,
    4: 80
    }
    def play(self, state: State, rng: random.Random):
        def finalizer():
            if abs(state.a - state.b) < self.REQUIREMENT[self.level]:
                alchemyModifyBoth(state, self.BONUS[self.level])
                total_points = state.a + state.b
                state.a = total_points / 2.
                state.b = total_points / 2.
            state.finalizers.insert(0, finalizer)

class Overload(Card):
    name = "Overload"
    BONUS = {
    1: 40,
    2: 60,
    3: 100
    }
    PENALTY = {
    1: -3,
    2: -1,
    3: -3
    }
    RANDOM_PENALTY = {
    1: True,
    2: False,
    3: False
    }
    def play(self, state: State, rng: random.Random):
        alchemyModifyHighest(state, self.BONUS[self.level])
        def hook(card: Card):
            if self.RANDOM_PENALTY[self.level]:
                alchemyModifyRandom(state, self.PENALTY[self.level], rng)
            else:
                alchemyModifyBoth(state, self.PENALTY[self.level])
        state.hooks.insert(0, hook)
        
        
class Overcharge(Card):
    name = "Overcharge"
    BONUS = {
    1: 3,
    2: 4
    }
    CHARGES = {
    1: 2,
    2: 3
    }
    def play(self, state: State, rng: random.Random):
        state.overcharge_charges = self.CHARGES[self.level]
        state.overcharge_bonus = self.BONUS[self.level]

class Harmonia(Card):
    name = "Harmonia"
    def play(self, state: State, rng: random.Random):
        if state.reversal_played:
            state.harmonia_first = False
        state.harmonia_played = True

class Crystallize(Card):
    name = "Crystallize"
    def play(self, state: State, rng: random.Random):
        alchemyMultiplyLowest(state, 2)

class Reversal(Card):
    name = "Reversal"
    BONUS = {
    1: -1,
    2: -2
    }
    def play(self, state: State, rng: random.Random):
        if state.harmonia_played:
            state.harmonia_first = True
        state.reversal_played = True
        state.reversal_bonus = self.BONUS[self.level]

class Conflux(Card):
    name = "Conflux"
    def play(self, state: State, rng: random.Random):
        lowest_value = getattr(state, state.lowest())
        alchemyModifyHighest(state, lowest_value / 2.)
