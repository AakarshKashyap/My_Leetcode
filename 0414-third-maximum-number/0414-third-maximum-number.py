class Solution(object):
    def thirdMax(self, nums):
        nums = set(nums)
        num = []
        for i in nums:
            num.append(i)
        num.sort(reverse = True)
        if len(num) < 3:
            return num[0]
        else:
            return num[2]

       