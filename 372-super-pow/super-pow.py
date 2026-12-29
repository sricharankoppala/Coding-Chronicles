class Solution:
    def superPow(self, a: int, b: list[int]) -> int:
        mod = 1337
        answer = 1
        for digit in b:
            # Appending digit d to a decimal prefix p gives 10*p + d.
            answer = pow(answer, 10, mod) * pow(a, digit, mod) % mod
        return answer
