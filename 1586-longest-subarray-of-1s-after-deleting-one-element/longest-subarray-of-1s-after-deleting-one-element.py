class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        prefix = [0]*(n+1)
        suffix = [0]*(n+1)
        
        for i in range(n):
            if nums[i] == 1:
                prefix[i+1] = prefix[i]+1
            

        for i in range(n-1,-1,-1):
            if nums[i] == 1:
                suffix[i] = suffix[i+1]+1
            
        res = 0
        for i in range(n):
            if nums[i] == 0:
                res = max(res,prefix[i] + suffix[i+1])

        if nums.count(0) == 0:
            return n - 1

        return res

        


                



