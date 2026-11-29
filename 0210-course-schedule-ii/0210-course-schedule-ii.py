class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        n = numCourses
        queue = deque()
        topo=[]
        indegree = [0]*n
        adj = []
        for i in range(numCourses):
            adj.append([])
        for i,j in prerequisites:
            adj[j].append(i)
        print(adj)

        for u,v in prerequisites:
            indegree[u] = indegree[u] + 1

        for i in range(n):
            if indegree[i]==0:
                queue.append(i)
        
        while queue:
            node = queue.popleft()
            topo.append(node)

            for neighbor in adj[node]:
                indegree[neighbor]=indegree[neighbor]-1
                if indegree[neighbor]==0:
                    queue.append(neighbor)
        if len(topo) != n:
            return []
        
        return topo
        
        