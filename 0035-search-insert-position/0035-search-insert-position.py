class Solution(object):
    def searchInsert(self, nums, target):
        n = len(nums)
        left = 0
        right = n-1
        res = n
        while left <= right:
            mid = (left+right)//2
            if nums[mid] == target:
                res = mid
                break
            elif nums[mid] < target:
                left = mid+1
            else:
                res = mid
                right = mid-1
        return res


        