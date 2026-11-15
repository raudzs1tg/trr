def solve():
    n,k=map(int,input().split())
    dp=[0]*(n+1)
    dp[0]=1
    for i in range(1,n+1):
        if i<k:
            dp[i]=2**i
        else:
            dp[i]=sum(dp[i-k:i])
    print(dp[n])

if __name__=="__main__":
    solve()