class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums)-1
        m = (r + l)//2

        while r-l > 1:
            if nums[m] > target:
                r = m
            elif nums[m] == target:
                return m
            else:
                l = m
            m = (r + l)//2

        if nums[r] == target:
            return r
        if nums[l] == target:
            return l
        return -1
        
