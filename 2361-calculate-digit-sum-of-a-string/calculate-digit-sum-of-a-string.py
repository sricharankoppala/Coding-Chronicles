class Solution:
    def digitSum(self, s: str, k: int) -> str:
        while len(s) > k:
            parts = []
            for i in range(0, len(s), k):
                group = s[i : i + k]
                parts.append(str(sum(int(digit) for digit in group)))
            s = "".join(parts)
        return s
