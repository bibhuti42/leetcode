from typing import List
from collections import defaultdict, deque

class Solution:
    def sortItems(self, n: int, m: int, group: List[int],
                  beforeItems: List[List[int]]) -> List[int]:

        # Step 1: Assign unique groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Step 2: Initialize graphs and indegrees
        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]

        item_indegree = [0] * n
        group_indegree = [0] * m

        # Step 3: Build dependency graphs
        for i in range(n):
            for prev in beforeItems[i]:

                item_graph[prev].append(i)
                item_indegree[i] += 1

                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # Step 4: Topological sorting using Kahn's Algorithm
        def topological_sort(graph, indegree):
            queue = deque(
                i for i in range(len(indegree))
                if indegree[i] == 0
            )

            order = []

            while queue:
                node = queue.popleft()
                order.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            return order if len(order) == len(indegree) else []

        # Step 5: Sort items and groups independently
        item_order = topological_sort(item_graph, item_indegree)
        group_order = topological_sort(group_graph, group_indegree)

        # Cycle detection
        if not item_order or not group_order:
            return []

        # Step 6: Collect sorted items by group
        grouped_items = defaultdict(list)

        for item in item_order:
            grouped_items[group[item]].append(item)

        # Step 7: Construct the final result
        result = []

        for g in group_order:
            result.extend(grouped_items[g])

        return result