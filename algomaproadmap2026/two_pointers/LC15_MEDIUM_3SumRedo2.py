class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        # Sort the values into ascending order so that a two pointer approach can be used   
        nums.sort()

    
        res = []

        for i in range(len(nums)-1):
            if i>0 and nums[i] == nums[i-1]:
                break
            print(f"i = {i}")
            target = 0- nums[i]
            left_pointer = i+1
            right_pointer = len(nums)-1

            while left_pointer < right_pointer:
                sum = nums[left_pointer] + nums[right_pointer]

                if sum == target:
                    triplet = [nums[i], nums[left_pointer], nums[right_pointer]]
                    res.append(triplet)
                    while nums[left_pointer+1] == nums[left_pointer] or nums[right_pointer-1] == nums[right_pointer]:
                        left_pointer +=1
                        right_pointer -=1
                
                elif sum > target:
                    right_pointer -=1
                
                elif sum < target:
                    left_pointer +=1


        return res



if __name__ == "__main__":
    sol = Solution()
    print(sol.threeSum([-1,0,1,2,-1,-4]))
    print(sol.threeSum([1,2,0,1,0,0,0,0]

))