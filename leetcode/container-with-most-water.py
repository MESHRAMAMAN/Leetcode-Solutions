class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        w = 0
        p1 = 0
        p2 = len(height) - 1
        l = len(height) - 1

        while p1 < p2:
            if height[p1] <= height[p2]:
                if height[p1] * l >= w:
                    w = height[p1] * l
                p1 += 1

            else:
                if height[p2] * l >= w:
                    w = height[p2] * l
                p2 -= 1

            l -= 1

        return w