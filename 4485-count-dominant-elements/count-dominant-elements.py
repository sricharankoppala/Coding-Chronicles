class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return 1
        count = int(nums[0] >= nums[1]) + int(nums[-1] >= nums[-2])
        for i in range(1, len(nums) - 1):
            if 2 * nums[i] >= nums[i - 1] + nums[i + 1]:
                count += 1
        return count
