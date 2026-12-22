from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)

        # No deletion required
        if len(freq) <= k:
            return 0

        # Sort frequencies in ascending order
        counts = sorted(freq.values())

        # Number of distinct characters to remove
        remove = len(freq) - k

        # Minimum number of deletions
        return sum(counts[:remove])