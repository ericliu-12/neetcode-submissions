class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack = []
        answer = 0

        for i, height in enumerate(heights):
            index = -1
            while stack and stack[-1][1] > height:
                index, top_height = stack.pop()
                area = (i - index) * top_height
                answer = max(answer, area)
            if index != -1:
                stack.append((index, height))
            else:
                stack.append((i, height))
            # print(stack, answer)
        
        while stack:
            index, top_height = stack.pop()
            area = (len(heights) - index) * top_height
            answer = max(answer, area)

        return answer