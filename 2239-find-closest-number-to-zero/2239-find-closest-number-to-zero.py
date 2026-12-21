class Solution:
    def findClosestNumber(self, nums: list[int]) -> int:
        mini = 100001
        for num in nums:
            if abs(num) < abs(mini):
                mini = num
            elif abs(num) == abs(mini):
                mini = max(num, mini)
        
        return mini