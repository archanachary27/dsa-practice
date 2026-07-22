# Linear Search in an Array
# time complexity: O(n)
# space complexity: O(1)
class Solution:
    def search(self, nums, target):
        for i in range(len(nums)):
            if nums[i] == target:
                return i
        return -1