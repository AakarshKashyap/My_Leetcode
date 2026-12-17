class Solution(object):
    def largestRectangleArea(self, heights):
        stack = []
        max_area = 0
        for i in range(len(heights)+1):
            if i==len(heights):
                curr = 0
            else:
                curr = heights[i]
            while stack and curr < heights[stack[-1]]:
                index = stack.pop()
                height = heights[index]
                if not stack:
                    width = i
                else:
                    width = i-stack[-1]-1
                area = height * width
                max_area = max(area, max_area)
            if i<len(heights):
                stack.append(i)
        return max_area

        