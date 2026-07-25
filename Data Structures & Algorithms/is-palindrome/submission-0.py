class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = ("").join([c for c in s if c.isalnum()]).lower()
        back = len(s) - 1
        front = 0

        while front <= back:
            if s[front] != s[back]:
                return False
            front += 1
            back -= 1

        return True