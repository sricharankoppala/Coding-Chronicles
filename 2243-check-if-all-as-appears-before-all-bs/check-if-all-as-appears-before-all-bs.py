class Solution:
    def checkString(self, s: str) -> bool:
        # A transition from b to a would break the required order.
        return "ba" not in s
