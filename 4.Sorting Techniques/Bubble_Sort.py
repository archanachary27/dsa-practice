# Bubble Sort
# Time Complexity: O(n^2)
# Space Complexity: O(1)
class Solution:
    def bubbleSort(self, nums):
        temp=0
        for i in range(len(nums)-1):
            for j in range(len(nums)-i-1):
                if nums[j]>nums[j+1]:
                    temp=nums[j]
                    nums[j]=nums[j+1]
                    nums[j+1]=temp
        return nums
obj = Solution()
print(obj)
