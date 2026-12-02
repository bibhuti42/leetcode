from collections import defaultdict
from typing import List

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        size = [1] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            root_a = find(a)
            root_b = find(b)

            if root_a == root_b:
                return

            if size[root_a] < size[root_b]:
                root_a, root_b = root_b, root_a

            parent[root_b] = root_a
            size[root_a] += size[root_b]

        # Step 1: Connect all swappable indices
        for a, b in pairs:
            union(a, b)

        # Step 2: Group connected indices
        groups = defaultdict(list)

        for i in range(n):
            groups[find(i)].append(i)

        result = list(s)

        # Step 3: Sort and reassign characters
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)

            for i, char in zip(indices, chars):
                result[i] = char

        return "".join(result)