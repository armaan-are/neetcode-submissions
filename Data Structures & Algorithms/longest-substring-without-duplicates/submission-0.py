class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        maxLength = 0
        right = 0
        charSet = set()
        while right < len(s) - 1:
            while s[right] not in charSet:
                charSet.add(s[right])
                right += 1
            num = (right-left) + 1
            maxLength = max(maxLength, num)
            charSet.remove(s[left])
            left += 1
        return maxLength - 1