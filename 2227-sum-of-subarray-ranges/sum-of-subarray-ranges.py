class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0

        for i in range(n):
            lo = hi = nums[i]
            for j in range(i+1,n):
                lo = min(lo,nums[j])
                hi = max(hi,nums[j])
                ans += hi-lo

        return ans