"""
Unit 1 - Part 3: a tool that tracks the true runtime of an algorithm.

RuntimeTracker times any function that takes a single array, for a list
of array sizes, and records the results so they can be printed, saved
to CSV, and plotted (see plot_runtime.py).

Why the measurement is done this way:
    * time.perf_counter() is Python's highest-resolution clock, meant for
      timing short pieces of code.
    * Reversing 500 ints takes only microseconds, so one measurement is
      easily disturbed by the operating system doing something else.
      Each size is therefore run many times (`repeats`), and the MEDIAN
      is reported. The median ignores the occasional slow outlier.
    * Every run gets a fresh copy of the same random array. The copy is
      made BEFORE the clock starts, so only the reversal itself is timed.
    * Python's garbage collector is paused during each run (the standard
      timeit module does the same) so it cannot pause our code mid-run.

Run with:  python timer.py
"""

import csv
import gc
import random
import statistics
import time

from reverse import reverse_in_place


class RuntimeTracker:
    """Measures how long a function takes for arrays of different sizes."""

    def __init__(self, func, repeats=1000, seed=42):
        self.func = func          # the algorithm to time, e.g. reverse_in_place
        self.repeats = repeats    # how many times each size is run
        self.seed = seed          # fixed seed so results are reproducible
        self.results = []         # one dict per array size

    def time_once(self, arr):
        """Time a single call of func(arr). Returns seconds."""
        gc_was_on = gc.isenabled()
        gc.disable()                          # no garbage collection mid-run
        try:
            start = time.perf_counter()       # start the clock
            self.func(arr)                    # the work being measured
            end = time.perf_counter()         # stop the clock
        finally:
            if gc_was_on:
                gc.enable()
        return end - start

    def make_array(self, n):
        """A random array of n ints (the same one every time for a given n)."""
        rng = random.Random(self.seed + n)
        return [rng.randint(-1000, 1000) for _ in range(n)]

    @staticmethod
    def summarize(n, times):
        """Turn a list of run times (seconds) into one result row."""
        return {
            "n": n,
            "median_us": statistics.median(times) * 1e6,   # microseconds
            "mean_us": statistics.mean(times) * 1e6,
            "min_us": min(times) * 1e6,
            "max_us": max(times) * 1e6,
            "repeats": len(times),
        }

    def run(self, sizes):
        """Measure every size in `sizes` and return all results.

        The sizes are measured in interleaved ROUNDS: each round times
        every size once, in a shuffled order. If the computer gets busy
        for a moment, that slowdown is spread across all sizes instead of
        landing on whichever size happened to be running, which keeps
        the curve from getting random bumps.
        """
        originals = {n: self.make_array(n) for n in sizes}
        times = {n: [] for n in sizes}
        order = list(sizes)
        shuffler = random.Random(self.seed)

        for _ in range(self.repeats):
            shuffler.shuffle(order)
            for n in order:
                arr = originals[n].copy()     # fresh input, not timed
                times[n].append(self.time_once(arr))

        self.results = [self.summarize(n, times[n]) for n in sizes]
        return self.results

    def print_table(self):
        """Print the results as a readable table."""
        print(f"{'n':>6} {'median (µs)':>12} {'mean (µs)':>10} "
              f"{'min (µs)':>9} {'max (µs)':>9}")
        for r in self.results:
            print(f"{r['n']:>6} {r['median_us']:>12.2f} {r['mean_us']:>10.2f} "
                  f"{r['min_us']:>9.2f} {r['max_us']:>9.2f}")

    def save_csv(self, path):
        """Save the results to a CSV file (used by plot_runtime.py)."""
        with open(path, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(self.results[0].keys()))
            writer.writeheader()
            writer.writerows(self.results)


# The three sizes the assignment asks for. More sizes are timed as well,
# so the plot has enough points to show the shape of the curve.
REQUIRED_SIZES = [500, 1500, 2500]
ALL_SIZES = list(range(500, 5001, 500))   # 500, 1000, 1500, ..., 5000


if __name__ == "__main__":
    tracker = RuntimeTracker(reverse_in_place, repeats=1000)
    tracker.run(ALL_SIZES)
    tracker.print_table()
    tracker.save_csv("runtime.csv")
    print("\nSaved runtime.csv. Next, run: python plot_runtime.py")
