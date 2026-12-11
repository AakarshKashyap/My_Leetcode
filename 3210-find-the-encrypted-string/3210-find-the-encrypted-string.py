class Solution(object):
    def getEncryptedString(self, s, k):
        res = ""
        for i in range(len(s)):
            index = (i+k) % len(s)
            res += s[index]
        return res
            
        
        