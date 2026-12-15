class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        res = []
        for i in range(m):
            for j in range(n):
                if land[i][j] and not (i and land[i - 1][j]) and not (j and land[i][j - 1]):
                    r, c = i, j
                    while r + 1 < m and land[r + 1][j]: r += 1
                    while c + 1 < n and land[i][c + 1]: c += 1
                    res.append([i, j, r, c])
        return res