from typing import List

class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])
        result = []

        for i in range(m):
            for j in range(n):

                if land[i][j] == 0:
                    continue

                # Skip if the cell above belongs to farmland
                if i > 0 and land[i - 1][j] == 1:
                    continue

                # Skip if the cell to the left belongs to farmland
                if j > 0 and land[i][j - 1] == 1:
                    continue

                # Top-left corner
                r1, c1 = i, j
                r2, c2 = i, j

                # Find the bottom boundary
                while r2 + 1 < m and land[r2 + 1][j] == 1:
                    r2 += 1

                # Find the right boundary
                while c2 + 1 < n and land[i][c2 + 1] == 1:
                    c2 += 1

                result.append([r1, c1, r2, c2])

        return result