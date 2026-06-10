class Solution:
    def isValid(self, s: str) -> bool:
        valid_open = ["{", "(", "["]
        stack = []
        for c in s:
            if c in valid_open:
                stack.append(c)
            else:
                if stack and (stack[-1] == "(" and c == ")" or stack[-1] == "[" and c == "]" or stack[-1] == "{" and c == "}"):
                    stack = stack[0:-1]
                else:
                    return False

        return not stack
