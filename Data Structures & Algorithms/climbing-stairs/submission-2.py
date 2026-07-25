class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}
        
        def helper(self, n: int):
            if n in memo:
                return memo[n]
            elif n == 0:
                return 1
            elif n < 0:
                return 0
            else:
                memo[n-1] = helper(self, n-1)
                memo[n-2] = helper(self, n-2)
                return memo[n-1] + memo[n-2]

        return helper(self, n)