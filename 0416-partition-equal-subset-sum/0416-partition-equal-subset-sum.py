class Solution:
    def canPartition(self, v: list[int]) -> bool:
        s=sum(v)
        n=len(v)
        if s%2:
            return False
        t=s//2
        dp=[[False]*(t+1) for _ in range(n+1)]
        for i in range(n+1):
            dp[i][0]=True
        for i in range(1,n+1):
            for j in range(1,t+1):
                dp[i][j]=dp[i-1][j]
                if v[i-1]<=j:
                    dp[i][j]|=dp[i-1][j-v[i-1]]
        return dp[n][t]

