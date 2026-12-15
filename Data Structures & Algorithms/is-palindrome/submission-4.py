class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_s = "".join(char for char in s if char.isalnum())
        clean_s = clean_s.lower()

        left_ptr = 0
        right_ptr = len(clean_s) - 1

        while left_ptr < right_ptr:
            if clean_s[left_ptr] != clean_s[right_ptr]:
                return False
            left_ptr +=1
            right_ptr -=1
        return True
        