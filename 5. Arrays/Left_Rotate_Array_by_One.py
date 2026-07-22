# Left Rotate Array by One
# time complexity: O(n)
# space complexity: O(1)
class Solution:
    def rotateArrayByOne(self, nums):
        first=nums[0]
        for i in range(len(nums)-1):
            nums[i]=nums[i+1]
        nums[-1]=first
        print(nums)