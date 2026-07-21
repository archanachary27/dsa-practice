# Print N to 1 using Recursion
# Time Complexity: O(N)
# Space Complexity: O(N) due to the depth of recursive stack
class Solution:
    def helper(self, N):
        if N == 0:
            return
        print(N)
        self.helper(N - 1)
    def printNumbers(self, N):
        self.helper(N)