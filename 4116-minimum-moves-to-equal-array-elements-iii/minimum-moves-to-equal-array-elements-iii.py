class Solution:
    def minMoves(self, nums: list[int]) -> int:
        target = max(nums)
        return sum(target - value for value in nums)
