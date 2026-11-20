"""
Unit 1 - Part 2 helper: verify the step-count formula T(n) = 6*floor(n/2) + 4.

This is a copy of reverse_in_place with a counter added after every line,
so we can check that the hand-derived formula in analysis.md matches the
number of line executions the computer actually performs.

Run with:  python count_steps.py
"""


def reverse_in_place_counted(arr):
    """Same algorithm as reverse.py, but returns (arr, lines_executed)."""
    steps = 0

    left = 0;                     steps += 1   # line 1
    right = len(arr) - 1;         steps += 1   # line 2

    while True:
        steps += 1                             # line 3: the loop test
        if not (left < right):
            break
        temp = arr[left];         steps += 1   # line 4
        arr[left] = arr[right];   steps += 1   # line 5
        arr[right] = temp;        steps += 1   # line 6
        left += 1;                steps += 1   # line 7
        right -= 1;               steps += 1   # line 8

    steps += 1                                 # line 9: return
    return arr, steps


def formula(n):
    """T(n) derived by hand in analysis.md."""
    return 6 * (n // 2) + 4


if __name__ == "__main__":
    print(f"{'n':>6} {'counted':>9} {'6*floor(n/2)+4':>15}  match")
    for n in [0, 1, 2, 3, 4, 5, 10, 11, 500, 1500, 2500]:
        _, counted = reverse_in_place_counted(list(range(n)))
        print(f"{n:>6} {counted:>9} {formula(n):>15}  {counted == formula(n)}")
