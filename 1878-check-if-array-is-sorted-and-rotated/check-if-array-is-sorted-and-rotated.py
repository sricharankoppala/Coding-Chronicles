class Solution:
    def check(self, nums: list[int]) -> bool:
        # Include the wrap from the last element back to the first.
        drops = 0
        for i, value in enumerate(nums):
            if nums[i - 1] > value:
                drops += 1
        return drops <= 1
