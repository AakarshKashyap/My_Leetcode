class Solution(object):
    def eventualSafeNodes(self, graph):
        v = len(graph)
        adj = [[] for _ in range(v)]
        outdegree = [0] * v
        for i in range(v):
            outdegree[i] = len(graph[i])
            for n in graph[i]:
                adj[n].append(i)
        queue = []
        res = []
        for node in range(v):
            if outdegree[node] == 0:
                queue.append(node)
        while queue:
            curr = queue.pop(0)
            res.append(curr)
            for n in adj[curr]:
                outdegree[n] -= 1
                if outdegree[n] == 0:
                    queue.append(n)
        res.sort()
        return res


            
        