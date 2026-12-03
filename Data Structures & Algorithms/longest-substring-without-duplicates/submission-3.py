class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        maxLength = 0
        right = 0
        charSet = set()
        while right < len(s):
            while right < len(s) and s[right] not in charSet:
                charSet.add(s[right])
                right += 1
            num = (right-left)
            maxLength = max(maxLength, num)
            charSet.remove(s[left])
            left += 1
        return maxLength