# Problem: Check if a Number is a Prime Number
#Approaches:
# Brute Force Approach:
    # Time Complexity: O(n)
    # Space Complexity: O(1)
# Optimized Approach:
# Time Complexity: O(sqrt(n))
# Space Complexity: O(1)
class Solution:
    def isPrime(self, n):
        if n==1:
            return False
        i=2
        while i*i <=n:
            if n%i==0:
                return False
            i+=1
        return True
