class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cnts = defaultdict(int)
        for n in nums:
            cnts[n] += 1
        
        sorted_list = [[] for _ in range(len(nums) + 1)]

        for u, v in cnts.items():
            sorted_list[v].append(u)
        
        res = []
        i = len(nums)
        while len(res) < k:
            res.extend(sorted_list[i])
            i -= 1
        
        return res