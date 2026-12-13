from typing import List


class Solution:

  def combinationSum(
      self, candidates: List[int], target: int
  ) -> List[List[int]]:
    result = []
    candidates.sort()

    def backtrack(remaining: int, start_index: int, path: List[int]):
      # Base case: exact target reached
      if remaining == 0:
        result.append(list(path))
        return

      for i in range(start_index, len(candidates)):
        # Stop early since array is sorted and further numbers will be too large
        if candidates[i] > remaining:
          break

        # Choose the current number
        path.append(candidates[i])

        # Recurse with the same 'i' because numbers can be reused unlimited times
        backtrack(remaining - candidates[i], i, path)

        # Undo the choice (backtrack) to explore other combinations
        path.pop()

    backtrack(target, 0, [])
    return result
