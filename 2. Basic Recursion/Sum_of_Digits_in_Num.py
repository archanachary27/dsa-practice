# Sum of Digits in a Number using Recursion
# time complexity: O(log n)
# space complexity: O(log log n) due to recursion depth is equal to the number of times the digit sum can be calculated, which is logarithmic in the number of digits in the number.
class Solution:
    def addition(self,num):
        if num <10:
            return num
        dsum=0
        while num>0:
            dsum+=num%10
            num//=10
        return self.addition(dsum)
    def addDigits(self, num):
        return self.addition(num)