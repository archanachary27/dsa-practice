# Sum of Array Elements using Recursion
# time complexity: O(n)
# space complexity: O(n) due to recursion stack 
class Solution:
    def array(self,nums,i):
        if i == len(nums):
            return 0 
        return nums[i]+self.array(nums,i+1)
    def arraySum(self, nums):
        return self.array(nums,0)