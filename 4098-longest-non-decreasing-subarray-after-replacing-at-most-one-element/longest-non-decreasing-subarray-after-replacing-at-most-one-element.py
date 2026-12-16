from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        if n == 1:
            return 1

        left = [1] * n
        right = [1] * n

        # Longest non-decreasing subarray ending at i
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # Longest non-decreasing subarray starting at i
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # Maximum length without any replacement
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
                if nums[i - 1] <= nums[i + 1]:
                    ans = max(
                        ans,
                        left[i - 1] + 1 + right[i + 1]
                    )

        return ans