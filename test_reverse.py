"""
Tests for reverse_in_place (Part 1).

Run with:  python -m unittest -v
"""

import unittest

from reverse import reverse_in_place
from timer import RuntimeTracker


class TestReverseInPlace(unittest.TestCase):

    def test_assignment_example(self):
        # The example from the assignment: [1,2,3,4,5] -> [5,4,3,2,1]
        self.assertEqual(reverse_in_place([1, 2, 3, 4, 5]), [5, 4, 3, 2, 1])

    def test_even_length(self):
        self.assertEqual(reverse_in_place([1, 2, 3, 4]), [4, 3, 2, 1])

    def test_empty_and_single(self):
        # Edge cases: nothing to swap
        self.assertEqual(reverse_in_place([]), [])
        self.assertEqual(reverse_in_place([7]), [7])

    def test_duplicates_and_negatives(self):
        self.assertEqual(reverse_in_place([3, -1, 3, 0]), [0, 3, -1, 3])

    def test_is_really_in_place(self):
        # The same list object must be modified; no new list is created.
        data = [10, 20, 30]
        original_id = id(data)
        result = reverse_in_place(data)
        self.assertEqual(data, [30, 20, 10])
        self.assertEqual(id(result), original_id)

    def test_matches_python_builtin(self):
        # Compare against Python's own reversal on a larger array
        data = list(range(1000))
        expected = data[::-1]
        self.assertEqual(reverse_in_place(data), expected)

    def test_reversing_twice_restores_original(self):
        data = [5, 8, 1, 9, 2, 6]
        self.assertEqual(reverse_in_place(reverse_in_place(data[:])), data)


class TestRuntimeTracker(unittest.TestCase):

    def test_records_one_row_per_size(self):
        tracker = RuntimeTracker(reverse_in_place, repeats=5)
        results = tracker.run([10, 20, 30])
        self.assertEqual([r["n"] for r in results], [10, 20, 30])
        for r in results:
            self.assertEqual(r["repeats"], 5)
            self.assertGreater(r["median_us"], 0)
            self.assertLessEqual(r["min_us"], r["median_us"])
            self.assertLessEqual(r["median_us"], r["max_us"])

    def test_every_run_gets_a_fresh_unreversed_copy(self):
        # If the tracker reused one array, every 2nd run would receive
        # already-reversed data. Record what each run actually received.
        received = []

        def spy(arr):
            received.append(list(arr))      # snapshot before changing it
            reverse_in_place(arr)

        tracker = RuntimeTracker(spy, repeats=4)
        tracker.run([20])
        self.assertEqual(len(received), 4)
        expected = tracker.make_array(20)
        for arr in received:
            self.assertEqual(arr, expected)


if __name__ == "__main__":
    unittest.main()
