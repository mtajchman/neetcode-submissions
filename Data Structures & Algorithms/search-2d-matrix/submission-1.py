class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        #binary search to find the row
        left, right = 0, len(matrix) - 1

        while left <= right: 
            mid = (right + left) // 2
            size = len(matrix[mid])

            if target < matrix[mid][0]: # target smaller
                right = mid - 1
            elif target > matrix[mid][size - 1]: #target bigger
                left = mid + 1
            else: #found the row (binary search again)
                L, R = 0, size - 1
                while L <= R:
                    M = (L+R) // 2

                    if target < matrix[mid][M]:
                        R = M - 1
                    elif target > matrix[mid][M]:
                        L = M + 1
                    else:
                        return True
                return False

        return False
