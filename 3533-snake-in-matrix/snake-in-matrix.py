class Solution:
    def finalPositionOfSnake(self, n: int, commands: list[str]) -> int:
        change = {"RIGHT": 1, "LEFT": -1, "DOWN": n, "UP": -n}
        return sum(change[command] for command in commands)
