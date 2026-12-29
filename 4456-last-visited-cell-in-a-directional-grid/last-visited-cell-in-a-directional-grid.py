class Solution:
    def lastVisitedCell(self, grid: list[list[str]]) -> list[int]:
        moves = {"L": (0, -1), "R": (0, 1), "U": (-1, 0), "D": (1, 0)}
        rows, columns = len(grid), len(grid[0])
        r, c = 0, 0
        visited = set()
        while True:
            visited.add((r, c))
            dr, dc = moves[grid[r][c]]
            next_r, next_c = r + dr, c + dc
            if not (0 <= next_r < rows and 0 <= next_c < columns):
                return [r, c]
            if (next_r, next_c) in visited:
                return [r, c]
            r, c = next_r, next_c
