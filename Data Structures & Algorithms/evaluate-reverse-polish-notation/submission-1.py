import operator
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operation = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": operator.truediv,
        }
        ops = operation.keys()
        stack = []
        for t in tokens:
            if t in ops:
                b = int(stack.pop())
                a = int(stack.pop())
                stack.append(operation[t](a, b))
            else:
                stack.append(t)
        
        return int(stack[0])
