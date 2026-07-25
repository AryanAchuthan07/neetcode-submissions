class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        total = 0
        given = 0

        for i in range(len(nums)):
            total += (i + 1)
            given += nums[i]

        return total - given
