class Solution:
    def passThePillow(self, n: int, time: int) -> int:
        trips, offset = divmod(time, n - 1)
        # Each trip between the two ends changes the direction.
        return 1 + offset if trips % 2 == 0 else n - offset
