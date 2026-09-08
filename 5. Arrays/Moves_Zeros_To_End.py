# Move Zeros to End
# Approaches:
#1. Brute Force: Traverse the array and for every non-zero element, and store in counter
# (Time Complexity: O(2*n) and Space Complexity: O(n))
from symtable import Class


class Solution:
    def moveZeroes(self, nums):
        n=len(nums)
        temp=[0]*n
        count=0
        for i in range(len(nums)):
            if nums[i]!=0:
                temp[count]=nums[i]
                count+=1
        for i in range(count):
            nums[i]=temp[i]
        for i in range(count,n):
            nums[i]=0
        return nums
#2. Optimal: By taking two pointers, one for traversing the array and another for keeping track of the position of non-zero elements
# (Time Complexity: O(n) and Space Complexity: O(1)) 
class Solution:
    def moveZeroes(self, nums):
        n=len(nums)
        left =0
        right=0
        for right in range(n):
            if nums[right]!=0:
                nums[left],nums[right]=nums[right],nums[left]
                left+=1
            right+=1
        return nums
nums=[0,1,0,3,12]
s=Solution()
print(s.moveZeroes(nums))

    