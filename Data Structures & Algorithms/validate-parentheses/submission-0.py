class Solution:
    def isValid(self, s: str) -> bool:
        my_stack = []

        for p in s:
            if p == '[' or p == '{' or p == '(':
                my_stack.append(p)

            elif p == ']':
                if not my_stack or my_stack[-1] != '[':
                    return False
                my_stack.pop()

            elif p == '}':
                if not my_stack or my_stack[-1] != '{':
                    return False
                my_stack.pop()

            elif p == ')':
                if not my_stack or my_stack[-1] != '(':
                    return False
                my_stack.pop()

        return not my_stack