class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        if not temperatures:
            return []

        index = len(temperatures)-2
        stack = [index+1]
        sol = [0]

        while index >= 0:
            while stack and temperatures[index] >= temperatures[stack[-1]]:
                stack = stack[:-1]
            
            if stack:
                sol = [stack[-1]-index] + sol
            else:
                sol = [0] + sol
            stack.append(index)

            index -= 1

        return sol

