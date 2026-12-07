import sys, os, random, time

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_ROOT = os.path.join(PROJECT_ROOT, "src")
sys.path.insert(0, SRC_ROOT)
sys.path.insert(0, PROJECT_ROOT)

from src.cost import total_value, is_feasible
from src.algorithms import brute_force_knapsack, greedy_ratio, dynamic_programming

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
SMALL = [("stock-pick-01", ITEMS_1, 200), ("stock-pick-02", ITEMS_2, 500), ("stock-pick-03", ITEMS_3, 500)]


def test_dp_known_answers():
    assert dynamic_programming(ITEMS_1, 200) == [0, 2, 3]
    assert dynamic_programming(ITEMS_2, 500) == [1, 2]
    assert dynamic_programming(ITEMS_3, 500) == [3, 4]


def test_dp_equals_brute_force_on_small_instances():
    for name, items, capacity in SMALL:
        dp_ids = dynamic_programming(items, capacity)
        bf_ids, bf_value = brute_force_knapsack(items, capacity)
        assert is_feasible(items, capacity, dp_ids), name
        assert total_value(items, dp_ids) == bf_value, name
        assert dp_ids == bf_ids, name


def test_dp_beats_greedy_on_the_trap():
    dp_value = total_value(ITEMS_2, dynamic_programming(ITEMS_2, 500))
    greedy_value = total_value(ITEMS_2, greedy_ratio(ITEMS_2, 500))
    assert dp_value == 220
    assert greedy_value == 160
    assert dp_value > greedy_value


def test_dp_edge_cases():
    assert dynamic_programming(ITEMS_1, 0) == []              # no budget
    assert dynamic_programming([], 100) == []                 # no items
    assert dynamic_programming(ITEMS_1, 10) == []             # nothing fits
    assert dynamic_programming(ITEMS_1, 1000) == [0, 1, 2, 3] # everything fits
    assert dynamic_programming(ITEMS_1, 185) == [0, 2, 3]     # exactly at the budget


def test_dp_vs_brute_force_vs_greedy_on_random_small_instances():
    rng = random.Random(1)
    for _ in range(200):
        n = rng.randint(1, 11)
        items = [{"id": i, "weight": rng.randint(1, 50), "value": rng.randint(1, 100)} for i in range(n)]
        capacity = rng.randint(0, sum(it["weight"] for it in items))

        dp_ids = dynamic_programming(items, capacity)
        _, bf_value = brute_force_knapsack(items, capacity)
        greedy_ids = greedy_ratio(items, capacity)

        assert is_feasible(items, capacity, dp_ids)
        assert total_value(items, dp_ids) == bf_value                        # DP is exact
        assert total_value(items, greedy_ids) <= total_value(items, dp_ids)  # greedy never better


def test_dp_vs_greedy_on_a_medium_instance():
    """Too big for brute force (2^200 subsets), so only compare DP with greedy."""
    rng = random.Random(42)
    items = [{"id": i, "weight": rng.randint(50, 1000), "value": rng.randint(10, 500)} for i in range(200)]
    capacity = int(sum(it["weight"] for it in items) * 0.3)

    start = time.time()
    dp_ids = dynamic_programming(items, capacity)
    seconds = time.time() - start
    greedy_ids = greedy_ratio(items, capacity)

    assert is_feasible(items, capacity, dp_ids)
    assert is_feasible(items, capacity, greedy_ids)
    assert total_value(items, dp_ids) >= total_value(items, greedy_ids)
    print(f"medium: DP {total_value(items, dp_ids)} ({seconds:.2f}s) vs greedy {total_value(items, greedy_ids)}")


test_dp_known_answers()
test_dp_equals_brute_force_on_small_instances()
test_dp_beats_greedy_on_the_trap()
test_dp_edge_cases()
test_dp_vs_brute_force_vs_greedy_on_random_small_instances()
test_dp_vs_greedy_on_a_medium_instance()
print("All tests passed")