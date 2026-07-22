# Left Rotate Array by K Places
# Approaches:
#1. Brute Force: Rotate the array by one place k times. (Time Complexity: O(n*k) and Space Complexity: O(1))
class Solution:
    def rotateArrayByK(self, nums, k):
        n = len(nums)
        k = k % n  # In case k is greater than n
        for _ in range(k):
            first = nums[0]
            for i in range(n - 1):
                nums[i] = nums[i + 1]
            nums[-1] = first
        print(nums)
#2. Better: Use an temporary array to store the elements then shift n-k elements of given array to the front. (Time Complexity: O(n) and Space Complexity: O(k))
class Solution:
    def rotateArrayByK(self, nums, k):
        n = len(nums)
        k = k % n  # In case k is greater than n
        temp = nums[:k]  # Store first k elements in a temporary array
        for i in range(n - k):
            nums[i] = nums[i + k]  # Shift the remaining elements to the front
        for i in range(k):
            nums[n - k + i] = temp[i]  # Place the stored elements at the end
        print(nums)
#3.optimal: Reverse the array in three steps. (Time Complexity: O(n) and Space Complexity: O(1))
class Solution:
    def reverse(self, nums, start, end):
        while start < end:
            nums[start], nums[end] = nums[end], nums[start]
            start += 1
            end -= 1

    def rotateArrayByK(self, nums, k):
        n = len(nums)
        k = k % n  # In case k is greater than n
        self.reverse(nums, 0, k - 1)  # Reverse first k elements
        self.reverse(nums, k, n - 1)  # Reverse the remaining elements
        self.reverse(nums, 0, n - 1)  # Reverse the entire array
        print(nums)
#my code
# time complexity: O(n)
# space complexity: O(k)
class Solution:
    def rotateArray(self, nums, k: int) -> None:
        k=k % len(nums)
        if k == 0:
            return
        first = nums[:k]
        for i in range(len(nums)-k):
            nums[i]=nums[i+k]
        nums[-k:]=first