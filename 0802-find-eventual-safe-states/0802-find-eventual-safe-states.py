class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        n=len(graph)
        reverse = [[] for i in range(n)]
        queue=deque()
        outdegree=[0]*n
        topo=[]

        for i in range(n):
            for neighbor in graph[i]:
                reverse[neighbor].append(i)
        print(graph)

        for i in range(n):
            outdegree[i] = len(graph[i])
        print(outdegree)

        for i in range(n):
            if outdegree[i]==0:
                queue.append(i)

        while queue:
            node=queue.popleft()
            topo.append(node)

            for neighbor in reverse[node]:
                outdegree[neighbor]-=1
                if outdegree[neighbor]==0:
                    queue.append(neighbor)
        
        return sorted(topo)


        

