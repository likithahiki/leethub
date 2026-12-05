class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""
        
        # Loop through each character index of the first string
        for i in range(len(strs[0])):
            char = strs[0][i]
            
            # Compare this character with the same position in all other strings
            for s in strs[1:]:
                if i == len(s) or s[i] != char:
                    return strs[0][:i]
                    
        return strs[0]

