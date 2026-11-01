import itertools
n,r=map(int,input().split())
fixed={}
for _ in range(r):
    u,v=map(int,input().split())
    fixed[u]=v
if len(set(fixed.values()))!=len(fixed):
    print(0)
else:
    found=False
    for p in itertools.permutations(range(1,n+1)):
        if all(p[u]==v for u,v in fixed.items()):
            print(*p)
            found=True
            break
    if not found:
        print(0)