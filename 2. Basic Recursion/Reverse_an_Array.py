# Reverse an Array using Recursion
# time complexity: O(n)
# space complexity: O(n) due to recursion stack 
class Solution:
    def reverse(self,nums,left,right):
        if left>right:
            return nums
        nums[left],nums[right]=nums[right],nums[left]
        return self.reverse(nums,left+1,right-1)
    def reverseArray(self, nums):
        left =0
        right=len(nums)-1
        return self.reverse(nums,left,right)