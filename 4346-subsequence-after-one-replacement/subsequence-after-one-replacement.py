class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        pref = [-1] * n
        suff = [-1] * n

        # Earliest match index in t for each prefix s[0..i]
        j = 0
        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1
            if j < m:
                pref[i] = j
                j += 1

        # Latest match index in t for each suffix s[i..n-1]
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1
            if j >= 0:
                suff[i] = j
                j -= 1

        # Already a subsequence with 0 replacements
        if pref[n - 1] != -1:
            return True

        # Try replacing s[i]
        for i in range(n):
            if i > 0 and pref[i - 1] == -1:
                continue
            if i < n - 1 and suff[i + 1] == -1:
                continue

            left = -1 if i == 0 else pref[i - 1]
            right = m if i == n - 1 else suff[i + 1]
            if left + 1 < right:
                return True

        return False