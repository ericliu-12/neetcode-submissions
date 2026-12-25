class Solution:
    def isValid(self, s: str) -> bool:
        
        # while s:
        #     x = s.replace("()", "").replace("[]", "").replace("{}", "")
        #     if x == s:
        #         return False
        #     s = x
        # return True
        m = {")" : "(", "]" : "[", "}" : "{"}
        stack = []

        for c in s:
            if c not in m:
                stack.append(c)
            else:
                if not stack or m[c] != stack.pop():
                    return False
        if not stack:
            return True
        else:
            return False