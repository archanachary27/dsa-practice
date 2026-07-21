# Insertion Sort
# Time Complexity: O(n^2)
# Space Complexity: O(1)    
class Solution:
    def insertionSort(self, nums):
        temp=0
        j=0
        for i in range(len(nums)):
            j=i
            while j>0 and nums[j-1]>nums[j]:
                temp = nums[j-1]
                nums[j-1]=nums[j]
                nums[j]=temp
                j-=1
        return nums
