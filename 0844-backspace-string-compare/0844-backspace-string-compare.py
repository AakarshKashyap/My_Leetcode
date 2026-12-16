class Solution(object):
    def backspaceCompare(self, s, t):
        stack = []
        for i in range(len(s)):
            if s[i] == "#":
                if stack:
                    stack.pop()
            else:
                stack.append(s[i])
        s1 = ""
        while stack:
            s1 += stack.pop()
        for i in range(len(t)):
            if t[i] == "#":
                if stack:
                    stack.pop()
            else:

                stack.append(t[i])
        t1 = ""
        while stack:
            t1 += stack.pop()
        return s1 == t1

            
        