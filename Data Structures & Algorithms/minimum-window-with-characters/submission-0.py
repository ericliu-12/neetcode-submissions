class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""
        window, count_t = defaultdict(int), Counter(t)
        have, need = 0, len(count_t)
        res, res_len = [-1, -1], float("infinity")
        l = 0

        for r in range(len(s)):
            window[s[r]] += 1

            if s[r] in count_t and window[s[r]] == count_t[s[r]]:
                have += 1

            while have == need:
                if r - l + 1 < res_len:
                    res = [l, r]
                    res_len = r - l + 1
                window[s[l]] -= 1
                if s[l] in count_t and window[s[l]] < count_t[s[l]]:
                    have -= 1
                l += 1

        if res_len == float("infinity"):
            return ""
        else:
            return s[res[0]: res[1] + 1]