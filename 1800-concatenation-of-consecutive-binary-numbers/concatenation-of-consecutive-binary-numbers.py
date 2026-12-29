class Solution:
    def concatenatedBinary(self, n: int) -> int:
        mod = 10**9 + 7
        result = 0
        for value in range(1, n + 1):
            # Make room for exactly the bits of the next number.
            result = ((result << value.bit_length()) + value) % mod
        return result
