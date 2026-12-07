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


def dynamic_programming(items, capacity):
    n = len(items)
    best = np.zeros(capacity + 1, dtype=np.int64) #starts with row 0
    taken = np.zeros((n, capacity + 1), dtype=bool)

    for i, it in enumerate(items): #iterate trough items
        w, v = it["weight"], it["value"]
        if w > capacity: #above budget
            continue
        take = best[: capacity + 1 - w] + v     # value if item i is taken: best[i-1][c-w] + v
        skip = best[w:]                         # value if item i is skipped: best[i-1][c]
        better = take > skip                    # choose the larger
        taken[i, w:] = better
        best[w:] = np.where(better, take, skip) # (take is a copy, so using old values is safe)

    # the answer is best[capacity]; walk back through the table to find the items
    chosen, c = [], capacity
    for i in range(n - 1, -1, -1):
        if taken[i, c]:
            chosen.append(items[i]["id"])
            c -= items[i]["weight"]
    return sorted(chosen)