class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        r = len(matrix) - 1

        while r > l:
            m = (l + r) //2

            if target < matrix[m][0]:
                r = m-1
            elif target > matrix[m][len(matrix[0])-1]:
                l = m+1
            else:
                r = m
                l = m

        arr = matrix[r]
        l = 0
        r = len(arr) - 1

        while r > l:
            m = (l+r)//2

            if target < arr[m]:
                r = m-1
            elif target > arr[m]:
                l = m+1
            else:
                return True

        if arr[r] == target:
            return True
        return False
        