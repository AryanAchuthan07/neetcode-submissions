class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        l = 0
        r = len(s1)
        map1 = {}
        map2 = {}

        for i in range(len(s1)):
            if s1[i] in map1:
                map1[s1[i]] += 1
            else:
                map1[s1[i]] = 1

            if s2[i] in map2:
                map2[s2[i]] += 1
            else:
                map2[s2[i]] = 1

        while r < len(s2):
            if map1 == map2:
                return True
            else:
                map2[s2[l]] -= 1
                if map2[s2[l]] == 0:
                    map2.pop(s2[l])
                l += 1

                if s2[r] in map2:
                    map2[s2[r]] += 1 
                else:
                    map2[s2[r]] = 1
                r += 1

        return map1 == map2

