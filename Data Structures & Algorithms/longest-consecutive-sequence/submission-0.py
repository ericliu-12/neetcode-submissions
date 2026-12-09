class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        answer = 0
        nums = set(nums)
        
        for num in nums:
            if num - 1 not in nums:
                i = 0
                while num in nums:
                    num += 1
                    i += 1
                answer = max(answer, i)
        return answer