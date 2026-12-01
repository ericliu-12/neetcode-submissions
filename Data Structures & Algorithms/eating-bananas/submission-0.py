class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        while l < r:
            k = (l + r) // 2
            x = 0 
            for pile in piles:
                x += (pile + k - 1) // k
            if x <= h:
                r = k
            else:
                l = k + 1
        return l