class Solution:
    def numEnclaves(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        def dfs(i,j):
            if i<0 or j>n-1 or i>m-1 or j<0:
                return
            if grid[i][j]==0 or grid[i][j]=="T":
                return
            grid[i][j]="T"

            dfs(i-1,j)
            dfs(i+1,j)
            dfs(i,j-1)
            dfs(i,j+1)

        for i in range(m):
            for j in range(n):
                if (i == 0 or j == 0 or i == m-1 or j == n-1) and grid[i][j]==1:
                    dfs(i,j)
        count=0
        for i in range(m):
            for j in range(n):
                if grid[i][j]==1:
                    count=count+1

        return count