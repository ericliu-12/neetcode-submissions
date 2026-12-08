class Solution:

    def encode(self, strs: List[str]) -> str:
        sent = ""

        for s in strs:
            sent += f"{len(s)}#{s}"

        print(sent)
        return sent

    def decode(self, s: str) -> List[str]:
        l = []
        i = 0
        while i < len(s):
            r = i
            while s[r] != "#":
                r += 1
            length = int(s[i:r])
            i = r + 1
            l.append(s[i:i+length])
            i += length
        return l

