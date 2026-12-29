class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        ans = ''
        count = 0
        for ch in s:
            if ch == '(':
                count += 1
            if ch == ')':
                count -= 1
            if count == 0:
                continue 
            if count > 1 or ch == ')':
                ans += ch

        return ans