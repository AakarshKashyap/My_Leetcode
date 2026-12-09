class Solution(object):
    def minSubArrayLen(self, target, nums):
        left = 0
        right = 0
        s = 0
        min_len = float('inf')
        for right in range(len(nums)):
            s += nums[right]
            while s >= target:
                length = right - left +1
                min_len = min(length, min_len)
                s -= nums[left]
                left += 1
        if min_len == float('inf'):
            return 0
        return min_len
            
        

        
            

       

        