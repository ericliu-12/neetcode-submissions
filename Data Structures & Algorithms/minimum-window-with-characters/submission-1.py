from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l = 0
        count, basis = defaultdict(int), Counter(t)
        length, answer = float('inf'), [0, 0]
        have = 0
        need = len(basis)

        for r in range(len(s)):
            count[s[r]] += 1
            
            if s[r] in basis and count[s[r]] == basis[s[r]]:
                have += 1
            
            while have == need:
                if r - l + 1 < length:
                    length = r - l + 1
                    answer = [l, r]
                count[s[l]] -= 1
                if s[l] in basis and count[s[l]] < basis[s[l]]:
                    have -= 1
                l += 1
        if length == float("inf"):
            return ""
        else:
            return s[answer[0]: answer[1] + 1]
