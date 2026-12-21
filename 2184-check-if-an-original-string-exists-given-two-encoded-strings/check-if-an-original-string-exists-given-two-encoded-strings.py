class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        s1_length = len(s1)
        s2_length = len(s2)
        dp = [[set() for _ in range(s2_length + 1)] for _ in range(s1_length + 1)]
        dp[0][0].add(0)
        for i in range(s1_length + 1):
            for j in range(s2_length + 1):
                for delta in list(dp[i][j]):
                    if delta <= 0:
                        wildcard_value = 0
                        for next_pos in range(i, min(i + 3, s1_length)):
                            if s1[next_pos].isdigit():
                                wildcard_value = wildcard_value * 10 + int(s1[next_pos])
                                dp[next_pos + 1][j].add(delta + wildcard_value)
                            else:
                                break
                    if delta >= 0:
                        wildcard_value = 0
                        for next_pos in range(j, min(j + 3, s2_length)):
                            if s2[next_pos].isdigit():
                                wildcard_value = wildcard_value * 10 + int(s2[next_pos])
                                dp[i][next_pos + 1].add(delta - wildcard_value)
                            else:
                                break
                    if i < s1_length and delta < 0 and not s1[i].isdigit():
                        dp[i + 1][j].add(delta + 1)
                    if j < s2_length and delta > 0 and not s2[j].isdigit():
                        dp[i][j + 1].add(delta - 1)
                    if i < s1_length and j < s2_length and delta == 0 and s1[i] == s2[j]:
                        dp[i + 1][j + 1].add(0)
        return 0 in dp[s1_length][s2_length]