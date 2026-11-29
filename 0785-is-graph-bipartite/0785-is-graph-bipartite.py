class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:
        n = len(graph)
        visited = [False]*n
        color = [-1]*n

        def dfs(node,current_color):
            visited[node]=True
            color[node] = current_color

            change = 1-current_color

            for neighbor in graph[node]:
                if not visited[neighbor]:
                    if dfs(neighbor,change) == False:
                        return False
                else:
                    if color[neighbor]==color[node]:
                        return False
                                        
        for i in range(n):
            if not visited[i]:
                if dfs(i,0)==False:
                    return False

        return True

                