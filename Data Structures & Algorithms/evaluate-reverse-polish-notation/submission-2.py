class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            if token in "+*-/":
                openrad_2 = stack.pop()
                operand_1 = stack.pop()
                if token == "+":
                    stack.append(operand_1+openrad_2)
                elif token == "-":
                    stack.append(operand_1-openrad_2)
                elif token == "*":
                    stack.append(operand_1*openrad_2)
                else:
                    stack.append(int(operand_1/openrad_2))
            else:
                stack.append(int(token))
            
        return stack[0]

        