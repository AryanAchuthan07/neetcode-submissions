class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if nums == []:
            return 0
        
        map = {}
        arr = sorted(nums)
        for num in arr:
            if num in map:
                map[num+1] = map[num] + 1
            else:
                map[num+1] = 1

        return max(map.values())