class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {s[0]: 1}
        longest = 0

        l = 0
        r = 1
        while r <= len(s):
            window = s[l:r]
            if len(window) - max(count.values()) <= k:
                longest = max(len(window), longest)
                r += 1
                if r != len(s) + 1:
                    if s[r-1] in count:
                        count[s[r-1]] += 1
                    else:
                        count[s[r-1]] = 1 

            else:
                l += 1
                count[s[l-1]] -= 1
            
        return longest
            

            