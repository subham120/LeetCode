class Solution:
    def replaceDigits(self, s: str) -> str:
        l = list(s)
        n = len(l)
        for i in range(1, n, 2):
            l[i] = chr(ord(l[i - 1]) + int(l[i]))

        return "".join(l)