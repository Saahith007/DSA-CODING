class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        n = len(coins)
    
        dp = [[0] * (amount + 1) for _ in range(n + 1)]

        for i in range(n + 1):
            dp[i][0] = 1

        for i in range(1,n+1):
            for am in range(1,amount+1):
                not_pick = dp[i-1][am]

                pick = 0

                if coins[i-1] <= am:
                    pick = dp[i][am-coins[i-1]]

        
                dp[i][am] = pick + not_pick

        return dp[n][amount]

