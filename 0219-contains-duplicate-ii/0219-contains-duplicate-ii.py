class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        seen = {}
        for i in range(len(nums)):
            if nums[i] in seen:
                dist = i - seen[nums[i]]
                if dist <= k:
                    return True
            seen[nums[i]] = i
        return False
                    


       
        