n=int(input())
A=list(map(int,input().split()))
B=list(map(int,input().split()))
giao=[i+1 for i in range(n) if A[i]==1 and B[i]==1]
print(len(giao))
if giao:
    print(*giao)