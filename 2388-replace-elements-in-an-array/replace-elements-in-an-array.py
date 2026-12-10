from typing import List

class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        index_map = {num: i for i, num in enumerate(nums)}

        for old, new in operations:
            index = index_map.pop(old)
            nums[index] = new
            index_map[new] = index

        return nums