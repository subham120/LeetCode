class Solution:
    def distinctAverages(self, nums: list[int]) -> int:
        nums.sort()
        n = len(nums)
        u = set()

        for i in range(0, n//2):
            u.add((nums[i] + nums[n - i - 1]) / 2)
            
        return len(u)