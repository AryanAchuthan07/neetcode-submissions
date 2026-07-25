class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}
        for num in nums:
            if num in map:
                map[num] += 1
            else:
                map[num] = 1
        
        vals = list(map.values())
        vals = sorted(vals)

        key_sols = []
        for i in range(k):
            key_sols.append(vals[len(vals)-1-i])

        num_sols = []
        for val in map:
            if map[val] in key_sols:
                num_sols.append(val)

        return num_sols