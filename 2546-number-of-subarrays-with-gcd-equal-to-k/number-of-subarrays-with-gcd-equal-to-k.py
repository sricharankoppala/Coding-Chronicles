from math import gcd


class Solution:
    def subarrayGCD(self, nums: list[int], k: int) -> int:
        # Group all subarrays ending at the previous index by their GCD.
        endings = {}
        count = 0
        for value in nums:
            current = {value: 1}
            for previous, frequency in endings.items():
                common = gcd(previous, value)
                current[common] = current.get(common, 0) + frequency
            count += current.get(k, 0)
            endings = current
        return count
