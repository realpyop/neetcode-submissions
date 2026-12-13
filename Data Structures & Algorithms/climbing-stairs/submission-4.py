class Solution:
    def climbStairs(self, n: int) -> int:
        # Bottom-up DP
        if n <= 2:
            return n
        
        # Only need last 2 stairs from nth to calculate the rest
        dp = [1,2]
        for i in range(3, n+1):
            temp = dp[1]
            dp[1] = dp[0] + dp[1]
            dp[0] = temp

        return dp[1]