class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        warmer = []
        for t in temperatures:
            warmer.append(0)
            if not stack or t <= stack[-1]:
                stack.append(t)
            else:
                i = -1
                while stack and t > stack[-1]:
                    stack.pop()
                    while warmer[i - 1] != 0:
                        i -= 1
                    warmer[i - 1] = -i
                    i -= 1
                stack.append(t)
                
        return warmer