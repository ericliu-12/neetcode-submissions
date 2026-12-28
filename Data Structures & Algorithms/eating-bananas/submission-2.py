class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        l, r = 1, max(piles)

        while l < r:
            k = (l + r) // 2
            hours = 0
            for pile in piles:
                hours += (pile + k - 1) // k
            if hours > h:
                l = k + 1
            else:
                r = k
        return l