from state import *
from classes import Card
from math import floor, inf

def resolveArtisanCard(self, state, bonus, rng, extra_triggers = 0, charge_override_count = 0):
    if state.protective_pick_hammer_played:
        if (1 if state.heat_up_bonus > 0 else 0) + (1 if state.charge_counters > 0 else 0) + (1 if state.multi_forge_bonus > 0 else 0) > 1:
            extra_triggers += 1
    
    if state.armored_body_suit_charge > 0:
        state.armored_body_suit_charge -= 1
        extra_triggers += 1

    if isFirstOfTypeCheck(self, state):
        extra_triggers += 1

    state.artisan_triggers = 0

    bonus += state.heat_up_bonus

    for i in range(state.multi_forge_bonus + extra_triggers + 1):
        state.artisan_triggers += 1
        if state.charge_counters > 0 or charge_override_count > 0:
            state.charge_counters -= 1
            state.forge_charge_counter -= 1
            state.modifyBoth(bonus + state.forge_expert_bonus)
        else:
            state.modifyRandom(bonus + state.forge_expert_bonus, rng)
        if type(self) is ForgeExpert:
            state.forge_expert_bonus += self.BUFF[self.level]
    state.total_artisan_triggers += state.artisan_triggers
    state.multi_forge_bonus = 0

def isFirstOfTypeCheck(self, state: State):
    return (state.retrigger_unseen and next(
        card for card in state.deck
        if isinstance(card, type(self))
    ) is self) 

class Ignite(Card):
    name = "Ignite"
    def play(self, state: State, rng: random.Random):
        for i in range(1 + (1 if state.armored_body_suit_charge > 0 else 0) + (1 if isFirstOfTypeCheck(self, state) else 0)):
            state.armored_body_suit_charge -= 1
            state.multiplyRandom(2, rng)

class Forge(Card):
    name = "Forge"
    BONUS = {
    1: 1,
    2: 2,
    3: 3,
    4: 5,
    5: 10,
    6: 15,
    7: 20
    }
    def play(self, state: State, rng: random.Random):
        bonus = self.BONUS[self.level]
        resolveArtisanCard(self, state, bonus, rng, charge_override_count = state.forge_charge_counter)
        
class HeatUp(Card):
    name = "HeatUp"
    BONUS = {
    1: 3,
    2: 6,
    3: 10,
    4: 12,
    5: 14
    }
    def play(self, state: State, rng: random.Random):
        for i in range(1 + (1 if state.armored_body_suit_charge > 0 else 0) + (1 if isFirstOfTypeCheck(self, state) else 0)):
            state.armored_body_suit_charge -= 1
            state.heat_up_bonus += self.BONUS[self.level]

class ForgeExpert(Card):
    name = "ForgeExpert"
    BONUS = {
        1: 3,
        2: 4,
        3: 4,
        4: 5,
        5: 5,
        6: 10,
    }
    BUFF = {
        1: 3,
        2: 3,
        3: 4,
        4: 4,
        5: 5,
        6: 5
    }
    def play(self, state: State, rng: random.Random):
        bonus = self.BONUS[self.level]
        if state.forge_expert_retrigger_30 and rng.random() < 0.3:
            resolveArtisanCard(self, state, bonus, rng, extra_triggers = 1)
        else:
            resolveArtisanCard(self, state, bonus, rng)

class Charge(Card):
    name = "Charge"
    BONUS = {
    1: 0,
    2: 0,
    3: 0,
    4: 5
    }
    COUNTER = {
    1: 1,
    2: 3,
    3: inf,
    4: inf
    }
    def play(self, state: State, rng: random.Random):
        bonus = self.BONUS[self.level]
        for i in range(1 + (1 if state.armored_body_suit_charge > 0 else 0) + (1 if isFirstOfTypeCheck(self, state) else 0)):
            state.armored_body_suit_charge -= 1
            state.modifyRandom(bonus, rng)
            state.charge_counters = self.COUNTER[self.level]

class MultiForge(Card):
    name = "MultiForge"
    BONUS = {
    1: 2,
    2: 3
    }
    def play(self, state: State, rng: random.Random):
        for i in range(1 + (1 if state.armored_body_suit_charge > 0 else 0) + (1 if isFirstOfTypeCheck(self, state) else 0)):
            state.armored_body_suit_charge -= 1
            state.multi_forge_bonus += self.BONUS[self.level]

class ReForge(Card):
    name = "ReForge"
    BONUS = {
    1: 3,
    2: 10,
    3: 15
    }
    def play(self, state: State, rng: random.Random):
        def hook(card: Card):
            if isinstance(card, (Forge, ForgeExpert, Pyroburst)):
                for _ in range(state.artisan_triggers):
                    if state.armored_body_suit_charge > 0:
                        state.armored_body_suit_charge -= 1
                        state.modifyBoth(self.BONUS[self.level])
                    state.modifyBoth(self.BONUS[self.level])
        state.hooks.insert(0, hook)

class Sharpening(Card):
    name = "Sharpening"
    BONUS = {
    1: 10,
    2: 12
    }
    def play(self, state: State, rng: random.Random):
        def hook(card: Card):
            multi_trigger = 0
            is_first_of_type = next( x for x in state.deck if isinstance(x, type(card)) ) is card
            if isinstance(card, (Forge, ForgeExpert, Pyroburst, Soulbind)):
                multi_trigger = state.artisan_triggers
            if is_first_of_type:
                for _ in range(multi_trigger):
                    if state.armored_body_suit_charge > 0:
                        state.armored_body_suit_charge -= 1
                        state.modifyRandom(self.BONUS[self.level], rng)
                    state.modifyRandom(self.BONUS[self.level], rng)
        state.hooks.insert(0, hook)

class Pyroburst(Card):
    name = "Pyroburst"
    BONUS = {
    1: 12,
    2: 18
    }
    def play(self, state: State, rng: random.Random):
        bonus = self.BONUS[self.level]
        extra_triggers = 2 if (((1 if state.heat_up_bonus > 0 else 0) + (1 if state.charge_counters > 0 else 0) + (1 if state.multi_forge_bonus > 0 else 0) + (1 if state.armored_body_suit_charge > 0 else 0)) > 1) else 0
        resolveArtisanCard(self, state, bonus, rng, extra_triggers = extra_triggers)

class Soulbind(Card):
    name = "Soulbind"
    BONUS = {
    1: 0,
    2: 5
    }
    def play(self, state: State, rng: random.Random):
        bonus = self.BONUS[self.level] + (state.heat_up_bonus + state.forge_expert_bonus)
        multiforges = [
            card for card in state.deck[:state.current_index]
            if type(card) is MultiForge
        ]

        multi_forge_bonus = sum(
            card.BONUS[card.level]
            for card in multiforges
        )

        if multiforges:
            multi_forge_bonus += multiforges[0].BONUS[multiforges[0].level]

        multi_triggers = multi_forge_bonus + (2 if isFirstOfTypeCheck(self, state) else 0)
        state.artisan_triggers = multi_triggers + 1
        for _ in range(multi_triggers + 1):
            if state.charge_counters > 0:
                state.modifyBoth(bonus)
            else:
                state.modifyRandom(bonus, rng)
