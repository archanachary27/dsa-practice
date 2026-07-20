# Problem: Find all Divisors of a Number
# Approaches:
# Brute Force Approach:
    # Time Complexity: O(n) 
    # Space Complexity: O(d) where d is the number of divisors
# Optimized Approach:   
    # Time Complexity: O(sqrt(n)+d log d) where d is the number of divisors
    # Space Complexity: O(d) where d is the number of divisors
import math
class Solution:
    def divisors(self, n):
        div=[]
        sqrt= int(math.sqrt(n))
        for i in range(1,sqrt+1):
            if n%i==0:
                div.append(i)
                if i !=n//i:
                    div.append(n//i)
        div.sort()
        return div