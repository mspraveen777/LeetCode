class Solution:
    def maxSatisfaction(self, satisfaction: list[int]) -> int:
        tot = 0
        res = 0
        n = len(satisfaction)
        satisfaction.sort()
        for i in range(n-1,-1,-1):
            tot += satisfaction[i]
            if tot < 0:
                break
            res += tot
        return res
        