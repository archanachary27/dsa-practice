# Factorial of a Number using Recursion
# Time Complexity: O(N)
# Space Complexity: O(N) due to the depth of recursive stack
#solution 1:
class Solution:
    def helper(self, N):
        if N == 0:
            return 1
        return N * self.helper(N - 1)
    def factorial(self, N):
        return self.helper(N)

#solution 2:
class Solution:
    def FindFactorial(self, N):
        if N == 0:
            return fact
        fact*=N
        return self.FindFactorial(N-1,fact)
    def factorial(self, N):
        fact=1
        return self.FindFactorial(N, fact)