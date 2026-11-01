n=int(input())
s=set()
for b in range(n):
    for a in range(b):
        f=(a+1)/(b+1)
        s.add(f)

print((len(s))+1+1 if n>0 else 0)