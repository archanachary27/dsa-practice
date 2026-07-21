# Print 1 to N using Recursion
# Time Complexity: O(N)
# Space Complexity: O(N) due to the depth of recursive stack
class Solution:
    def helper(self, N):
        if N == 0:
            return
        self.helper(N - 1)
        print(N)
    def printNumbers(self, N):
        self.helper(N)