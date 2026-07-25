class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers)-1

        while numbers[r] + numbers[l] != target:
            total = numbers[l] + numbers[r]
            if total < target:
                l += 1
                while numbers[l-1] == numbers[l]:
                    l += 1
            else:
                r -= 1
                while numbers[r+1] == numbers[r]:
                    r += 1
        return [l+1, r+1]