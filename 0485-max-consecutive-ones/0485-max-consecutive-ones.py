class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        count = 0
        maxi = 0
        for i in nums:
            if i == 1:
                count += 1
            else:
                count = 0
            maxi = max(maxi, count)
        return maxi
       
        