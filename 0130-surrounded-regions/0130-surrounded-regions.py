class Solution:
    def solve(self, board: list[list[str]]) -> None:
        n = len(board)
        m = len(board[0])

        print(n)
        print(m)

        def dfs(i,j):
            if i<0 or i>n-1 or j<0 or j>m-1:
                return 
            
            if board[i][j]=="X" or board[i][j]=="1":
                return
            
            board[i][j] = "1"
            
            dfs(i-1,j)
            dfs(i,j-1)
            dfs(i+1,j)
            dfs(i,j+1)

        for i in range(n):
            for j in range(m):
                if (i == 0 or j ==0 or i == n-1 or j == m-1) and board[i][j]=="O": 
                    dfs(i,j)
                    
        for i in range(n):
            for j in range(m):
                if board[i][j]=="O":
                    board[i][j]="X"
                if board[i][j]=="1":
                    board[i][j]="O"


        return board
