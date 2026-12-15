from functools import cache

class Solution:
    def rob(self, nums: List[int]) -> int:
        @cache
        def robFrom( i ):

            if i >= len(nums):
                return 0
            
            rob = nums[i] + robFrom(i + 2)
            skip = robFrom(i + 1)

            return max(skip, rob)
        return robFrom(0)