# Selection Sort
# Time Complexity: O(n^2)
# Space Complexity: O(1)
class Solution:
    def selectionSort(self, nums):
        for i in range(len(nums)-1):
            mini=i
            temp=0
            for j in range(i+1,len(nums)):
                if nums[j]<nums[mini]:
                    mini = j
            temp = nums[i]
            nums[i]= nums[mini]
            nums[mini]=temp
        return nums