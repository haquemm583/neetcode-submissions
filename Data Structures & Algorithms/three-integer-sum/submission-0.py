class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        for i, num in enumerate(nums):
            target = 0 - num
            j = i + 1
            k = len(nums) - 1
            while j < k:
                if nums[j] + nums[k] > target:
                    k -=1
                elif nums[j] + nums[k] < target:
                    j += 1
                else:
                    triplet = [nums[i], nums[j], nums[k]]
                    if triplet not in res:
                        res.append(triplet)
                    k -=1
                    j +=1
        return res


        
