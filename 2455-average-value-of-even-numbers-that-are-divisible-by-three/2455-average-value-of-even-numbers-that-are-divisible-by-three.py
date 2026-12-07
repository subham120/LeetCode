class Solution:
    def averageValue(self, nums: list[int]) -> int:
        sum, n = 0, 0
        for num in nums:
            if num % 6 == 0:
                sum += num
                n += 1
        
        return sum // n if n > 0 else 0