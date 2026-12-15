class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        
        expected_sum = 0
        for i in range(len(nums) + 1):
            expected_sum += i
        
        actual_sum = 0
        for num in nums:
            actual_sum += num

        return expected_sum - actual_sum
        