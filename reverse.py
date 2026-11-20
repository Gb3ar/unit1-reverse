"""
Unit 1 - Part 1: In-place order reversal algorithm.

Prototype for an app that plays an audio file backwards. Because the app
targets mobile devices, the reversal must be "in place": it rearranges the
elements inside the array it is given and never allocates a second array.

Approach (two pointers):
    - `left` starts at the first element, `right` at the last.
    - Swap the two elements, then move both pointers one step toward
      the middle.
    - Stop when the pointers meet or cross. Every element has then been
      moved to its mirrored position.

Example:
    [1, 2, 3, 4, 5]
     L           R    swap 1 and 5 -> [5, 2, 3, 4, 1]
        L     R       swap 2 and 4 -> [5, 4, 3, 2, 1]
           LR         left == right, stop (the middle element stays put)
"""


def reverse_in_place(arr):
    """Reverse the list `arr` in place and return it.

    Only three extra variables are used (left, right, temp), no matter how
    large `arr` is, so the extra memory is constant: O(1).
    The list itself is modified; the return value is the same list object,
    returned only for convenience.
    """
    left = 0                    # index of the first element
    right = len(arr) - 1        # index of the last element

    # Keep swapping until the two pointers meet in the middle.
    # For n elements this loop body runs floor(n / 2) times.
    while left < right:
        temp = arr[left]        # remember the left value
        arr[left] = arr[right]  # copy the right value into the left slot
        arr[right] = temp       # put the remembered value in the right slot
        left += 1               # move left pointer toward the middle
        right -= 1              # move right pointer toward the middle

    return arr


# Run this file directly (python reverse.py) to see a quick demonstration.
if __name__ == "__main__":
    data = [1, 2, 3, 4, 5]
    print("Before:", data)
    reverse_in_place(data)
    print("After: ", data)      # expected: [5, 4, 3, 2, 1]
