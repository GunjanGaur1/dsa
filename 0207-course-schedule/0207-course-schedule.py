class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        adj = [[] for _ in range(numCourses)]

        for course, pre in prerequisites:
            adj[pre].append(course)
        visited = [False]*numCourses
        pathv = [False]*numCourses

        def dfs(node):
            visited[node]=True
            pathv[node]=1

            for neighbor in adj[node]:
                if not visited[neighbor]:
                    if dfs(neighbor):
                        return True
                else:
                    if pathv[neighbor]!=False:
                        return True
            pathv[node]=False
            return False
             
        for i in range(numCourses):
            if not visited[i]:
                if(dfs(i)):
                    return False
        return True
