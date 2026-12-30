class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        n = len(nums)
        total = sum(nums) 
        target = total // 2


        if total % 2 != 0:
            return False
        
        dp = [[False]*(target+1) for _ in range(n)]

        if target == 0:
            return 0
        if nums[0] <= target:
            dp[0][nums[0]] = True

        for i in range(n):
            dp[i][0] = True
        
        for i in range(1,n):
            for j in range(1,target+1):

                nottake = dp[i-1][j]

                take = False

                if j >= nums[i]: 
                    take = dp[i-1][j- nums[i]]   

                dp[i][j] = nottake or take 

        return dp[n-1][target]




