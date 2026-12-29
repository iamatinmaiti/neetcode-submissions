class Solution:
    def maxArea(self, heights: List[int]) -> int:

        L = area = 0 
        R = len(heights) -1

        while L < R:

            width = R - L
            length = min(heights[R], heights[L])
            area = max(area, width*length)
            
            if heights[R] <  heights[L]:
                R -= 1
            else:
                L += 1

        return area

        