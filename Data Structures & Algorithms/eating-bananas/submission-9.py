class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        min_k = math.ceil(sum(piles) / h)
        t = h // len(piles)
       
        piles.sort(reverse=True)
        res = piles[0]
        max_k = math.ceil(res / t)
        print(min_k, max_k)
        while min_k <= max_k:
            mid = (min_k + max_k) // 2
            t = 0
            for p in piles:
                t += math.ceil(p / mid)
                if t > h:
                    break
            if t <= h:
                max_k = mid - 1
                res = mid
            else:
                min_k = mid + 1
        
        return res