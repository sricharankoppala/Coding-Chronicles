class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        m = set(nums)

        for i in m:
            a = int(str(i)[::-1])

            if a not in m:
                return i

        return -1
