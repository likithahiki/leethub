from typing import List

class Solution:

  def isValidSudoku(self, board: List[List[str]]) -> bool:
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]

    for r in range(9):
      for c in range(9):
        val = board[r][c]

        # Skip empty cells
        if val == ".":
          continue

        # Map (r, c) coordinates to a box index from 0 to 8
        box_idx = (r // 3) * 3 + (c // 3)

        # Check for duplicates in the current row, column, or 3x3 box
        if val in rows[r] or val in cols[c] or val in boxes[box_idx]:
          return False

        # Record the digit in all three sets
        rows[r].add(val)
        cols[c].add(val)
        boxes[box_idx].add(val)

    return True
