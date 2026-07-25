class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles = sorted(piles)
        r = piles[-1]
        l = 1

        def works(k):
            total = 0
            for item in piles:
                if item%k == 0:
                    total += item/k
                else:
                    total += item//k + 1
            return total <= h
        
        while r > l:
            m = (l+r)//2
            if works(m):
                r = m-1
            else:
                l = m+1

        if works(r):
            return r
        else:
            return r+1