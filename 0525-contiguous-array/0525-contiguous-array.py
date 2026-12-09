class Solution(object):
    def findMaxLength(self, nums):
        seen = {0:-1}
        total = 0
        maxi = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                total -= 1
            else:
                total += 1
            if total in seen:
                length = i - seen[total]
                maxi = max(maxi, length)
            else:
                seen[total] = i
        return maxi
        
       





        
        