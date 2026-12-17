import itertools
import random
import unittest

from cropped_sumsets import minimum_tables


def all_parts(xs):
    xs = sorted(set(xs))
    for k in range(len(xs) + 1):
        yield from itertools.combinations(xs, k)


def reference(left, right, wanted, lo, hi):
    answers = [(len(a)+len(b), (a, b))
               for a in all_parts(left) for b in all_parts(right)
               if {x+y for x in a for y in b if lo <= x+y < hi} == set(wanted)]
    return min(answers)[1] if answers else None


class TestCropped(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(minimum_tables([], [], [], 2, 2), ((), ()))

    def test_outside(self):
        with self.assertRaises(ValueError):
            minimum_tables([1], [2], [3], 0, 3)
        with self.assertRaises(ValueError):
            minimum_tables([], [], [], 1, 0)

    def test_tie_orientation(self):
        self.assertEqual(minimum_tables([1, 2, 3], [0, 1], [2], -3, 4), ((1,), (1,)))

    def test_impossible(self):
        self.assertIsNone(minimum_tables([0, 3], [0, 2], [0, 5], 0, 6))

    def test_duplicates(self):
        self.assertEqual(minimum_tables(iter([4, 4]), [7, 7], [11, 11], 9, 18), ((4,), (7,)))

    def test_random_oracle(self):
        rng = random.Random(7)
        for _ in range(450):
            left, right = ([rng.randrange(-7, 9) for _ in range(rng.randrange(7))] for _ in range(2))
            start = rng.randrange(-9, 4)
            stop = start + rng.randrange(10)
            marks = [j for j in range(start, stop) if rng.randrange(3) == 0]
            args = left, right, marks, start, stop
            self.assertEqual(minimum_tables(*args), reference(*args), args)
