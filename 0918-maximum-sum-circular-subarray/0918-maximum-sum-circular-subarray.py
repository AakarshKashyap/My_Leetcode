class Solution(object):
    def maxSubarraySumCircular(self, nums):
        total = 0
        curr_max = 0
        curr_min = 0
        max_sum = nums[0]
        min_sum = nums[0]
        for i in nums:
            total += i
            curr_max = max(i, curr_max + i)
            max_sum = max(max_sum, curr_max)
            curr_min  = min(i, curr_min + i)
            min_sum = min(min_sum, curr_min)
        if max_sum < 0:
            return max_sum
        return max(max_sum, total - min_sum)
        


       
        