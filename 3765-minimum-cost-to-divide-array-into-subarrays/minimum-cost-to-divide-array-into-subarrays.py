from math import inf
from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        prefix_nums = [0] * (n + 1)
        prefix_cost = [0] * (n + 1)
        for i in range(n):
            prefix_nums[i + 1] = prefix_nums[i] + nums[i]
            prefix_cost[i + 1] = prefix_cost[i] + cost[i]

        total_cost = prefix_cost[n]
        dp = [0] + [inf] * n

        for i in range(1, n + 1):
            s_i = prefix_nums[i]
            c_i = prefix_cost[i]
            best = inf
            for j in range(i):
                c_j = prefix_cost[j]
                val = dp[j] + s_i * (c_i - c_j) + k * (total_cost - c_j)
                if val < best:
                    best = val
            dp[i] = best

        return dp[n]