import itertools
n,k=map(int,input().split())
for p in itertools.permutations(range(1,n+1),k):
    print(*p)