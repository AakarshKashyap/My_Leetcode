class Solution(object):
    def merge(self, intervals):
        n = len(intervals)
        intervals.sort()
        res = [intervals[0]]
        for i in range(1, n):
            start = intervals[i][0]
            end = intervals[i][1]
            if start <= res[-1][1]:
                res[-1][1] = max(res[-1][1], end)
            else:
                res.append(intervals[i])
        return res

       
        