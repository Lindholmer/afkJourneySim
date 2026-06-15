from classes import CardSpec, Card

def apply_step(pool: dict[type, CardSpec], step):
    if step.card_cls not in pool:
        raise ValueError(f"Card not in base_pool: {step.card_cls}")

    spec = pool[step.card_cls]

    pool[step.card_cls] = CardSpec(
        spec.card_cls,
        spec.max_count + step.max_count_delta,
        spec.level + step.level_delta
    )

def build_pool(base_pool, pool_base_steps, pool_upgrade_steps, level: int, upgraded: bool):
    pool = dict(base_pool)

    for i in range(level + 1):
        for step in pool_base_steps.get(i, []):
            apply_step(pool, step)

        if upgraded or level > i:
            for step in pool_upgrade_steps.get(i, []):
                apply_step(pool, step)
    return pool