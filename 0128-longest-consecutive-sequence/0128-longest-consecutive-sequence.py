class Solution(object):
    def longestConsecutive(self, nums):
        seen = set(nums)
        maxi = 0
        for i in seen:
            if i-1 not in seen:
                curr = i
                length = 1
                while curr + 1 in seen:
                    curr += 1
                    length += 1
                maxi = max(maxi, length)
        return maxi




        