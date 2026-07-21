# Print First N Numbers using Recursion
# Time Complexity: O(N)
# Space Complexity: O(N) due to the depth of recursive stack
#Approches:Solution 1: Using a helper function with an additional parameter to keep track of the current number being printed.
        # Solution 2: Using a helper function that prints the current number and then recursively calls itself with the next number until it reaches N.
#solution 1:
class Solution:
    def helper(self,N,add):
        if N==0:
            return add
        add+=N
        return self.helper(N-1,add)
    def printNumbers(self, N):
        add=0
        return self.helper(N,add)
    

#solution 2:
class Solution:
    def helper(self, N, current):
        if current > N:
            return
        print(current)
        self.helper(N, current + 1)
    def printNumbers(self, N):
        self.helper(N, 1)