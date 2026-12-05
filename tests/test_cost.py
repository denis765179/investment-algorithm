import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))  # so "src" can be found

from src.cost import total_value, is_feasible

ITEMS = [
    {"id": 0, "weight": 30, "value": 20},
    {"id": 1, "weight": 100, "value": 40},
    {"id": 2, "weight": 75, "value": 30},
    {"id": 3, "weight": 80, "value": 35},
]
CAPACITY = 200


def test_cost():
    assert total_value(ITEMS, [0, 2, 3]) == 85
    assert total_value(ITEMS, []) == 0
    assert is_feasible(ITEMS, CAPACITY, [0, 2, 3])            # cost 185 <= 200
    assert not is_feasible(ITEMS, CAPACITY, [0, 1, 2])        # cost 205 > 200
    assert not is_feasible(ITEMS, CAPACITY, [0, 0])           # same item twice


test_cost()
print("All tests passed")