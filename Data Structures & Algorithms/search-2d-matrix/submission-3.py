class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        
        m, n = len(matrix), len(matrix[0])

        left = 0
        right = m * n - 1

        while left <= right:
            middle = (left + right) // 2

            val = matrix[middle // n][middle % n]

            if val == target:
                return True
            elif val < target:
                left = middle + 1
            else:
                right = middle - 1
        return False
            