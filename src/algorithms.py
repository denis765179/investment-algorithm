import numpy as np
from itertools import combinations
from cost import is_feasible, total_value

def brute_force_knapsack(items, capacity):
    best, best_val = [], 0
    ids = range(len(items))
    for k in range(len(items) + 1):
        for chosen in combinations(ids, k):
            if is_feasible(items, capacity, chosen):
                val = total_value(items, chosen)
                if val > best_val:
                    best, best_val = list(chosen), val
    return best, best_val

def greedy_ratio(items, capacity):
    ordered = sorted(
        items,
        key=lambda it: (-(it["value"] / it["weight"]) if it["weight"] > 0 else float("-inf"), it["id"]),
    )
    chosen, used = [], 0
    for it in ordered:
        if used + it["weight"] <= capacity:
            chosen.append(it["id"])
            used += it["weight"]
    return sorted(chosen)

