class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxvol = 0

        i = 0
        j = len(heights) - 1

        while i < j:
            vol = (j - i) * min(heights[i], heights[j])
            maxvol = max(maxvol, vol)

            if heights[i] < heights[j]:
                i += 1
            elif heights[j] < heights[i]:
                j -= 1
            else:
                j -=1
                i +=1
        return maxvol
            
        