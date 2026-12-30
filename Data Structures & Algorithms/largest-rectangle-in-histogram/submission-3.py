class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        i = 0
        max_area = heights[0]
        height = heights[0]
        while i < len(heights):
            while stack and heights[stack[-1]] > heights[i]:
                popped_idx = stack.pop()
                height = heights[popped_idx]
                 
                if stack:
                    width = i - stack[-1] - 1
            
                else:
                    width = i
            
                area = height * width
                max_area = max(area, max_area)
        
            stack.append(i)
            i += 1
        
        while stack:
            popped_idx = stack.pop()
            height = heights[popped_idx]

            if stack:
                width = len(heights) - stack[-1] - 1
            else:
                width = len(heights)
            
            area = height * width
            max_area = max(area, max_area)
 
        return max_area

