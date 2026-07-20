# Problem: Find the Largest Digit in a Number
# Time Complexity: O(log10(n))
# Space Complexity: O(1)
class Solution:
    def largestDigit(self, n):
        lar=0
        while n>0:
            last=n%10
            if last > lar:
                lar=last
            n=n//10
        return lar