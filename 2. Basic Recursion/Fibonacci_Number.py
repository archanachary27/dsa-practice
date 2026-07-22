# Fibonacci Number using Recursion
# time complexity: O(2^n)
# space complexity: O(n) due to recursion stack
class Solution:
    def fib(self, n):
        if n<=1:
            return n
        return self.fib(n-1)+self.fib(n-2)