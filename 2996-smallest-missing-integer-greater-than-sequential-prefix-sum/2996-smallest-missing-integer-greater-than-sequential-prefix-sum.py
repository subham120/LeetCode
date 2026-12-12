class Solution:
    def missingInteger(self, nums: List[int]) -> int:
        n = len(nums)
        presum = nums[0]
        for i in range(1, n):
            if nums[i] == nums[i - 1] + 1:
                presum += nums[i]
            else:
                break
            
        if presum not in nums:
            return presum
        
        while presum in nums:
            presum += 1
            if presum not in nums:
                return presum