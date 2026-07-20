# Problem: Count Odd Digits in a Number
# Time Complexity: O(log10(n))
# Space Complexity: O(1)
class Solution:
    def countOddDigit(self, n):
        cnt= 0
        while n>0:
            r = n%10
            if r%2 != 0:
                cnt+=1
            n=n//10
        return cnt
           