class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low = 1
        high = max(piles)

        while low < high:
            mid = (low+high)//2
            c = 0

            for i in piles:
                if i%mid == 0:
                    c+=i//mid
                else:
                    c+=(i//mid) + 1

            if c <= h:
                high=mid
            else:
                low=mid+1

        return low