class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res = ""
        for i, letter in enumerate(strs[0]):
            for word in strs:
                if i >= len(word) or letter != word[i]:
                    return res
                
            res += letter
        
        return res