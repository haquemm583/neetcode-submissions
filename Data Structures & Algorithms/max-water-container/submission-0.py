class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left_ptr = 0
        right_ptr = len(heights) - 1

        res = 0

        while(left_ptr < right_ptr):
            width = right_ptr - left_ptr
            height = min(heights[left_ptr], heights[right_ptr])

            area = height * width

            res = max(res, area)

            if heights[left_ptr] < heights[right_ptr]:
                left_ptr += 1
            else:
                right_ptr -= 1
        return res
