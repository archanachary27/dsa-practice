# Count Frequencies of Array Elements
# Time Complexity: O(n)
# Space Complexity: O(k) where k is the number of unique elements in the array
class Solution:
    def countFrequencies(self, nums):
        
        freq={}
        for i in nums:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        result =[[key,value] for key, value in freq.items()]
        return result