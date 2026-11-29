class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        m = len(matrix)
        n = len(matrix[0])
        ans = []

        top = 0
        bottom = m-1 #3
        left = 0 
        right = n-1

        while top <= bottom and left <= right:
            for i in range(left,right+1):
                ans.append(matrix[top][i])
            top = top+1

            for j in range(top,bottom+1):
                ans.append(matrix[j][right])

            right=right-1

            if top <= bottom:
                for k in range(right,left-1,-1):
                    ans.append(matrix[bottom][k])
                bottom=bottom-1
            if left<=right:

                for l in range(bottom,top-1,-1):
                    ans.append(matrix[l][left])

            left=left+1
        
        return ans

