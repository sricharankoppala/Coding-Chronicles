class Solution:
    def replaceDigits(self, s: str) -> str:
        s = list(s)

        for i in range(len(s)):
            if i % 2 != 0:
                x = int(s[i])
                s[i] = chr(ord(s[i - 1]) + x)

        return "".join(s)