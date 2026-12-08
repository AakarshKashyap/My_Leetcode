class Solution(object):
    def findNumbers(self, nums):
        count = 0
        for i in nums:
            dig = len(str(i))
            if dig % 2 == 0:
                count += 1
        return count


        