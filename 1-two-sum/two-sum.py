class Solution:
    def twoSum(self, nums: list[int], t: int) -> list[int]:
        seen = {}
        for i, value in enumerate(nums):
            # Look up the complement first so we never reuse the same index.
            if t - value in seen:
                return [seen[t - value], i]
            seen[value] = i
        return []
