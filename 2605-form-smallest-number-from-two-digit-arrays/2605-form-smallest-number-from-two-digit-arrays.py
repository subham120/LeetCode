class Solution:
    def minNumber(self, nums1: list[int], nums2: list[int]) -> int:
        result = list(set(nums1) & set(nums2))
        return min(result) if result else min(int(str(min(nums1)) + str(min(nums2))), int(str(min(nums2)) + str(min(nums1))))