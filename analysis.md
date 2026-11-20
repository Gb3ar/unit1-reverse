# Part 2: Time and Space Complexity Analysis

Algorithm analyzed: `reverse_in_place(arr)` in [`reverse.py`](reverse.py).
`n` = number of elements in the input array.

```python
def reverse_in_place(arr):
    left = 0                    # line 1
    right = len(arr) - 1        # line 2
    while left < right:         # line 3
        temp = arr[left]        # line 4
        arr[left] = arr[right]  # line 5
        arr[right] = temp       # line 6
        left += 1               # line 7
        right -= 1              # line 8
    return arr                  # line 9
```

---

## 1. Time complexity

### How many times does the loop run?

Each pass swaps one pair of elements: the first with the last, the second
with the second-to-last, and so on. `left` goes up by 1 and `right` goes
down by 1 each pass, so the gap between them shrinks by 2. The loop stops
when they meet (odd n) or cross (even n).

So the loop body runs **⌊n/2⌋** times (n/2 rounded down).
For an odd n, the middle element is already in its correct place and is never touched.

| n | pairs swapped (⌊n/2⌋) |
|---|---|
| 4 | 2 |
| 5 | 2 |
| 500 | 250 |

### Step count per line

| Line | Code | Times executed | Why |
|---|---|---|---|
| 1 | `left = 0` | 1 | runs once |
| 2 | `right = len(arr) - 1` | 1 | runs once |
| 3 | `while left < right:` | ⌊n/2⌋ + 1 | once per pass, plus one final test that is false and ends the loop |
| 4 | `temp = arr[left]` | ⌊n/2⌋ | once per pass |
| 5 | `arr[left] = arr[right]` | ⌊n/2⌋ | once per pass |
| 6 | `arr[right] = temp` | ⌊n/2⌋ | once per pass |
| 7 | `left += 1` | ⌊n/2⌋ | once per pass |
| 8 | `right -= 1` | ⌊n/2⌋ | once per pass |
| 9 | `return arr` | 1 | runs once |

### Total

```
T(n) = 1 + 1 + (⌊n/2⌋ + 1) + 5·⌊n/2⌋ + 1
     = 6·⌊n/2⌋ + 4
```

For the **worst case**, take n even (every element is part of a swapped pair, so ⌊n/2⌋ = n/2):

```
T(n) = 6·(n/2) + 4 = 3n + 4
```

For odd n the count is 3(n − 1) + 4 = 3n + 1, which is slightly smaller.
So for every n:

```
T(n) ≤ 3n + 4    →    T(n) is O(n)   (linear time)
```

**Note on best, average, and worst case:** this algorithm does not depend
on the *values* in the array, only on how many there are. Every array of
size n takes exactly the same number of steps, so the best, average and
worst cases are all equal. That is the best possible for reversal: every
element (except a middle one) must move, so no algorithm can do better than O(n).

### Checking the formula

[`count_steps.py`](count_steps.py) runs the same algorithm with a counter
after every line and compares the count to the formula:

| n | lines counted | 6·⌊n/2⌋ + 4 |
|---|---|---|
| 0 | 4 | 4 |
| 1 | 4 | 4 |
| 4 | 16 | 16 |
| 5 | 16 | 16 |
| 500 | 1,504 | 1,504 |
| 1,500 | 4,504 | 4,504 |
| 2,500 | 7,504 | 7,504 |

The counts match exactly. For n = 500, 1,500 and 2,500, which are the
sizes timed in Part 3, the worst-case formula 3n + 4 gives the same numbers.

---

## 2. Space complexity

As the assignment says, assume each int takes one memory location.

| Component | Memory locations | Depends on n? |
|---|---|---|
| `arr`: the input array | n | yes |
| `left`: index variable | 1 | no |
| `right`: index variable | 1 | no |
| `temp`: holds one value during a swap | 1 | no |

### Total

```
S(n) = n + 3
```

- **Total space:** n + 3, which is **O(n)**. This is just the array itself.
- **Extra (auxiliary) space:** 3 locations, which is **O(1)** (constant).

The same 3 extra variables are used whether the array holds 5 elements or
5 million. No second array is ever created, because the swaps write into the
original array's own memory locations. That is what makes the algorithm
**in place**, and it is why it suits a memory-limited mobile device.

### Comparison: a reversal that is *not* in place

A simple alternative copies the elements into a new array, back to front:

```python
def reverse_copy(arr):
    result = [0] * len(arr)
    for i in range(len(arr)):
        result[len(arr) - 1 - i] = arr[i]
    return result
```

This needs n locations for the input, plus n for `result`, plus 1 for `i`,
so S(n) = 2n + 1, and its extra space is O(n). For an audio file that is
50 MB in memory, it would need another 50 MB. The in-place version needs
just three extra values.

---

## Summary

| | Expression | Big-O |
|---|---|---|
| Time (worst case) | T(n) = 6⌊n/2⌋ + 4 ≤ 3n + 4 | O(n) |
| Space (total) | S(n) = n + 3 | O(n) |
| Space (extra, beyond the input) | 3 | O(1) |
