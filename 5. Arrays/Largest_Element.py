# Largest Element in an Array
# Approaches:
#1.Brute Force: Sort the array and return the last element. (Time Complexity: O(nlogn) and Space Complexity: O(1))
class Solution:
    def largestElement(self, nums):
        if len(nums)==1:
            return nums[0]
        nums.sort()
        return nums[-1]
    
#2.Optimal: Traverse the array and keep track of the largest element. (Time Complexity: O(n) and Space Complexity: O(1))
class Solution:
    def largestElement(self, nums):
        if len(nums)==1:
            return nums[0]
        lar=nums[0]
        for num in nums:
            if num>lar:
                lar=num
        return lar