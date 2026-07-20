# Problem: Count Prime Numbers up to N
# Approaches:
# Brute Force Approach:
    # Time Complexity: O(N2)
    # Space Complexity: O(1)
# Optimized Approach:
# Time Complexity: O(N*sqrt(N))
# Space Complexity: O(1)
class Solution:
    def isprime(self,n):
        if n<2:
            return False
        i=2
        while i*i<=n:
            if n%i==0:
                return False
            i+=1
        return True
    def primeUptoN(self, n):
        count=0
        for i in range(2,n+1):
            if self.isprime(i):
                count+=1
        return count
            
        