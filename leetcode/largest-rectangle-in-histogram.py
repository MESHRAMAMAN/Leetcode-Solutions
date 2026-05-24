class Solution(object):
    def largestRectangleArea(self, heights):
        
        stack = []
        n = len(heights)
        max_area = 0

        for idx in range(n):
            while stack and heights[idx] < heights[stack[-1]]:
                h = heights[stack.pop()]
                l = stack[-1] if stack else -1
                w = idx - l - 1
                max_area = max(max_area, h * w)
            stack.append(idx)

        while stack:
            h = heights[stack.pop()]
            l = stack[-1] if stack else -1
            w = n - 1 - l
            max_area = max(max_area, h * w)
        
        return max_area