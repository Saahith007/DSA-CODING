class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        prefix = [1]*n
        suffix = [1]*n

        for i in range(1,n):
            if nums[i] >= nums[i-1]:
                prefix[i] = prefix[i-1] + 1
        
        for i in range(n-2,-1,-1):
            if nums[i] <= nums[i+1]:
                suffix[i] = suffix[i+1] + 1

        ans = min(max(prefix)+1,n)

        for i in range(1,n-1):
            if nums[i-1] <= nums[i+1]:
                ans = max(ans,prefix[i-1]+1+suffix[i+1])

        return ans


            
