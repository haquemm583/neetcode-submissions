class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        for i, x in enumerate(nums):
            for j, num in enumerate(nums):
                if i != j:
                    if x == num:
                        return True
        return False
    