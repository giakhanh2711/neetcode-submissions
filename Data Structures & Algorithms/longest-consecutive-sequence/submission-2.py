class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return len(nums)

        res = 0
        nums.sort()
        i = 0
        cur_len = 0
        expected_num = nums[0]
        while i < len(nums):
            if nums[i] != expected_num:
                expected_num = nums[i]
                cur_len = 0
            
            while i < len(nums) and nums[i] == expected_num:
                i += 1
            
            cur_len += 1
            expected_num += 1
            res = max(res, cur_len)
        
        return res