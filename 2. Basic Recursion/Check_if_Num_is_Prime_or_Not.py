# Check if a Number is Prime using Recursion
# time complexity: O(sqrt(n))
# space complexity: O(sqrt(n)) due to recursion stack
class Solution:
    def isPrime(self,num,i):
        if i*i>num:
            return True
        if num%i==0:
            return False 
        return self.isPrime(num,i+1)
        
    def checkPrime(self, num):
        if num<=1:
            return False
        return self.isPrime(num,2)