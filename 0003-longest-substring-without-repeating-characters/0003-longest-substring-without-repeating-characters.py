class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_seen = {}
        left = 0
        max_length = 0

        for right, char in enumerate(s):
            # If the character was seen inside the current window, move the left pointer
            if char in last_seen and last_seen[char] >= left:
                left = last_seen[char] + 1
            
            # Update the latest index of the character
            last_seen[char] = right
            
            # Calculate the current window size and update max_length
            max_length = max(max_length, right - left + 1)

        return max_length
