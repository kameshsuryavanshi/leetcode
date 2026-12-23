class Solution:
    def appealSum(self, s: str) -> int:
        ans = t = 0
        pos = [-1] * 26  
        for i, ch in enumerate(s):
            c = ord(ch) - ord('a')
            t += i - pos[c]  
            ans += t
            pos[c] = i
        return ans   