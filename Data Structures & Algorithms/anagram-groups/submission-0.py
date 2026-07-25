class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}
        for s in strs:
            if "".join(sorted(s)) in map:
                map["".join(sorted(s))].append(s)
            else:
                map["".join(sorted(s))] = [s]
        
        sol = []
        for key in map:
            sol.append(map[key])
        
        return sol