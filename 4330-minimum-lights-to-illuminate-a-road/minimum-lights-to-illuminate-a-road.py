from typing import List

class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Step 1: Mark existing bulb coverage
        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                diff[left] += 1
                diff[right + 1] -= 1

        # Step 2: Identify visible positions
        visible = [False] * n
        coverage = 0

        for i in range(n):
            coverage += diff[i]
            visible[i] = coverage > 0

        # Step 3: Install additional bulbs greedily
        count = 0
        i = 0

        while i < n:
            if visible[i]:
                i += 1
            else:
                count += 1
                i += 3

        return count