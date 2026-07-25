class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        elif len(nums) == 2:
            return min(nums[0], nums[1])

        m = (len(nums)-1)//2
        if nums[-1] > nums[m]:
            return self.findMin(nums[0:m+1])
        else:
            return self.findMin([nums[0]] + nums[m+1:])