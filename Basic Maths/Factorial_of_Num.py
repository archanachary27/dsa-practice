# Problem: Factorial of a Number
# Time Complexity: O(n)     
# Space Complexity: O(1)    
class Solution:
    def factorial(self, n):
        fact =1
        for i in range(1,n+1):
            fact *=i
        return fact
