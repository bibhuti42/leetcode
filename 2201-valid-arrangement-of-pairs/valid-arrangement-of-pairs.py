from typing import List
from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        graph = defaultdict(list)
        degree = defaultdict(int)

        # Step 1: Build graph and calculate degree differences
        for start, end in pairs:
            graph[start].append(end)
            degree[start] += 1
            degree[end] -= 1

        # Step 2: Find the starting node
        start_node = pairs[0][0]

        for node in degree:
            if degree[node] == 1:
                start_node = node
                break

        # Step 3: Hierholzer's Algorithm
        stack = [start_node]
        path = []

        while stack:
            node = stack[-1]

            if graph[node]:
                stack.append(graph[node].pop())
            else:
                path.append(stack.pop())

        # Step 4: Reverse the Eulerian path
        path.reverse()

        # Step 5: Convert nodes back into pairs
        return [[path[i], path[i + 1]]
                for i in range(len(path) - 1)]