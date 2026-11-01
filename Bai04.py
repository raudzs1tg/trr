def solve():
    line1=input().split()
    if not line1:
        return
    n=int(line1[0])
    k=int(line1[1])
    t=int(line1[2])
    a=list(map(int,input().split()))
    for _ in range(t):
        print(*(a))
        i=k-1
        while i>0 and a[i]==n-k+i+1:
            i-=1
        if i<0:
            break
        a[i]+=1
        for j in range(i+1,k):
            a[j]=a[j-1]+1
if __name__=="__main__":
    solve()