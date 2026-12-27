class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        result = []
        path = []

        def backtrack(start: int, remaining: int) -> None:
            if remaining == 0:
                result.append(path.copy())
                return

            for i in range(start, len(candidates)):
                num = candidates[i]

                # Skip duplicate choices at the same recursion depth
                if i > start and num == candidates[i - 1]:
                    continue

                # Since candidates is sorted, later numbers are also too large
                if num > remaining:
                    break

                path.append(num)
                backtrack(i + 1, remaining - num)
                path.pop()

        backtrack(0, target)
        return result
