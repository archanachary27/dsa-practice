# Problem: Count of Digits of a Number

# Approaches:
# 1.Solution 1:  
    # time complexity:O(log10(N)) 
    # space complexity:O(1)
# 2.Solution 2:  
    # time complexity:O(1)
    # space complexity:O(1)

# Uploaded solution: Optimal
import math
class Solution:
    def countDigit(self, n):
        if n==0:
            return 1
        count=int(math.log10(n)+1)
        return count