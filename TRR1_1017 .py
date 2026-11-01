n=int(input())
a=input().split()
b=input().split()

result=[]
for i in range(n):
    if a[i]=='1' or b[i]=='1':
        result.append('1')
print(len(result))
for i in result:
    print(i,end=' ')#k them end thi no xuong dong