import sys
def solve():
    data=sys.stdin.read().split()
    if not data:
        return
    n=int(data[0])
    c=[]
    idx=1
    for _ in range(n):
        c.append([int(x) for x in data[idx:idx+n]])
        idx+=n
    INF=float('inf')
    dp=[INF]*(1<<n)
    dp[(1<<n)-1]=0
    masks_by_worker=[[] for _ in range(n)]
    for mask in range(1<<n):
        w=mask.bit_count() if hasattr(int, 'bit_count') else bin(mask).count('1')
        if w<n:
            masks_by_worker[w].append(mask)
    for worker in range(n-1,-1,-1):
        row=c[worker]
        for mask in masks_by_worker[worker]:
            best=INF
            free=((1<<n)-1)^mask
            while free:
                lowbit=free&-free
                job=lowbit.bit_length()-1
                cost=row[job]+dp[mask|lowbit]
                if cost<best:
                    best=cost
                free^=lowbit
            dp[mask]=best
    min_total_cost=dp[0]
    xopt=[]
    curr_mask=0
    for worker in range(n):
        row=c[worker]
        for job in range(n):
            if not (curr_mask & (1<<job)):
                if row[job]+dp[curr_mask|(1<<job)]==dp[curr_mask]:
                    xopt.append(job+1)
                    curr_mask|=(1<<job)
                    break
    print(min_total_cost)
    print(*(xopt))
if __name__=="__main__":
    solve()