class Solution:

    def encode(self, strs: List[str]) -> str:
        str_s = ""
        cnt_s = " "
        for s in strs:
            cnt_s += str(len(s)) + " "
            str_s += s
        
        return str(len(cnt_s)) + cnt_s + str_s

    def decode(self, s: str) -> List[str]:
        cnt = ""
        i = 0
        while s[i] != " ":
            cnt += s[i]
            i += 1

        cnts = s[i:i + int(cnt)]
        cnts = list(map(int, cnts.split()))
        
        res = []
        j = i + int(cnt)
        for c in cnts:
            res.append(s[j:j+c])
            j = j + c
        
        return res