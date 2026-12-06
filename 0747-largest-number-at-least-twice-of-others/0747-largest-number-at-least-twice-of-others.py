class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        s = sorted(nums)
        if s[-1] >= 2 * s[-2]:
            return nums.index(s[-1])

        return -1