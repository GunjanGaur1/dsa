class Solution:
    def countComponents(self, n: int, edges: list[list[int]]) -> int:
        count=0
        graph=[]
        visited=[False]*n
        for i in range(n):
            graph.append([])
        print(graph)

        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        print(graph)
        
        def dfs(i):
            visited[i]=True
            for neighbor in graph[i]:
                if not visited[neighbor]:
                    dfs(neighbor)


        for i in range(n):
            if not visited[i]:
                count=count+1
                dfs(i)
        return count