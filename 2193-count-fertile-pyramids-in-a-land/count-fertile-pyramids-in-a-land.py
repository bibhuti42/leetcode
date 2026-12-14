from typing import List

class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        count = 0

        # Count normal pyramids (bottom to top)
        dp = [row[:] for row in grid]

        for i in range(m - 2, -1, -1):
            for j in range(1, n - 1):
                if grid[i][j] == 1:
                    dp[i][j] = 1 + min(
                        dp[i + 1][j - 1],
                        dp[i + 1][j],
                        dp[i + 1][j + 1]
                    )

                    count += dp[i][j] - 1

        # Count inverse pyramids (top to bottom)
        dp = [row[:] for row in grid]

        for i in range(1, m):
            for j in range(1, n - 1):
                if grid[i][j] == 1:
                    dp[i][j] = 1 + min(
                        dp[i - 1][j - 1],
                        dp[i - 1][j],
                        dp[i - 1][j + 1]
                    )

                    count += dp[i][j] - 1

        return count