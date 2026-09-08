# Second Largest Element in an Array
#Approaches:
#1. Brute Force: Sort the array and return the second last element. (Time Complexity: O(nlogn) and Space Complexity: O(1))
class Solution:
    def secondLargestElement(self, nums):
        if len(nums)<2:
            return -1
        nums.sort()
        return nums[-2]
    
#2. Better: (Time Complexity: O(2n) and Space Complexity: O(1))
class Solution:
    def secondlargestElement(self, nums):
        n = len(nums)
        if n<2:
            return -1   
        largest = second_largest = float('-inf')
        for i in range(n):
            largest = max(largest, nums[i])
        for i in range(n):
            if nums[i] != largest:
                second_largest = max(second_largest, nums[i])
        if second_largest == float('-inf'):
            return -1   
        return second_largest

#3. Optimal: (Time Complexity: O(n) and Space Complexity: O(1))
class Solution:
    def secondlargestElement(self, nums):
        n = len(nums)
        if n<2:
            return -1   
        largest = second_largest = float('-inf')
        for i in range(n):
            largest = max(largest, nums[i])
        for i in range(n):
            if nums[i] != largest:
                second_largest = max(second_largest, nums[i])
        if second_largest == float('-inf'):
            return -1   
        return second_largest
nums=[4, 2, 7, 1, 3]
solution = Solution()
result = solution.secondlargestElement(nums)
if result != -1:
    print(f"Second largest element is: {result}")


        
