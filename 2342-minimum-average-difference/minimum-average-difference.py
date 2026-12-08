class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        pre = [0]*n
        pre[0] = nums[0]

        for i in range(1,n):
            pre[i] = pre[i-1]+nums[i]

        suff = [0]*n
        suff[0] = 0
        
        for i in range(n-2,-1,-1):
            suff[i] = suff[i+1]+nums[i+1]

        min_diff = float('inf')
        min_index = -1

        for i in range(n):

            left_avg = pre[i] // (i+1)
            right_avg = suff[i] // (n-i-1) if i < n - 1 else 0
            diff = abs(left_avg - right_avg)

            if min_diff > diff:
                min_diff = diff
                min_index = i
        
        return min_index

        

            