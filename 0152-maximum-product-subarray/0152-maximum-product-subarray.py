class Solution(object):
    def maxProduct(self, nums):
        curr_max = nums[0]
        curr_min = nums[0]
        ans = nums[0]
        for i in range(1, len(nums)):
            if nums[i] < 0:
                curr_max, curr_min = curr_min, curr_max
            curr_max = max(curr_max * nums[i], nums[i])
            curr_min = min(curr_min * nums[i], nums[i])
            ans = max(curr_max, ans)
        return ans

        
        
        