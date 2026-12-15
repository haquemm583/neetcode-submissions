class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        closed_to_open = {")" : "(", "}" : "{","]" : "["}

        for symbol in s:
            if stack and symbol in closed_to_open:
                if closed_to_open[symbol] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(symbol)
        return True if not stack else False