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