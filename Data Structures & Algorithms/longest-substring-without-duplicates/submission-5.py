class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charset = set()
        left = 0
        right = 0
        longest = 0
        for right in range(len(s)):
            if right not in charset:
                charset.add(s[right])
            elif right in charset:
                charset.remove(s[left])
                left += 1
            longest = max(longest, len(charset))
        return longest