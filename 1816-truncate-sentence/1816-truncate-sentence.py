class Solution(object):
    def truncateSentence(self, s, k):
        res = s.split()
        l = res[:k]
        return " ".join(l)
        