import sys, os, random
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(PROJECT_ROOT, "src")
sys.path.insert(0, SRC_DIR)
sys.path.insert(0, PROJECT_ROOT)

from src.cost import total_value, is_feasible
from src.algorithms import brute_force_knapsack, greedy_ratio

# stock-pick-01
ITEMS_1 = [
    {"id": 0, "weight": 30, "value": 20},
    {"id": 1, "weight": 100, "value": 40},
    {"id": 2, "weight": 75, "value": 30},
    {"id": 3, "weight": 80, "value": 35},
]
# stock-pick-02 (greedy trap)
ITEMS_2 = [
    {"id": 0, "weight": 100, "value": 60},
    {"id": 1, "weight": 200, "value": 100},
    {"id": 2, "weight": 300, "value": 120},
]
# stock-pick-03 (item 7 costs more than the whole budget)
ITEMS_3 = [
    {"id": 0, "weight": 120, "value": 150},
    {"id": 1, "weight": 250, "value": 300},
    {"id": 2, "weight": 90, "value": 70},
    {"id": 3, "weight": 400, "value": 520},
    {"id": 4, "weight": 60, "value": 90},
    {"id": 5, "weight": 180, "value": 200},
    {"id": 6, "weight": 310, "value": 350},
    {"id": 7, "weight": 550, "value": 700},
]


def test_brute_force_known_answers():
    assert brute_force_knapsack(ITEMS_1, 200) == ([0, 2, 3], 85)
    assert brute_force_knapsack(ITEMS_2, 500) == ([1, 2], 220)
    assert brute_force_knapsack(ITEMS_3, 500) == ([3, 4], 610)


def test_greedy_known_answers():
    assert greedy_ratio(ITEMS_1, 200) == [0, 2, 3]     # 85, happens to be optimal
    assert greedy_ratio(ITEMS_2, 500) == [0, 1]        # 160, the trap: optimum is 220
    assert greedy_ratio(ITEMS_3, 500) == [3, 4]        # skips item 7 (too expensive)


def test_greedy_loses_to_brute_force_on_the_trap():
    greedy_value = total_value(ITEMS_2, greedy_ratio(ITEMS_2, 500))
    _, brute_value = brute_force_knapsack(ITEMS_2, 500)
    assert greedy_value == 160
    assert brute_value == 220


def test_edge_cases():
    assert brute_force_knapsack(ITEMS_1, 0) == ([], 0)       # no budget
    assert greedy_ratio(ITEMS_1, 0) == []
    assert brute_force_knapsack([], 100) == ([], 0)          # no items
    assert greedy_ratio([], 100) == []
    assert brute_force_knapsack(ITEMS_1, 10) == ([], 0)      # nothing fits
    assert greedy_ratio(ITEMS_1, 10) == []
    assert brute_force_knapsack(ITEMS_1, 1000)[0] == [0, 1, 2, 3]   # everything fits
    assert greedy_ratio(ITEMS_1, 1000) == [0, 1, 2, 3]


def test_results_are_feasible_and_greedy_never_beats_brute_force():
    rng = random.Random(1)
    for _ in range(200):
        n = rng.randint(1, 10)
        items = [{"id": i, "weight": rng.randint(1, 50), "value": rng.randint(1, 100)} for i in range(n)]
        capacity = rng.randint(0, sum(it["weight"] for it in items))

        brute_ids, brute_value = brute_force_knapsack(items, capacity)
        greedy_ids = greedy_ratio(items, capacity)

        assert is_feasible(items, capacity, brute_ids)
        assert is_feasible(items, capacity, greedy_ids)
        assert total_value(items, brute_ids) == brute_value
        assert total_value(items, greedy_ids) <= brute_value


test_brute_force_known_answers()
test_greedy_known_answers()
test_greedy_loses_to_brute_force_on_the_trap()
test_edge_cases()
test_results_are_feasible_and_greedy_never_beats_brute_force()
print("All tests passed")