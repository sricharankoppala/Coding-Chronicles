class Solution:
    def canAliceWin(self, n: int) -> bool:
        alice_turn = True
        for required in range(10, 0, -1):
            if n < required:
                return not alice_turn
            n -= required
            alice_turn = not alice_turn
        return not alice_turn
