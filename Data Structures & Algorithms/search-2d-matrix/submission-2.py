class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n = len(matrix)
        m = len(matrix[0])
        l, r = 0, n*m - 1
        while r >= l:
            mid = (l+r) // 2
            mid_i, mid_j = mid // m, mid%m
            val = matrix[mid_i][mid_j]
            if val == target:return True
            elif val < target:
                l = mid + 1
            else:
                r = mid - 1
        return False