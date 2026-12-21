class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        str_s = []
        cnt = []
        for s in strs:
            cnt.append(" " + str(len(s)))
            str_s.append(s)
        
        cnt_s = "".join(cnt)
        return str(len(cnt_s)) + cnt_s + "".join(str_s)

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        i = 0
        while s[i] != " ":
            i += 1
        
        cnts = s[:i + int(s[:i])]
        cnts = list(map(int, cnts.split()))[1:]

        res = []
        j = i + int(s[:i])
        for c in cnts:
            res.append(s[j:j+c])
            j = j + c
        
        return res