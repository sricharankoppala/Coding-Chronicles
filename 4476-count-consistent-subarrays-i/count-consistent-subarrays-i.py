class Solution:
    def countConsistent(self, nums: list[int]) -> int:
        count = 0
        for start in range(len(nums)):
            bitwise_and = minimum = nums[start]
            for end in range(start, len(nums)):
                bitwise_and &= nums[end]
                minimum = min(minimum, nums[end])
                if bitwise_and == minimum:
                    count += 1
        return count
