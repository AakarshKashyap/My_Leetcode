class Solution(object):
    def canFinish(self, numCourses, prerequisites):
        count = 0
        adj = [[] for _ in range(numCourses)]
        for u, v in prerequisites:
            adj[u].append(v)
        indegree = [0] * numCourses
        for node in adj:
            for n in node:
                indegree[n] += 1
        queue = []
        res = []
        for node in range(len(indegree)):
            if indegree[node] == 0:
                queue.append(node)
        while queue:
            curr = queue.pop(0)
            res.append(curr)
            count += 1
            for n in adj[curr]:
                indegree[n] -= 1
                if indegree[n] == 0:
                    queue.append(n)
        return count == numCourses

        
        