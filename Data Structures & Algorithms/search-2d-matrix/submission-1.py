class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])

        lo = 0
        hi = m * n - 1
        

        while lo <= hi:
            mid = (lo + hi) // 2
            rows_mid = mid // n
            cols_mid = mid % n

            if matrix[rows_mid][cols_mid] == target:
                return True
            
            elif matrix[rows_mid][cols_mid] > target:
                hi = mid - 1

            else:
                lo = mid + 1

        
        return False


