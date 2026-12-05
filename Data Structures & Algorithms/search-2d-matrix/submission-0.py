class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        right = len(matrix) - 1
        row = 0
        while left <= right:
            mid = (left + right) // 2
            if matrix[mid][0] <= target <= matrix[mid][-1]:
                row = mid
                break
            elif matrix[mid][0] > target and matrix[mid][-1] > target:
                right = mid - 1
            elif matrix[mid][0] < target and matrix[mid][-1] < target:
                left = mid + 1
        left = 0
        right = len(matrix[row]) -1 
        while left <= right:
            mid = (left+right) // 2
            if matrix[row][mid] < target:
                left = mid + 1
            elif matrix[row][mid] > target:
                right = mid - 1
            else:
                return True
        return False
            