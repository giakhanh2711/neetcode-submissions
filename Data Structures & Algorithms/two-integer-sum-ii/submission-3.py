class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        dict_idx = {}
        for i, n in enumerate(numbers):
            tmp = target - n
            if tmp in dict_idx:
                return [dict_idx[tmp], i + 1]
            dict_idx[n] = i + 1