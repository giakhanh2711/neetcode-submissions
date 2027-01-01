class TimeMap:

    def __init__(self):
        self.dict = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.dict[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.dict:
            return ""
        
        lst = self.dict[key]
        l, r = 0, len(lst) - 1
        ans = ""
        while l <= r:
            mid = (l + r) // 2
            if lst[mid][1] == timestamp:
                return lst[mid][0]

            if lst[mid][1] > timestamp:
                r = mid - 1
            else:
                ans = lst[mid][0]
                l = mid + 1
    
        return ans