class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        complements = {}
        for i, n in enumerate(nums):
            if n not in complements:
                complements[target - n] = i
            else:
                return [complements[n], i]