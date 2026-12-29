class Solution:
    def calPoints(self, ops: list[str]) -> int:
        scores = []
        for op in ops:
            if op == "+":
                scores.append(scores[-1] + scores[-2])
            elif op == "C":
                scores.pop()
            elif op == "D":
                scores.append(2 * scores[-1])
            else:
                scores.append(int(op))
        return sum(scores)
