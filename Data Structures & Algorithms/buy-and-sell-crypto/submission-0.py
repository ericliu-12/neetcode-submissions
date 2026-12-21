class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        l, r, answer = 0, 1, 0
        
        while r < len(prices):
            answer = max(answer, prices[r] - prices[l])
            if prices[l] > prices[r]:
                l = r
            r += 1
        
        return answer