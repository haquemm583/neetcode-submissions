class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        #2 pointer appraoch(add 1 to return indices sinc 1 indexed)

        left = 0
        right = len(numbers) - 1

        while left < right:
            sumslr = numbers[left] + numbers[right]
            if sumslr == target:
                return [left + 1, right + 1]
            elif sumslr < target:
                left += 1
            else:
                right -= 1
        
        

