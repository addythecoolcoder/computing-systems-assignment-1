from time import perf_counter
from statistics import median

def sum_of_squares(n):
    total = 0
    for number in range(1, n + 1):
        total += number * number
    return total

sizes = (100_000, 1_000_000, 10_000_000)
timings = {size: [] for size in sizes}

for trial in range(3):
    # Rotate the order so each size runs first once.
    for n in sizes[trial:] + sizes[:trial]:
        start = perf_counter()
        result = sum_of_squares(n)
        elapsed = perf_counter() - start

        # Check the answer outside the timed interval.
        assert result == n * (n + 1) * (2 * n + 1) // 6
        timings[n].append(elapsed)

print("Integers | Trial 1 (s) | Trial 2 (s) | Trial 3 (s) | Median (s)")
for n in sizes:
    values = timings[n]
    print(f"{n:>10,} | " + " | ".join(f"{v:.6f}" for v in [*values, median(values)]))
