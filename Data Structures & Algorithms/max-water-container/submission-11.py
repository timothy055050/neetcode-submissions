class Solution:
    def maxArea(self, heights: List[int]) -> int:

        left = 0 
        right = len(heights)-1
        area = 0
        
        while left < right:

            newarea = (right - left) * min(heights[left], heights[right])
            maxarea = max(area, newarea)
            area = maxarea
            
            if heights[left] < heights[right]:
                left += 1

            else:
                right -= 1
        
        return maxarea

                