class Solution:
    def secondHighest(self, s: str) -> int:
        digit = []
        for c in set(s):
            if c.isdigit():
                digit.append(int(c))

        if len(digit) > 0:
            digit.remove(max(digit))

        if len(digit) > 0:
            return max(digit)

        else:
            return -1