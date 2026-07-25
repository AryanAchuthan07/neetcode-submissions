class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        add = 1
        zero = 0

        for num in nums:
            if num != 0:
                add *= num
            else:
                zero += 1
        
        output = []
        for num in nums:
            if zero > 1:
                output.append(0)
            elif zero == 1 and num == 0:
                output.append(add)
            elif zero == 1 and num != 0:
                output.append(0)
            else:
                output.append(int(add/num))
        
        return output