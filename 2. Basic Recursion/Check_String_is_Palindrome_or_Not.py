# Check if a String is a Palindrome using Recursion#
# time complexity: O(n)
# space complexity: O(n) due to recursion stack 
#by using recursion two pointers
class Solution:    
    def reverse(self,s,left,right):
        if left >=right:
            return True
        if s[left]!=s[right]:
            return False
        return self.reverse(s,left+1,right-1)
    def palindromeCheck(self, s):
        left=0
        right=len(s)-1
        return self.reverse(s,left,right)
