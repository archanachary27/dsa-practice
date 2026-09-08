# Remove Duplicates from Sorted Array
# Approaches:
#1. Brute Force: Traverse the array and for every non-duplicate element, and store in counter
# (Time Complexity: O(n log n ) and Space Complexity: O(n))
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
       s=set()
       for i in range(len(nums)): 
        s.add(nums[i])
       arr=sorted(s)
       for j in range(len(arr)):
        nums[j]=arr[j]
       return len(arr)
# 2. Optimal: By taking two pointers, one for traversing the array and another for keeping track of the position of non-duplicate elements
# (Time Complexity: O(n) and Space Complexity: O(1))
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        left=0
        for right in range(1,len(nums)):
            if nums[left]!=nums[right]:
               left+=1
               nums[left]=nums[right]
        return left+1
nums=[0,0,1,1,1,2,2,3,3,4]
s=Solution()
k=s.removeDuplicates(nums)
print(k)
print(nums[:k])

            