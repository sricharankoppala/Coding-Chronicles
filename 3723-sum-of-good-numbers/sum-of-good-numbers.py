class Solution:
    def sumOfGoodNumbers(self, nums: list[int], k: int) -> int:
        total = 0
        for i, value in enumerate(nums):
            if i >= k and value <= nums[i - k]:
                continue
            if i + k < len(nums) and value <= nums[i + k]:
                continue
            total += value
        return total
