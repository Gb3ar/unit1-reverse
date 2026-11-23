# Unit 1: In-Place Array Reversal

A prototype of the core algorithm for an app that plays audio files
backwards on a mobile device. Memory is limited, so the reversal is
**in place**: it rearranges the array's own memory locations and never
creates a second array.

Language: Python 3.

## The three parts

| Part | What it asks | Where |
|---|---|---|
| 1 | In-place reversal of an int array, commented | [`reverse.py`](reverse.py), tested in [`test_reverse.py`](test_reverse.py) |
| 2 | Worst-case time and space complexity, by counting each line | [`analysis.md`](analysis.md), checked by [`count_steps.py`](count_steps.py) |
| 3 | A tool that measures true runtime, and a plot of runtime vs. n | [`timer.py`](timer.py), [`plot_runtime.py`](plot_runtime.py) → [`runtime.csv`](runtime.csv), [`runtime_plot.png`](runtime_plot.png) |

## Results

**Part 1:** `[1, 2, 3, 4, 5]` → `[5, 4, 3, 2, 1]`. Two pointers start at
the ends of the array and swap their way to the middle.

**Part 2:**

| | Expression | Big-O |
|---|---|---|
| Time (worst case) | T(n) = 6⌊n/2⌋ + 4 ≤ 3n + 4 | O(n) |
| Space (total) | S(n) = n + 3 | O(n) |
| Space (extra) | 3 (`left`, `right`, `temp`) | O(1) |

**Part 3:** median of 1,000 runs per size.

| n | Median runtime |
|---|---|
| 500 | 16.7 µs |
| 1,500 | 54.1 µs |
| 2,500 | 92.1 µs |

![Runtime vs. n](runtime_plot.png)

The points lie on a straight line (R² = 0.9995), which confirms the O(n)
result from Part 2. Each extra 1,000 elements adds about 40 µs. Tripling n
from 500 to 1,500 multiplies the runtime by about 3.2, and making it five
times larger (500 to 2,500) multiplies it by about 5.5. The ratios are a
little above 3 and 5 because very small arrays fit entirely in the CPU's
fastest cache.

*Timings depend on the computer. Yours will differ in size but should
show the same straight-line shape.*

## How to run

You need Python 3.10 or newer.

**Easiest way (Windows):** double-click **`run_all.bat`**. It sets
everything up the first time, runs all three parts, and opens the graph.

**Or by hand, in a terminal:**

1. Create and activate a virtual environment.
   - Windows: `python -m venv .venv` then `.venv\Scripts\activate`
   - Mac/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
2. Install the plotting library: `pip install -r requirements.txt`
3. Run each part:

| Command | What it does |
|---|---|
| `python reverse.py` | Part 1 demo: prints the array before and after |
| `python -m unittest -v` | Runs all tests |
| `python count_steps.py` | Part 2: compares counted steps to T(n) |
| `python timer.py` | Part 3: times n = 500 … 5,000 and writes `runtime.csv` (a few seconds) |
| `python plot_runtime.py` | Part 3: draws `runtime_plot.png` from `runtime.csv` |
