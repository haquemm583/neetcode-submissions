class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        longest_sub = 0

        left = 0
        right = 0

        freqs = defaultdict(int)

        while right < len(s):
            freqs[s[right]] += 1
            while freqs[s[right]] > 1:
                freqs[s[left]] -= 1
                left += 1
            
            longest_sub = max(longest_sub, right - left + 1)
            right += 1
        return longest_sub
            