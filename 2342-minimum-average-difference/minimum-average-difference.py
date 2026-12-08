from typing import List

class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        prefix_sum = 0
        min_diff = float('inf')
        result = 0

        for i in range(n):
            prefix_sum += nums[i]

            left_avg = prefix_sum // (i + 1)

            remaining = n - i - 1

            right_avg = (total_sum - prefix_sum) // remaining if remaining > 0 else 0

            avg_diff = abs(left_avg - right_avg)

            if avg_diff < min_diff:
                min_diff = avg_diff
                result = i

            # Minimum possible difference is zero
            if min_diff == 0:
                break

        return result