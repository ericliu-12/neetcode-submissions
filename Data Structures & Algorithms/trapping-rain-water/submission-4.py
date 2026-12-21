class Solution:
    def trap(self, height: list[int]) -> int:
        # prefix_max = [0] * len(height)
        # suffix_max = [0] * len(height)
        # answer = 0
        # for i in range(1, len(height)):
        #     prefix_max[i] = max(prefix_max[i-1], height[i-1])
        # for i in range(len(height) - 2, -1, -1):
        #     suffix_max[i] = max(suffix_max[i+1], height[i+1])
        # for i in range(len(height)):
        #     if prefix_max[i] > height[i] and suffix_max[i] > height[i]:
        #         answer += min(prefix_max[i], suffix_max[i]) - height[i]
        # print(prefix_max)
        # print(suffix_max)
        # return answer
        l, r = 0, len(height) - 1
        left_max, right_max = height[l], height[r]
        answer = 0
        while l < r:
            if height[l] < height[r]:
                l += 1
                left_max = max(left_max, height[l])
                answer += left_max - height[l]
            else:
                r -= 1
                right_max = max(right_max, height[r])
                answer += right_max - height[r]
        return answer

