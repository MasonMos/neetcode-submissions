class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adjList = { i:[] for i in range(n)}
        for n1, n2 in edges:
            adjList[n1].append(n2)
            adjList[n2].append(n1)

        visited = [False] * n
        components = 0

        def dfs(n):
            for nei in adjList[n]:
                if not visited[nei]:
                    visited[nei] = True
                    dfs(nei)
        
        for node in range(n):
            if not visited[node]:
                visited[node] = True
                dfs(node)
                components += 1
        
        return components