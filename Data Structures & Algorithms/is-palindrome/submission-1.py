class Solution:
    def isPalindrome(self, s: str) -> bool:
        formatted_s = []
        for c in s:
            if c.isalpha() or c.isnumeric():
                formatted_s.append(c.lower())
            
        s = "".join(formatted_s)
        l, r = 0, len(s) - 1
        while l < r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        
        return True