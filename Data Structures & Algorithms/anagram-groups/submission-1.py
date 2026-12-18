class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if not strs:
            return []

        new_strs = ["".join(sorted(s)) for s in strs]
        pairs = [[new_strs[i], strs[i]] for i in range(len(strs))]
        pairs.sort()

        res = []
        group = [pairs[0][1]]
        for i in range(1, len(strs)):
            if pairs[i][0] == pairs[i - 1][0]:
                group.append(pairs[i][1])
            else:
                res.append(group)
                group = [pairs[i][1]]
        
        res.append(group)
        return res

