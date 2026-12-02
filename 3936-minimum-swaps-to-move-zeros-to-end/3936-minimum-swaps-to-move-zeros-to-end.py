class Solution:
    def minimumSwaps(self, nums: list[int]) -> int:
        n = nums.count(0)
        count = 0
        for i in range(n):
            if nums[- 1 - i] != 0:
                count += 1
    
        return count