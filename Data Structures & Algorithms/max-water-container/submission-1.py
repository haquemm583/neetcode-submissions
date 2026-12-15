class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_water = 0

        l = 0
        r = len(heights) - 1

        while l < r:
            height_l = heights[l]
            height_r = heights[r]
            length = r - l
            height = min(height_l, height_r)

            water = length * height

            max_water = max(water, max_water)

            if height_l > height_r:
                r = r - 1
            else:
                l = l + 1
        return max_water
