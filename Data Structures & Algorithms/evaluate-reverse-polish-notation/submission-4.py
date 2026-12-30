class Node:
    def __init__(self, val, prev=None, next_=None):
        self.val = val
        self.prev = prev
        self.next_ = next_

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        head = Node(0)
        cur = head
        for t in tokens:
            cur.next_ = Node(t, cur)
            cur = cur.next_
        
        head = head.next_
        ans = int(head.val)
        while head:
            t = head.val
            if t in ['+', '-', '*', '/']:
                right = int(head.prev.val)
                left = int(head.prev.prev.val)

                if t == "+":
                    val = left + right
                elif t == "-":
                    val = left - right
                elif t == "*":
                    val = left * right
                else:
                    val = int(left / right)
                
                ans = val
                head.val = val
                head.prev = head.prev.prev.prev
                head.prev.next_ = head
            head = head.next_
        
        return ans