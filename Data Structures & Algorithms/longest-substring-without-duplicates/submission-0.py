class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        answer = 0
        l, r = 0, 0
        chars = set()
        while r < len(s):
            if s[r] not in chars:
                answer = max(answer, r - l + 1)
            else:
                while s[r] in chars:
                    chars.remove(s[l])
                    l += 1
            chars.add(s[r])
            r += 1
        return answer