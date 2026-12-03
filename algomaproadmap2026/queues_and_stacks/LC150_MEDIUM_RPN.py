class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        
        # Initialise an empty stack, that will store the integers
        stack = []

        for num in tokens:
            if num != "+" and num != "-" and num != "*" and num != "/":
                stack.append(num)
                print(stack)


            elif len(stack) > 1:
                x = int(stack.pop())
                y = int(stack.pop())
                if num == "+":
                    stack.append(x+y)
                    print(stack)
                    
                elif num == "-":
                    stack.append(x-y)
                    print(stack)
                
                elif num == "*":
                    stack.append(x*y)
                    print(stack)
                
                elif num == "/":
                    res = int(y/x)
                    stack.append(res)
                    print(stack)
            else:
                return stack[-1]

        
        return stack[-1]
                


if __name__ == "__main__":
    sol =Solution()
    print(sol.evalRPN(["10","6","9","3","+","-11","*","/","*","17","+","5","+"]))