N,l,u=map(int,input().split())
A=max(0,l)
B=min(u,N)
ans=0
for x0 in range(A,B+1):
    remaining=N-x0
    if remaining>=0:
        ans+=remaining+1
print(ans)