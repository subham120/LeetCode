class Solution:
    def minimumRightShifts(self, nums: List[int]) -> int:
        s = sorted(nums)
        if nums == s:
            return 0
        else:
            i = nums.index(min(nums))
            nums = nums[i:] + nums[:i]
        if nums == s:
            return len(nums[i:])
        
        return -1