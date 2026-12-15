class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        left_products = []
        answers = [0] * len(nums)

        for i, num in enumerate(nums):
            if i == 0:
                left_products.append(1)
            else:
                left_products.append(nums[i-1] * left_products[i-1])
        
        running_right = 1
        for i in range(len(nums) - 1, -1, -1):
            if i != len(nums) - 1:
                running_right *= nums[i + 1]
            answer = running_right * left_products[i]
            answers[i] = answer
        return answers








