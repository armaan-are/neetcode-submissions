class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        cleanStr = "".join(c for c in s if c.isalnum()).lower()
        right = len(cleanStr) -1
        while left < right:
            if cleanStr[left] != cleanStr[right]:
                return False
            left += 1
            right -= 1
        return True
