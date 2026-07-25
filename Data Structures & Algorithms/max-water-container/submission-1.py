class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_vol = 0
        
        l = 0
        r = len(heights) - 1

        while l < r:
            temp_vol = min(heights[l], heights[r]) * (r-l)
            max_vol = max(temp_vol, max_vol)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        
        return max_vol
        