
class Solution:
  def countPyramids(self, grid: List[List[int]]) -> int:
    m = len(grid)
    n = len(grid[0])
    ans = 0
 
    @cache
    def dp(i: int, j: int, d: int) -> int:
      if grid[i][j] and 0 <= i + d < m and 0 < j < n - 1 and grid[i + d][j]:
        return min(dp(i + d, j - 1, d), dp(i + d, j + 1, d)) + 1
      return grid[i][j]
    
    for i, j in product(range(m), range(n)):
      ans += max(0, dp(i, j, 1) - 1)
      ans += max(0, dp(i, j, -1) - 1)
    
    return ans