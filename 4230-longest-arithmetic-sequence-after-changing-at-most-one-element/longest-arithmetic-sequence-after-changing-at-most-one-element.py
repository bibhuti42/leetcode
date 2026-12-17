from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        if n <= 2:
            return n

        left = [1] * n
        right = [1] * n

        left[1] = 2
        right[n - 2] = 2

        # Longest arithmetic subarray ending at index i
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        # Longest arithmetic subarray starting at index i
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        # Maximum length without replacement
        ans = max(left)

        for i in range(n):

            # Replace current element to extend the left subarray
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            # Replace current element to extend the right subarray
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)

            # Replace current element to connect both subarrays
            if 0 < i < n - 1:

                diff = nums[i + 1] - nums[i - 1]

                # Replacement must be an integer
                if diff % 2 != 0:
                    continue

                d = diff // 2

                l = 1
                r = 1

                # Check common difference on the left
                if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                    l = left[i - 1]

                # Check common difference on the right
                if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                    r = right[i + 1]

                ans = max(ans, l + 1 + r)

        return ans