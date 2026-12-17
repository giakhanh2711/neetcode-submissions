class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        new_nums = list(zip(range(len(nums)), nums))
        new_nums.sort(key = lambda x: x[1])
        l, r = 0, len(nums) - 1
        while l < r:
            if new_nums[l][1] + new_nums[r][1] == target:
                return sorted([new_nums[l][0], new_nums[r][0]])
            if new_nums[l][1] + new_nums[r][1] > target:
                r -= 1
            else:
                l += 1