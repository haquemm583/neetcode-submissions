class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        output = [1] * n
        
        prev_prod = 1
        for i in range(n):
            output[i] *= prev_prod
            prev_prod *= nums[i]
        
        post_prod = 1
        for i in range(n-1, -1, -1):
            output[i] *= post_prod
            post_prod *= nums[i]
        return output


