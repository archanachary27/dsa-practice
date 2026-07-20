# Problem: Reverse a Number
# Time Complexity: O(log10(n))
# Space Complexity: O(1)
class Solution:
    def reverseNumber(self, n):
        rev=0
        while n>0:
            last = n%10
            rev= rev*10+last
            n=n//10
        return rev