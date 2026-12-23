import heapq
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        # if k == 1:
        #     return nums
        heap = []
        answer = []

        for i, n in enumerate(nums):
            heapq.heappush(heap, (-n, i))
            if len(heap) >= k:
                num, index = heapq.heappop(heap)
                while index < i - k + 1:
                    num, index = heapq.heappop(heap)
                answer.append(-num)
                heapq.heappush(heap, (num, index))
        return answer
