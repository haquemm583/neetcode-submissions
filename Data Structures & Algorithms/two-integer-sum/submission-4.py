class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indexes = {}

        for i, num in enumerate(nums):
            indexes[num] = i


        for i, num in enumerate(nums):
            difference = target - num
            if difference in indexes:
                if i != indexes[difference]:
                    return sorted([i, indexes[difference]])
