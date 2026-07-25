class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        right = 1

        long = 0

        while right <= len(s):
            if len(set(s[left:right])) == len(s[left:right]):
                long = max(long, len(s[left:right]))
                right += 1
            else:
                left += 1

        return long