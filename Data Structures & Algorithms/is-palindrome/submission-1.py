class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        newStr = "".join(c for c in s if c.isalnum()).lower()
        right = len(newStr) - 1
        while left < right:
            if newStr[left] != newStr[right]:
                return False
            left += 1
            right -= 1
        return True
