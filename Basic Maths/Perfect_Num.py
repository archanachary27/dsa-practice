# Problem: Check if a Number is a Perfect Number
# Approaches:
# Brute Force Approach:
    # Time Complexity: O(n) 
    # Space Complexity: O(1)
# Optimized Approach:
# Time Complexity: O(sqrt(n))
# Space Complexity: O(1)
import math
class Solution:
    def isPerfect(self, n: int) -> bool:
        sum=0
        if n==1:
            return False
        for i in range(1,int(math.sqrt(n))+1):
            if n %i ==0:
                sum +=i
                if n // i != n and i != n //i:
                    sum = sum + (n//i)
        if sum == n:
            return True
        return False