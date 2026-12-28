import math
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in range(len(tokens)):
            if tokens[i] == "+":
                second_elem = stack.pop()
                first_elem = stack.pop()
                res = first_elem + second_elem
                stack.append(res)
            
            elif tokens[i] == "-":
                second_elem = stack.pop()
                first_elem = stack.pop()
                res = first_elem - second_elem
                stack.append(res)
            
            elif tokens[i] == "*":
                second_elem = stack.pop()
                first_elem = stack.pop()
                res = first_elem * second_elem
                stack.append(res)
            
            elif tokens[i] == "/":
                second_elem = stack.pop()
                first_elem = stack.pop()
                res = int(first_elem / second_elem)

                stack.append(res)
            
            else:
                num = int(tokens[i])
                stack.append(num)
            
        return stack[-1]
                    
        