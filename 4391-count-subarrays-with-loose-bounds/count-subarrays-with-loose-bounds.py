class Solution:
    def countSubarrays(self, nums: list[int], minK: int, maxK: int) -> int:
        run = total = 0
        for value in nums:
            run = run + 1 if minK <= value <= maxK else 0
            # Each valid suffix ending here contributes one subarray.
            total += run
        return total
