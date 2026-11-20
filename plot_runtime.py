"""
Unit 1 - Part 3: plot the measured runtime against the array size n.

Reads runtime.csv (made by timer.py), draws the median runtime for each n
on a Cartesian plane, adds a best-fit straight line, and saves the chart
as runtime_plot.png.

If the algorithm is O(n), as found in Part 2, the points should lie close
to a straight line. The R² value printed on the chart measures how close:
1.0 would be a perfect line.

Run with:  python plot_runtime.py
"""

import csv

import matplotlib.pyplot as plt

from timer import REQUIRED_SIZES

# Colors (chosen to be readable for color-blind viewers and in print)
POINT_COLOR = "#2a78d6"   # blue: measured data
FIT_COLOR = "#52514e"     # gray: reference line
TEXT_COLOR = "#0b0b0b"
GRID_COLOR = "#e4e3df"


def load_results(path="runtime.csv"):
    """Return two lists: array sizes and median runtimes (µs)."""
    sizes, times = [], []
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            sizes.append(int(row["n"]))
            times.append(float(row["median_us"]))
    return sizes, times


def linear_fit(xs, ys):
    """Least-squares line y = slope*x + intercept, plus R²."""
    count = len(xs)
    mean_x = sum(xs) / count
    mean_y = sum(ys) / count
    sxx = sum((x - mean_x) ** 2 for x in xs)
    sxy = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    slope = sxy / sxx
    intercept = mean_y - slope * mean_x
    ss_res = sum((y - (slope * x + intercept)) ** 2 for x, y in zip(xs, ys))
    ss_tot = sum((y - mean_y) ** 2 for y in ys)
    r_squared = 1 - ss_res / ss_tot
    return slope, intercept, r_squared


def plot(sizes, times, out_path="runtime_plot.png"):
    slope, intercept, r2 = linear_fit(sizes, times)

    fig, ax = plt.subplots(figsize=(8, 5), dpi=150)

    # Best-fit line first, so the points sit on top of it
    x_line = [0, max(sizes) * 1.05]
    y_line = [slope * x + intercept for x in x_line]
    ax.plot(x_line, y_line, color=FIT_COLOR, linewidth=1.5, linestyle="--",
            label=f"Linear fit: {slope * 1000:.2f} µs per 1,000 elements "
                  f"(R² = {r2:.4f})")

    # Measured points
    ax.plot(sizes, times, color=POINT_COLOR, linewidth=2, marker="o",
            markersize=7, markeredgecolor="white", markeredgewidth=1.5,
            label="Measured median runtime")

    # Label only the three sizes the assignment asks for
    for n, t in zip(sizes, times):
        if n in REQUIRED_SIZES:
            ax.annotate(f"n = {n:,}\n{t:.1f} µs", (n, t),
                        textcoords="offset points", xytext=(-12, 12),
                        ha="right", fontsize=9, color=TEXT_COLOR)

    ax.set_title("Runtime of in-place array reversal vs. input size",
                 color=TEXT_COLOR, fontsize=13, loc="left", pad=12)
    ax.set_xlabel("Array size, n (number of ints)", color=TEXT_COLOR)
    ax.set_ylabel("Runtime (microseconds, median)", color=TEXT_COLOR)
    ax.set_xlim(0, max(sizes) * 1.05)
    ax.set_ylim(0, max(times) * 1.15)
    ax.xaxis.set_major_formatter(lambda v, _: f"{int(v):,}")

    # Keep the grid and frame light so the data stands out
    ax.grid(True, color=GRID_COLOR, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color("#b5b4ae")
    ax.tick_params(colors="#52514e")
    ax.legend(loc="upper left", frameon=False, fontsize=9)

    fig.tight_layout()
    fig.savefig(out_path)
    print(f"Saved {out_path}")
    print(f"Best fit: runtime ≈ {slope:.5f}·n + {intercept:.2f} µs, "
          f"R² = {r2:.4f}")


if __name__ == "__main__":
    sizes, times = load_results()
    plot(sizes, times)
