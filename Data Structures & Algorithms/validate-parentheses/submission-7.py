class Solution:
    def isValid(self, s: str) -> bool:

        stack = []

        for char in s:
            if char in ["(", "{", "["]:
                stack.append(char)
            else:
                match char:
                    case ")":
                        if stack and stack[-1] == "(":
                            stack.pop()
                        else:
                            return False
                    case "}":
                        if stack and stack[-1] == "{":
                            stack.pop()
                        else:
                            return False
                    case "]":
                        if stack and stack[-1] == "[":
                            stack.pop()
                        else:
                            return False
        
        if len(stack) > 0:
            return False

        return True
 