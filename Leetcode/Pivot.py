# Given an array of integers nums, calculate the pivot index of this array.
# The pivot index is the index where the sum of all the numbers strictly to the left of the index is equal to the sum of all the numbers strictly to the index's right.
# If the index is on the left edge of the array, then the left sum is 0 because there are no elements to the left. This also applies to the right edge of the array.
# Return the leftmost pivot index. If no such index exists, return -1.


class Solution(object):
    def pivotIndex(self, nums):
        total = sum(nums) ## Adds up all the numbers in the array and stores the result in total. This is computed only once, at the start.
        leftsum = 0 ## Stores the sum of all numbers to the left of the current position. It starts at 0 because there is nothing before index 0.

        for i, x in enumerate(nums): ## Loops through the array from left to right. enumerate gives you two things on each iteration:
            rightsum = total - leftsum - x ## Calculates the right-side sum without another loop. From the total, remove the left part, then remove the number you’re standing on (x).
            if leftsum == rightsum: ## Checks whether the left sum equals the right sum. If so, the current index is the pivot.
                return i ## If the condition is true, return the index i as the answer and stop the function
            leftsum += x ## This only runs when the current index is not the pivot. We add x to leftsum so that in the next iteration, this number counts as part of the left side.
        
        return -1 ## This is aligned with for, so it only runs after the loop finishes without finding a pivot. That means no index satisfies the condition, so we return -1.
        

#################################################################### EXERCISEE ####################################################################



# Given an array `nums` and a target number, find the first index where the number is found. If it is not found, return -1.
# return -1

class Solution(object):
    def findTarget(self, nums, target):
        for i, x in enumerate(nums):
            if x == target:
                return i

        return -1


sol = Solution()
print(sol.findTarget([4, 2, 7, 2, 9], 7))



# Given an array. For each index, calculate the number of elements to the left and to the right of that element.

nums = [2, 4, 1, 5] #rightsum[0] = 4 + 1 + 5 = 10
total = sum(nums)
leftsum = 0

for i, x in enumerate(nums):
    rightsum = total - leftsum - x 

    print(i, leftsum, rightsum)
    leftsum += x