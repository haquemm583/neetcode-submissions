class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = {}
        for num in nums:
            try:
                x = seen[num]
                return True
            except KeyError:
                seen[num] = 1
        return False
