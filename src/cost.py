def _by_id(items):
    return {item["id"]: item for item in items}


def total_value(items, chosen):
    """Total expected profit of the chosen items."""
    by_id = _by_id(items)
    return sum(by_id[i]["value"] for i in chosen)


def total_weight(items, chosen):
    """Total cost of the chosen items."""
    by_id = _by_id(items)
    return sum(by_id[i]["weight"] for i in chosen)


def is_feasible(items, capacity, chosen):
    """True if every id exists, no item is taken twice, and the budget is respected."""
    by_id = _by_id(items)
    if len(set(chosen)) != len(chosen):
        return False
    if any(i not in by_id for i in chosen):
        return False
    return total_weight(items, chosen) <= capacity