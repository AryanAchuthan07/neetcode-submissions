class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        open = ["(", "{", "["]

        for c in s:
            if c in open:
                stack.append(c)
            elif stack != []:
                if c == "}" and stack[-1] == "{" or c == "]" and stack[-1] == "[" or c == ")" and stack[-1] == "(":
                    stack = stack[:len(stack)-1]
                else:
                    return False
            else:
                return False
        return stack == []

