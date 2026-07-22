# Reverse a String using Recursion
# time complexity: O(n)
# space complexity: O(n) due to recursion stack
class Solution:
    def reverse(self,s,lift,right):
        if lift>right:
            return s
        s[lift],s[right]=s[right],s[lift]
        return self.reverse(s,lift+1,right-1)
    def reverseString(self,s):
        n=len(s)
        lift=0
        right=n-1
        return self.reverse(s,lift,right)