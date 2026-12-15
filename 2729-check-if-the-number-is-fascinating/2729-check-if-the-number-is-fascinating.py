class Solution:
    def isFascinating(self, n: int) -> bool:
        a = str(n) + str(2 * n) + str(3 * n)
        for i in range(1, 10):
            if a.count(str(i)) != 1:
                return False
        
        return True