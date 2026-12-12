class Solution(object):
    def restoreString(self, s, indices):
        n = len(s)
        res = [""] * n
        for i in range(n):
            index = indices[i]
            res[index] = s[i]
        return "".join(res)



       
        