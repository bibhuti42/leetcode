from typing import List
from functools import lru_cache

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        prerequisites = [0] * n

        # Store prerequisites of each node as a bitmask
        for u, v in edges:
            prerequisites[v] |= (1 << u)

        full_mask = (1 << n) - 1

        @lru_cache(None)
        def dp(mask):
            if mask == full_mask:
                return 0

            position = mask.bit_count() + 1
            max_profit = 0

            remaining = full_mask ^ mask

            while remaining:
                bit = remaining & -remaining
                remaining ^= bit

                node = bit.bit_length() - 1

                # Check whether all prerequisites are processed
                if (mask & prerequisites[node]) == prerequisites[node]:
                    profit = (
                        score[node] * position
                        + dp(mask | bit)
                    )

                    max_profit = max(max_profit, profit)

            return max_profit

        return dp(0)