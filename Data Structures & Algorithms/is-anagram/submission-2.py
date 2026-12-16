class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        d = defaultdict(int)

        for c in s:
            d[c] += 1
        
        for c in t:
            if c not in d:
                return False
            d[c] -= 1
        
        for k in d:
            if d[k] != 0:
                return False
        
        return True