class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        
        def expand(left, right):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                right += 1
                left -=1

            return s[left + 1:right]
        
        answer = ""

        for i in range(len(s)):
            odd = expand(i, i + 1)
            even = expand(i, i)
            if len(odd) > len(even):
                if len(odd) > len(answer):
                    answer = odd
            else:
                if len(even) > len(answer):
                    answer = even
        return answer


            