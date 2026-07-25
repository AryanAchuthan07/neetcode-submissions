class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        nums = sorted(nums)
        i = 1
        while i == i:
            if nums[i] == nums[i-1]:
                return nums[i]
            i += 1