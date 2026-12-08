class Solution(object):
    def sortedSquares(self, nums):
        res = []
        for i in range(len(nums)):
            val = nums[i]**2
            res.append(val)
        res.sort()
        return res
      