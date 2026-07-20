# Problem: Find GCD of Two Numbers
# Time Complexity: O(log(min(n1,n2)))
# Space Complexity: O(1)
class Solution:
    def GCD(self, n1, n2):
        while n1>0 and n2>0:
            if n1>n2:
                n1=n1%n2
            else:
                n2=n2%n1
        if n1 ==0:
            return n2
        return n1
    def LCM(self,n1,n2):
        gcd =self.GCD(n1,n2)
        lcm=(n1*n2)//gcd
        return lcm
            