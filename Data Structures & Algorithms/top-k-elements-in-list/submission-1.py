class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cnts = defaultdict(int)
        for n in nums:
            cnts[n] += 1
        
        pq = []
        for u, v in cnts.items():
            heapq.heappush(pq, (v, u))
            if len(pq) > k:
                heapq.heappop(pq)
        
        return [x[1] for x in pq]