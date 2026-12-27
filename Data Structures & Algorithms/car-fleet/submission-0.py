class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        l = [(p, s) for p, s in zip(position, speed)]
        stack = []
        l.sort(reverse = True)
        
        for p, s in l:
            time = (target - p) / s
            if not stack or time > stack[-1]:
                stack.append(time)
            # print(stack)        
        return len(stack)