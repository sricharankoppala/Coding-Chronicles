class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        values = set(nums)
        for number in values:
            if int(str(number)[::-1]) not in values:
                return number
        return -1
