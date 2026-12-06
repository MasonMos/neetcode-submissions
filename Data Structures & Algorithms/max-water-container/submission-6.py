class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxArea = 0
        left = 0
        right = len(heights) - 1

        while left < right:
            width = right - left
            if heights[left] < heights[right]:
                maxArea = max(maxArea, width * heights[left])
                left += 1
            else:
                maxArea = max(maxArea, width * heights[right])
                right -= 1
        
        return maxArea