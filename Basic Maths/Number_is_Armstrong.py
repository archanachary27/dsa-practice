# Problem: Check if a Number is an Armstrong Number
# Time Complexity: O(log10(n))      
# Space Complexity: O(1)
class Solution:
    def isArmstrong(self, n):
        sum = 0
        l= len(str(abs(n)))
        cube = 0
        num=n
        while n>0:
            last = n%10
            cube =last**l+cube
            n=n//10
        return num ==cube
            
            

            
