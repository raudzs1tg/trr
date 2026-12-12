n,k=map(int,input().split())
dp=[0]*(n+1)
if 2<=k<=n:
    for i in range(n+1):
        if i<k:
            dp[i]=2**i
        else:
            dp[i]=sum(dp[i-k:i])
print(2**n-dp[n])
