class Solution(object):
    def pivotIndex(self, nums):
        total = sum(nums)
        s = 0
        for i in range(len(nums)):
            right = total-s-nums[i]
            if right == s:
                return i
            else:
                s += nums[i]
        return -1
        