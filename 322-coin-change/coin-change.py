class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        n = len(coins) 
        
        dp = [[float('inf')]*(amount+1) for _ in range(n)]

        for t in range(amount + 1):
            if t % coins[0] == 0:
                dp[0][t] = t // coins[0]


        for idx in range(1,n):
            for am in range(amount+1):
                not_take = dp[idx-1][am]

                take = float('inf')

                if coins[idx] <= am:
                    take = 1+ dp[idx][am-coins[idx]]

                dp[idx][am] = min(take,not_take)

        ans = dp[n-1][amount] 
        return -1 if ans == float('inf') else ans 
