from typing import List


class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                # Minimum lies strictly to the right of mid
                left = mid + 1
            else:
                # mid could be the minimum, so keep it in range
                right = mid

        return nums[left]
