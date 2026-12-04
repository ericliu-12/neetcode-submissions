class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        # pre, post, answer = [1] * len(nums), [1] * len(nums), [1] * len(nums)

        # for i in range(1, len(nums)):
        #     pre[i] = nums[i-1] * pre[i-1]

        # for i in range(len(nums) - 2, -1, -1):
        #     post[i] = nums[i+1] * post[i+1]

        # for i in range(len(nums)):
        #     answer[i] = pre[i] * post[i]
        
        # return(answer)
        answer = [1] * len(nums)
        prefix, postfix = 1, 1
        for i in range(len(nums)):
            answer[i] = prefix
            prefix *= nums[i]
        for i in range(len(nums) - 1, -1, -1):
            answer[i] *= postfix
            postfix *= nums[i]
        return answer