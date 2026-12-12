n,s=map(int,input().split())
t=1
if s<=n:
    for i in range(1,s+1):
        t=t*(n-i+1)//i
print(t)

