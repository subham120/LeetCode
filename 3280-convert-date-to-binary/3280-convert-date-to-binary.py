class Solution:
    def convertDateToBinary(self, date: str) -> str:
        return f"{int(date[:4]):b}-{int(date[5:7]):b}-{int(date[8:]):b}"