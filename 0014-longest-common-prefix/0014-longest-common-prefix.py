class Solution(object):
    def longestCommonPrefix(self, strs):
        res = []
        freq = {}
        com = []
        for i in strs:
            for j in range(len(i)+1):
                res.append(i[0:j])
        for i in res:
            freq[i] = freq.get(i,0)+1
            if freq[i] == len(strs):
                com.append(i)
        if len(com) == 0:
            return ""
        return max(com)
        