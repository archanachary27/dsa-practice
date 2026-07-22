# Maximum Consecutive Ones
# time complexity: O(n)
# space complexity: O(1)
class Solution:
    def findMaxConsecutiveOnes(self, nums):
        count=0
        maX_ =0
        for i in range(len(nums)):
            if nums[i]==1:
                count+=1
                maX_ = max(maX_, count)
            else:
                count = 0
           
        return maX_
