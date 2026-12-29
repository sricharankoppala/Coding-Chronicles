"""Test the standalone submissions without installing LeetCode or adding imports."""
from functools import lru_cache
from itertools import combinations_with_replacement
from math import gcd, isqrt
from pathlib import Path
import random
import runpy
from statistics import median
import unittest


ROOT = Path(__file__).resolve().parents[1]


@lru_cache(maxsize=None)
def solution(number):
    # Directory prefixes are repository IDs, not always the LeetCode problem ID.
    path, = ROOT.glob(f"{number}-*/*.py")
    return runpy.run_path(str(path))["Solution"]


EXAMPLES = [
    (1, "twoSum", ([3, 3], 6), [0, 1]),
    (4, "findMedianSortedArrays", ([1, 2], [3, 4]), 2.5),
    (50, "myPow", (2.0, -3), 0.125),
    (69, "mySqrt", (8,), 2),
    (154, "findMin", ([2, 2, 2, 0, 1],), 0),
    (372, "superPow", (2, [1, 0]), 1024),
    (682, "calPoints", (["5", "2", "C", "D", "+"],), 30),
    (792, "search", ([-1, 0, 3, 5, 9, 12], 9), 4),
    (907, "minEatingSpeed", ([3, 6, 7, 11], 8), 4),
    (1800, "concatenatedBinary", (12,), 505379714),
    (1878, "check", ([3, 4, 5, 1, 2],), True),
    (1954, "replaceDigits", ("a1c1e1",), "abcdef"),
    (2243, "checkString", ("aabab",), False),
    (2361, "digitSum", ("11111222223", 3), "135"),
    (2546, "subarrayGCD", ([9, 3, 1, 2, 6, 3], 3), 4),
    (2645, "passThePillow", (4, 5), 2),
    (2714, "leftRightDifference", ([10, 4, 8, 3],), [15, 1, 11, 22]),
    (3221, "findPeaks", ([1, 4, 3, 8, 5],), [1, 3]),
    (3533, "finalPositionOfSnake", (3, ["DOWN", "RIGHT", "DOWN"]), 7),
    (3625, "canAliceWin", (19,), False),
    (3723, "sumOfGoodNumbers", ([1, 3, 2, 1, 5, 4], 2), 12),
    (3936, "splitArray", ([2, 3, 4],), 1),
    (4116, "minMoves", ([2, 1, 4],), 5),
    (4212, "toggleLightBulbs", ([4, 1, 4, 5],), [1, 5]),
    (4275, "trafficSignal", (30,), "Orange"),
    (4281, "scoreValidator", (["NB", "WD", "4"] + ["W"] * 10 + ["6"],), [6, 10]),
    (4391, "countSubarrays", ([2, 3, 8, 4], 2, 4), 4),
    (4456, "lastVisitedCell", ([["R", "D"], ["U", "L"]],), [1, 0]),
    (4476, "countConsistent", ([1, 2, 3],), 4),
    (4485, "countDominantElements", ([1, 10, 2],), 1),
    (4487, "findMirrorException", ([19, 18, 18, 18, 91],), 18),
    (4510, "calculateScore", ("aabbc", "abc", [2, 1, 3]), 4),
]


class SolutionTests(unittest.TestCase):
    def test_examples(self):
        for number, method, args, expected in EXAMPLES:
            with self.subTest(folder=number, method=method):
                self.assertEqual(getattr(solution(number)(), method)(*args), expected)

    def test_median_against_merging(self):
        find = solution(4)().findMedianSortedArrays
        arrays = [list(items) for n in range(5)
                  for items in combinations_with_replacement([-3, 0, 2], n)]
        for a in arrays:
            for b in arrays:
                if a or b:
                    self.assertEqual(find(a, b), median(a + b), (a, b))

    def test_rotations_and_duplicates(self):
        minimum = solution(154)().findMin
        check = solution(1878)().check
        for n in range(1, 8):
            for items in combinations_with_replacement([0, 1, 2], n):
                for cut in range(n):
                    rotated = list(items[cut:] + items[:cut])
                    self.assertEqual(minimum(rotated), items[0])
                    self.assertTrue(check(rotated))
        self.assertFalse(check([2, 1, 3, 4]))

    def test_square_root_boundaries(self):
        for x in [0, 1, 2, 15, 16, 17, 2**31 - 1]:
            self.assertEqual(solution(69)().mySqrt(x), isqrt(x))

    def test_repeat_endpoints(self):
        travel = solution(2645)().passThePillow
        for n in range(2, 15):
            pos, step = 1, 1
            for time in range(100):
                self.assertEqual(travel(n, time), pos)
                pos += step
                if pos in (1, n):
                    step *= -1

    def test_running_gcd_against_all_subarrays(self):
        rng = random.Random(2027)
        for _ in range(250):
            nums = [rng.randrange(1, 20) for _ in range(rng.randrange(1, 11))]
            k = rng.randrange(1, 9)
            expected = sum(gcd(*nums[i:j]) == k
                           for i in range(len(nums)) for j in range(i + 1, len(nums) + 1))
            self.assertEqual(solution(2546)().subarrayGCD(nums, k), expected, (nums, k))

    def test_zeroes_and_large_inputs(self):
        self.assertEqual(solution(1)().twoSum(list(range(10000)), 19997), [9998, 9999])
        self.assertEqual(solution(907)().minEatingSpeed([10**9], 1), 10**9)
        self.assertEqual(solution(792)().search([1, 3, 7], 5), -1)
        self.assertEqual(solution(2714)().leftRightDifference([0]), [0])
        self.assertEqual(solution(50)().myPow(2.0, 0), 1)
        self.assertEqual(solution(372)().superPow(3, [1] + [0] * 1999), pow(3, 10**1999, 1337))
        self.assertEqual(solution(1800)().concatenatedBinary(100000), 757631812)


if __name__ == "__main__":
    unittest.main()
