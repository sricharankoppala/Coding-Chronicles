from math import isqrt


class Solution:
    def splitArray(self, nums: list[int]) -> int:
        n = len(nums)
        prime = [i >= 2 for i in range(n)]
        for factor in range(2, isqrt(n) + 1):
            if prime[factor]:
                for multiple in range(factor * factor, n, factor):
                    prime[multiple] = False

        difference = 0
        for index, value in enumerate(nums):
            difference += value if prime[index] else -value
        return abs(difference)
