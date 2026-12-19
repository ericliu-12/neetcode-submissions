class Solution:
    def maxArea(self, height: list[int]) -> int:
        answer = 0
        l, r = 0, len(height) - 1
        while l < r:
            answer = max(min(height[l], height[r]) * (r - l), answer)
            if height[l] < height[r]:
                l += 1
            else:
                r -= 1
        return answer