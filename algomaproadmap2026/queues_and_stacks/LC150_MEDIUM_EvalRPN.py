class Solution:
    def evalRPN(self, tokens: list[str]) -> int:

        # Initialise an empty stack to store integers in the expression
        stack = []

        for num in tokens:
            if num != "+" and num != "-" and num != "/" and num != "*":
                number = int(num)
                stack.append(number)

            else:
                x = stack.pop()
                y = stack.pop()

                if num == "+":
                
                    stack.append(x+y)

                elif num == "-":
                    stack.append(y-x)
                
                elif num == "/":
                    res = y/x
                    stack.append(int(res))

                elif num == "*":
                    stack.append(x*y)
        
        return stack[0]

    # Time Complexity: O(N), where N is the number of strings in tokens 
        # The for loop runs N times, where N is the number of strings in tokens -> O(N)
        # Each run of the for loop does O(1) work -> (comparisons, append, pop, and arithmetic)
        # The return statement just returns the remaining element at the top of the stack, so it does not need to traverse through the stack -> O(1)
        # Total = O(N) * O(1) = O(N)
        
    # Space Complexity: O(N), where N is the number of strings in tokens
        # The stack holds only integers, and each operator reduces its size by 1 (pops 2, pushes 1)
        # The worst case is all the numbers appearing before any operator, so the stack holds about N/2 + 1 integers -> O(N)
        # Only a fixed number of other variables are used -> O(1)
        # Total = O(N) + O(1) = O(N)