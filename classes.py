from dataclasses import dataclass

@dataclass(frozen=True)
class Modify:
    card_cls: type[Card]
    max_count_delta: int = 0
    level_delta: int = 0

@dataclass(frozen=True)
class CardSpec:
    card_cls: type[Card]
    max_count: int
    level: int

@dataclass(frozen=True)
class Recipe:
    name: str
    level: int
    thresholds: list[int]
    deck_size: int
    recipe_card_cls: type[Card]
    pool_builder: Callable[[int, bool], dict[type[Card], CardSpec]]
    star_goal: int = 0

@dataclass
class Card:
    level: int
    def play(self, state: State, rng: random.Random):
        raise NotImplementedError