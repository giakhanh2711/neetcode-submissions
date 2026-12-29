class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        l, r  = 0, m * n - 1
        while l <= r:
            mid = (l + r) // 2
            w, h = mid // n, mid % n
            if matrix[w][h] == target:
                return True
            if matrix[w][h] < target:
                l = mid + 1
            else:
                r = mid - 1
        
        return False