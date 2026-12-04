from collections import Counter
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        c = Counter(nums)
        l, answer = [], []
        for num, count in c.items():
            l.append([count, num])
        l.sort(reverse=True)
        for i in range(k):
            answer.append(l[i][1])
        return answer

        
        
        