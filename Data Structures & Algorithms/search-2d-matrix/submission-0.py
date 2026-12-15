class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        
        sa = [num for row in matrix for num in row]

        left = 0
        right = len(sa) - 1

        while left <= right:
            middle = (left + right + 1) // 2

            if sa[middle] == target:
                return True
            elif sa[middle] > target:
                right = middle -1
            else:
                left = middle + 1
        return False