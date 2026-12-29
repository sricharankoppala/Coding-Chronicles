class Solution:
    def leftRightDifference(self, nums: list[int]) -> list[int]:
        left, right = 0, sum(nums)
        differences = []
        for value in nums:
            right -= value
            differences.append(abs(left - right))
            left += value
        return differences
