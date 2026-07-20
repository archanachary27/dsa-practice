# Problem: Check if a Number is a Palindrome
# Time Complexity: O(log10(n))
# Space Complexity: O(1)
class Solution:
    def isPalindrome(self, n):
        rev=0
        num= n
        while n>0:
            last = n%10
            rev = rev*10+last
            n = n//10
        return num ==rev