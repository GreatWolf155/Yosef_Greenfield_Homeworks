from strategies import *
from Strategy import ArrayStats
import numpy as np

# create the array
rng = np.random.default_rng(seed=42)
# 2x4 array of random integers from -5 to 5
test_array = rng.integers(low=-5, high=6, size=(2, 4))
print(test_array)

# Work out the expected results before running either strategy.
values = test_array.ravel().tolist()
expected_sorted = np.array(sorted(values)).reshape(test_array.shape)
expected_doubled = expected_sorted * 2
expected_average = sum(values) / len(values)
expected_positive = sum(value > 0 for value in values)
expected_negative = sum(value < 0 for value in values)

stats = ArrayStats(test_array, AscSort())

# Check the original statistics.
assert stats.length == len(values)
assert stats.numpos == expected_positive
assert stats.numneg == expected_negative
assert stats.average == expected_average

# Run the sorting strategy.
stats.apply_strategy()
assert np.array_equal(stats.array, expected_sorted)
assert stats.average == expected_average
print("\nSorted array:")
print(stats.array)

# Switch strategies and double the sorted array.
stats.set_strategy(ElemDbl())
stats.apply_strategy()
assert np.array_equal(stats.array, expected_doubled)
assert stats.length == len(values)
assert stats.numpos == expected_positive
assert stats.numneg == expected_negative
assert stats.average == expected_average * 2
print("\nDoubled array:")
print(stats.array)

print("\nAll checks passed.")
