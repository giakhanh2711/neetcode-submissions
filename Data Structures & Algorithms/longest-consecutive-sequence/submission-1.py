class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return len(nums)

        max_len = 0
        nums.sort()
        cur_len = 1
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                continue
            if nums[i] > nums[i - 1] + 1:
                max_len = max(cur_len, max_len)
                cur_len = 0
            
            cur_len += 1
        
        return max(cur_len, max_len)