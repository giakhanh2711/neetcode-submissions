class Solution:
    def isValid(self, s: str) -> bool:
        open_ = "([{"
        close = ")]}"
        paren = {open_[i]:close[i] for i in range(len(open_))}
        stack = []
        for c in s:
            if c in open_:
                stack.append(c)
            elif not stack or paren[stack.pop()] != c:
                return False
        
        return not stack