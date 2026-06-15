from state import *
from classes import Recipe
import Cooking.recipees as cooking_recipes
import Forging.recipees as forging_recipes
import Alchemy.recipees as alchemy_recipes
from Cooking.cards import Banquet
from wishPointRewards import *

def evaluate_strategies(
    card_pool: dict[type[Card], CardSpec],
    a0,
    b0,
    runs,
    thresholds,
    min_success=0.9,
    max_deck_size: Optional[int] = None,
    recipe = None
):
    results: list[dict[str, int]] = []
    strategies: list[dict[type[Card], int]] = list(enumerate_strategies(card_pool, max_deck_size=max_deck_size))
    total_number_of_strategies = len(strategies)

    count = 0
    sorted_thresholds = sorted(thresholds)
    for strategy in strategies:
        stats = evaluate_strategy(strategy, card_pool, a0, b0, sorted_thresholds, runs, recipe)

        if count % 300 == 0:
            print("progress is", count, "out of", total_number_of_strategies)

        if all(stats["thresholds"][t] >= min_success for t in thresholds):
            results.append((strategy, stats))
        count += 1
    threshold_keys = sorted(thresholds, reverse=True)

    best_strategy_for_upgrading =sorted(
        results,
        key=lambda x: x[1]["beat_goal_percentage"],
        reverse=True
    )

    best_strategy_for_wishpoints =sorted(
        results,
        key=lambda x: x[1]["wishpoint_average"],
        reverse=True
    )

    best_strategy_for_stars =sorted(
        results,
        key=lambda x: x[1]["mean_stars"],
        reverse=True
    )

    return [best_strategy_for_upgrading, best_strategy_for_wishpoints, best_strategy_for_stars]

def enumerate_strategies(card_pool, max_deck_size):
    card_types = [spec.card_cls for spec in card_pool.values()]
    limits = [spec.max_count for spec in card_pool.values()]

    counts = [0] * len(card_types)

    def search(idx, cards_used):
        remaining_capacity = max_deck_size - cards_used

        if idx == len(card_types) or remaining_capacity == 0:
            if remaining_capacity == 0:
                yield dict(zip(card_types, counts))
            return

        remaining_capacity = max_deck_size - cards_used

        for count in range(min(limits[idx], remaining_capacity) + 1):
            counts[idx] = count
            yield from search(idx + 1, cards_used + count)

        counts[idx] = 0

    yield from search(0, 0)

def evaluate_strategy(
    strategy: dict[type[Card], int],
    pool: dict[type[Card], CardSpec],
    a0: int,
    b0: int,
    thresholds: list[int],
    runs: int = 10000,
    recipe: Recipe = None
):
    deck = build_deck(strategy, pool)
    rng = random.Random(12345)

    scores = []
    beat = {t: 0 for t in thresholds}
    star_total = 0
    wishpoint_total = 0
    beat_goal = 0
    total = 0
    min_score = float("inf")
    max_score = float("-inf")
    totalcounter = 0
    for i in range(runs):
        score, counter = run_simulation(deck, a0, b0, rng, recipe)
        totalcounter += 0
        total += score
        min_score = min(min_score, score)
        max_score = max(max_score, score)

        if i > 100 and max_score < thresholds[1]:
            break
        
        stars_this_run = 0
        for threshold in reversed(thresholds):
            if score >= threshold:
                beat[threshold] += 1
                stars_this_run += 1
        if stars_this_run >= recipe.star_goal:
            beat_goal += 1
        wishpoint_total += WISHPOINTTABLE[recipe.level][stars_this_run]
        star_total += stars_this_run

    completed_runs = i + 1


    return {
        "debug": totalcounter / completed_runs,
        "mean_stars": star_total / completed_runs,
        "wishpoint_average": wishpoint_total / completed_runs,
        "beat_goal_percentage": beat_goal / completed_runs,
        "mean": total / completed_runs,
        "min": min_score,
        "max": max_score,
        "thresholds": {threshold: beat[threshold] / completed_runs for threshold in thresholds},
    }

def build_deck(strategy: dict[type[Card], int], pool) -> list[Card]:
    deck: list[Card] = []
    for card_cls, count in strategy.items():
        spec = pool[card_cls]
        for _ in range(count):
            deck.append(card_cls(level=spec.level))
    return deck

def run_simulation(deck: list[Card], a0: int, b0: int, rng, recipe: Recipe):
    deck = deck[:]
    rng.shuffle(deck)
    state = State(a0, b0, len(deck), deck)
    state.deck.insert(0, recipe.recipe_card_cls(level = 0))
    for idx, card in enumerate(state.deck):
        state.current_index = idx
        hooks_before_play = list(state.hooks)
        if isinstance(card, Banquet) and idx  == 1:
            continue
        card.play(state=state, rng=rng)
        for hook in hooks_before_play:
            hook(state.deck[state.current_index])
    for finalizer in state.finalizers:
        finalizer()
    return state.score(), 0

def resolve(state, i):
    card = state.deck[i]
    if isinstance(card, Banquet) and i > 0:
        return state.deck[i - 1]
    return card


if __name__ == "__main__":
    ALL_RECIPES = [
        value
        for value in vars(cooking_recipes).values()
        if isinstance(value, Recipe)
    ]

    rows = []
    upgraded = [False, True]
    for current_level in range(1, 21):

        print(f"Running level {current_level}")
        for upgrade in upgraded:
            print("upgraded:", upgrade)
            for recipe in reversed(ALL_RECIPES):

                if (recipe.level > current_level) or (recipe.level < current_level -2):
                    continue

                results = evaluate_strategies(
                    card_pool=recipe.pool_builder(
                        level=current_level,
                        upgraded=upgrade
                    ),
                    a0=1,
                    b0=1,
                    runs=10000,
                    thresholds=recipe.thresholds,
                    min_success=0.0,
                    max_deck_size=recipe.deck_size,
                    recipe=recipe
                )

                metric_names = [
                    "upgrade_progression",
                    "wishpoints",
                    "stars"
                ]

                for metric_name, result_list in zip(metric_names, results):

                    strategy, stats = result_list[0]

                    pretty_strategy = { 
                        cls.__name__: count
                        for cls, count in strategy.items()
                        if count > 0
                    }
                    if metric_name == "upgrade_progression" and recipe.star_goal == 0:
                        continue

                    if recipe.star_goal == 0:
                        rows.append({
                            "level": current_level,
                            "upgraded": upgrade,
                            "recipe": recipe.name,
                            "metric": metric_name,
                            "strategy": str(pretty_strategy),
                            "mean_stars": stats["mean_stars"],
                            "mean_wishpoints": stats["wishpoint_average"],
                            "min": stats["min"],
                            "max": stats["max"],
                        })
                    else:
                        rows.append({
                            "level": current_level,
                            "upgraded": upgrade,
                            "recipe": recipe.name,
                            "metric": metric_name,
                            "strategy": str(pretty_strategy),
                            "upgrade_chance": stats["beat_goal_percentage"],
                            "mean_stars": stats["mean_stars"],
                            "mean_wishpoints": stats["wishpoint_average"],
                            "min": stats["min"],
                            "max": stats["max"],
                        })                        

    import pandas as pd

    df = pd.DataFrame(rows)

    df.to_excel(
        "simulation_results_cooking.xlsx",
        index=False
    )

    if False:
        asdfasd


        # 1. Initial values
        a0 = 1
        b0 = 1
        recipe = StormEmblem

        # 2. Simulation parameters
        runs = 10000
        thresholds = recipe.thresholds
        min_success = 0.0
        # 3. Find viable strategies
        results = evaluate_strategies(
            card_pool=recipe.pool_builder(level = 1, upgraded=False),
            a0=a0,
            b0=b0,
            runs=runs,
            thresholds=thresholds,
            min_success=min_success,
            max_deck_size=recipe.deck_size,
            recipe=recipe
        )


        strategy, stats = results[0][0]
        pretty = {
            cls.__name__: count
            for cls, count in strategy.items()
            if count > 0
        }

        print(recipe.name, "Strategy for upgrading", ": ", pretty)
        print("  Get upgrade progression chance:", round(stats["beat_goal_percentage"], 2))
        print("  Mean stars:", round(stats["mean_stars"], 2))
        print("  Mean wishpoints:", round(stats["wishpoint_average"], 2))
        print("  Min / Max:", stats["min"], stats["max"])
        print("  Thresholds:", stats["thresholds"])
        print(" counter:", stats["debug"])
        print()


        strategy, stats = results[1][0]
        pretty = {
            cls.__name__: count
            for cls, count in strategy.items()
            if count > 0
        }
        print(recipe.name, "Strategy for wishpoints", ": ", pretty)
        print("  Get upgrade progression chance:", round(stats["beat_goal_percentage"], 2))
        print("  Mean stars:", round(stats["mean_stars"], 2))
        print("  Mean wishpoints:", round(stats["wishpoint_average"], 2))
        print("  Min / Max:", stats["min"], stats["max"])
        print("  Thresholds:", stats["thresholds"])
        print(" counter:", stats["debug"])
        print()
        
        strategy, stats = results[2][0]
        pretty = {
            cls.__name__: count
            for cls, count in strategy.items()
            if count > 0
        }
        print(recipe.name, "Strategy for stars", ": ", pretty)
        print("  Get upgrade progression chance:", round(stats["beat_goal_percentage"], 2))
        print("  Mean stars:", round(stats["mean_stars"], 2))
        print("  Mean wishpoints:", round(stats["wishpoint_average"], 2))
        print("  Min / Max:", stats["min"], stats["max"])
        print("  Thresholds:", stats["thresholds"])
        print(" counter:", stats["debug"])
        print()




        ## 4. Print results
        #for strategy, stats in results[:10]:
        #    pretty = {
        #        cls.__name__: count
        #        for cls, count in strategy.items()
        #        if count > 0
        #    }
    #
        #    print("Strategy for", recipe.name, ": ", pretty)
        #    print("  Get upgrade progression chance:", round(stats["beat_goal_percentage"], 2))
        #    print("  Mean stars:", round(stats["mean_stars"], 2))
        #    print("  Mean wishpoints:", round(stats["wishpoint_average"], 2))
        #    print("  Mean score:", round(stats["mean"], 2))
        #    print("  Min / Max:", stats["min"], stats["max"])
        #    print("  Thresholds:", stats["thresholds"])
        #    print()