class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:

        # res[i] is the number of days to wait after day i for a warmer day, or 0 if there is none
        res = [0] * len(temperatures)

        # Stack of day indices that are still waiting for a warmer day
        stack = []

        for i in range(len(temperatures)):

            # Nothing is waiting, so day i just joins the stack
            if not stack: 
                stack.append(i)
            else:
                # While day i is warmer than the day on top, that day has found its warmer day
                # Settle it, then check the next day down. Stop at the first day that is not beaten,
                # because the days below it are at least as warm, so day i cannot beat them either
                while stack and temperatures[i] > temperatures[stack[-1]]:
                    # Days waited = distance between day i and the settled day
                    res[stack[-1]] = i - stack[-1]
                    stack.pop()
                # Day i now waits for its own warmer day
                stack.append(i)

        # Days still on the stack never found a warmer day, so they stay 0
        return res
            
# Time Complexity: O(N), where N is the number of integers in temperatures
    # The for loop runs N times, and each run does O(1) work outside the while loop
        # The while loop pops days from the stack.  Each index is pushed onto the stack exactly once and popped at most once, so the total number of pops across
        # the whole loop is at most N
        # One run can pop many days (up to N-1, for example i =4 , [20,2,1,0,100]), but those pops are already counted in the total of at most N.
        # Total = O(N) for the loop + at most O(N) pops = O(N)


# Space Complexity: O(N), where N is the number of elements in the temperatures
    # The stack holds at most N indices, when the temperatures are strictly decreasing
    # res is the output, so it is not counted.
    # i takes constant space


if __name__ == "__main__":
    sol = Solution()
    print(sol.dailyTemperatures([73,74,75,71,69,72,76,73]))
    print(sol.dailyTemperatures([[30,40,50,60]]))
    print(sol.dailyTemperatures([[30,60,90]]))


            