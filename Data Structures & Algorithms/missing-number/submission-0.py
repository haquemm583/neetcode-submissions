class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        
        seen = {}

        for num in nums:
            seen[num] = True
        
        for i in range(len(nums) + 1):
            if i in seen:
                continue
            else:
                return i
        