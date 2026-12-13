class Solution(object):
    def decrypt(self, code, k):
        res = [0]*len(code)
        for i in range(len(code)):
            if k > 0:
                for j in range(1, k+1):
                    res[i] += code[(i+j)%len(code)]
            elif k < 0:
                for j in range(1, abs(k)+1):
                    res[i] += code[(i-j)%len(code)]
        return res
        
        