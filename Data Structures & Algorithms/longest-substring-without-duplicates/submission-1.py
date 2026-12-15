class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        max_size = 0
        l = 0
        map = {}

        for r in range (len(s)):
            if s[r] in map:
                l = max(map[s[r]] + 1, l)
            map[s[r]] = r
            max_size=max(max_size, r-l+1)
        return max_size
            

        