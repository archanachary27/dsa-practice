# Find Missing Number
# Approaches:
#1. Brute Force: Traverse the array and for every element, check if it is
class Solution:
    def missingNumber(self, nums):
        n=len(nums)
        for i in range(n+1):
            if i not in nums:
                return i
#2. Better : By using Hashing, store all the elements in a set and then check for the missing number
# (Time Complexity: O(n) and Space Complexity: O(n))
class Solution:
    def missingNumber(self, nums):
        HArray=[0]*(len(nums)+1)
        for num in nums:
            HArray[num]+=1
        for i in range(0,len(nums)+1):
            if HArray[i]==0:
                return i
#3. Optimal 1: By using the formula for the sum of first n natural numbers, we can find the missing number
# (Time Complexity: O(n) and Space Complexity: O(1))
class Solution:
    def missingNumber(self, nums):
        N=len(nums)
        sum1=(N*(N+1))//2
        sum2=sum(nums)
        missing = sum1-sum2
        return missing
#4. Optimal 2: By using XOR operation, we can find the missing number
# (Time Complexity: O(n) and Space Complexity: O(1))    
class Solution:
    def missingNumber(self, nums):
        N=len(nums)
        xor1=0
        xor2=0
        for i in range(N):
            xor1^= (i+1)
            xor2^=nums[i]   
        return xor1^xor2