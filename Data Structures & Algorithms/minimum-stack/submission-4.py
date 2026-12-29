class MinStack:

    def __init__(self):
        self.stack = []
        self.cur_min = 0

    def push(self, val: int) -> None:
        if not self.stack:
            self.cur_min = val
            self.stack.append(val - self.cur_min)
        else:
            self.stack.append(val - self.cur_min)
            self.cur_min = min(self.cur_min, val)
        
    def pop(self) -> None:
        val = self.stack.pop()
        if val < 0:
            v = self.cur_min - val
            val = self.cur_min
            self.cur_min = v
        else:
            val = val + self.cur_min
        
        return val

    def top(self) -> int:
        val = self.stack[-1]
        if val > 0:
            return val + self.cur_min
        return self.cur_min

    def getMin(self) -> int:
        return self.cur_min
