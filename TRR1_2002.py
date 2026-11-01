import math
a,b,k,m=map(int,input().split())
def count(n):
    x=math.floor(n/k)
    y=math.floor(n/m)
    z=math.floor(n/math.lcm(k,m))
    return x+y-z
print(count(b)-count(a-1))