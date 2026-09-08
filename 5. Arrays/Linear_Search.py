# Linear Search in an Array
# time complexity: O(n)
# space complexity: O(1)
class Solution:
    def search(self, nums, target):
        for i in range(len(nums)):
            if nums[i] == target:
                return i
        return -1
nums=[4, 2, 7, 1, 3]
target=1
solution = Solution()
result = solution.search(nums, target)
if result != -1:
    print(f"Element found at index: {result}")  
