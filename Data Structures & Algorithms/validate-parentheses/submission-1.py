class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for v in s:
            if v == "{" or v == "[" or v == "(":
                stack.append(v)
            elif stack:
                if v == "}":
                    if stack.pop() != "{":
                        return False
                elif v == "]":
                    if stack.pop() != "[":
                        return False
                elif v == ")":
                    if stack.pop() != "(":
                        return False
            else:
                return False
        
        return len(stack) == 0