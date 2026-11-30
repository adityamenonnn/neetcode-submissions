class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = -float('inf') 
        curMin, curMax = 1,1
        for i in nums:
            temp = curMax * i 
            curMax = max(temp,i*curMin,i)
            curMin = min(temp,curMin*i,i)
            res = max(curMax,res)
        return res
