# Bubble Sort Using Recursion
# Time Complexity: O(n^2) space complexity: O(n)
def bubbleSort(arr, n):
    if n == 1:
        return
    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            arr[i], arr[i + 1] = arr[i + 1], arr[i]
    bubbleSort(arr, n - 1)
# Time Complexity: O(n^2) space complexity: O(n)
class Solution:
    def helper(self,nums,n):
        if n==1:
            return 
        for i in range(n-1):
            if nums[i]>nums[i+1]:
                nums[i],nums[i+1]=nums[i+1],nums[i]
        self.helper(nums,n-1)
    def bubbleSort(self, nums):
        self.helper(nums,len(nums))
        return nums
