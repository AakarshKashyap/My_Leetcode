class Solution(object):
    def rotateString(self, s, goal):
        if len(goal) != len(s):
            return False
        k = s+s
        if goal in k:
            return True
        return False
        
        