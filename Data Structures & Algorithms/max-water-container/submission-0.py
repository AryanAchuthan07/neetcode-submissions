class Solution:
    def maxArea(self, heights: List[int]) -> int:
        vol = 0

        for i, height in enumerate(heights):
            for j in range(i+1, len(heights)):
                v = min(height, heights[j]) * (j-i)
                if v > vol:
                    vol = v
        
        return vol