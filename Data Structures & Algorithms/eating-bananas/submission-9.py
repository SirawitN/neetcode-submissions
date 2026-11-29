class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        maxH, minH = max(piles), 1
        if len(piles)==h:
            return maxH

        ans = maxH
        while minH<=maxH:
            candidateH = (maxH + minH) // 2
            sumEatingTime = sum(math.ceil(p/candidateH) for p in piles)

            if sumEatingTime<=h:
                ans = min(ans, candidateH)
                maxH = candidateH-1
            else:
                minH = candidateH+1

        return ans
