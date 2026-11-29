class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        n = len(grid)
        m = len(grid[0])
        time = 0

        queue = deque()
        

        for i in range(n):
            for j in range(m):
                if grid[i][j]==2:
                    queue.append((i,j,0))

        while queue:
            i,j,time=queue.popleft()
            directions = [(-1,0), (1,0), (0,-1), (0,1)]
            for di,dj in directions:
                ni = i + di 
                nj = j + dj
                if 0 <= ni < n and 0 <= nj < m and grid[ni][nj] == 1:
                    grid[ni][nj]=2
                    queue.append((ni,nj,time+1))
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    return -1

        return time
