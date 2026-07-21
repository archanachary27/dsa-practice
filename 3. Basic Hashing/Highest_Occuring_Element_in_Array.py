# Highest Occurring Element in Array
# Time Complexity: O(n)
# Space Complexity: O(n) 
class Solution:
    def mostFrequentElement(self, nums):
        mpp={}
        
        for i in nums:
            if i in mpp:
                mpp[i]+=1
            else:
                mpp[i]=1
        mx=0
        ele=0
        for i in mpp:
            if mpp[i]>mx:

                mx=mpp[i]
                ele =i
            elif mpp[i]==mx:
                ele= min(ele,i)
        return ele
