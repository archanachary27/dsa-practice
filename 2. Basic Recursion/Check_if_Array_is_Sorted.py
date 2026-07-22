# Check if an Array is Sorted using Recursion
# time complexity: O(n)
# space complexity: O(n) due to recursion stack
class Solution:
    def check(self,nums,left,right):
        if right ==len(nums):
            return True
        if nums[left]>nums[right]:
            return False
        return self.check(nums,left+1,right+1)
    def isSorted(self, nums):
        return self.check(nums,0,1)