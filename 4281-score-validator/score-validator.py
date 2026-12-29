class Solution:
    def scoreValidator(self, events: list[str]) -> list[int]:
        score = wickets = 0
        for event in events:
            if event == "W":
                wickets += 1
                if wickets == 10:
                    break
            elif event in ("WD", "NB"):
                score += 1
            else:
                score += int(event)
        return [score, wickets]
