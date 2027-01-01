from typing import List


class Solution:
    def maximalRectangle(self, matrix: List[List[str]]) -> int:
        if not matrix or not matrix[0]:
            return 0

        cols = len(matrix[0])
        heights = [0] * (cols + 1)  # Trailing 0 flushes the stack at row end
        max_area = 0

        for row in matrix:
            for c in range(cols):
                heights[c] = heights[c] + 1 if row[c] == "1" else 0

            stack = [-1]  # Sentinel index for width calculation
            for c in range(cols + 1):
                while heights[c] < heights[stack[-1]]:
                    h = heights[stack.pop()]
                    w = c - stack[-1] - 1
                    area = h * w
                    if area > max_area:
                        max_area = area
                stack.append(c)

        return max_area
