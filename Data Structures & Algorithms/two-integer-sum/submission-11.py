class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        indxs = {}

        for i, num in enumerate(nums):
            indxs[num]  = i
        
        for j in range(len(nums)):
            difference = target - nums[j]

            if difference in indxs and indxs[difference] != j:
                return [min(indxs[difference], j), max(indxs[difference], j)]

        



