class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #[1,2,3,4,5] ex
        return len(nums) != len(set(nums))