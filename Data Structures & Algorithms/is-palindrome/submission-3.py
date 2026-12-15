class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s = s.strip()
        s = re.sub(r'[^a-zA-Z0-9]', '', s)

        left = 0
        right = len(s) - 1

        while left < right:
            left_char = s[left]
            right_char = s[right]

            if left_char != right_char:
                return False
            else:
                left = left + 1
                right = right - 1
        
        return True