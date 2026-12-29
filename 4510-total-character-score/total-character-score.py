class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        d = {}
        ans = 0

        for i in word:
            if i in d:
                d[i] += 1
            else:
                d[i] = 1

        for i in range(len(chars)):
            if chars[i] in d:
                ans += min(d[chars[i]], limits[i])

        return ans