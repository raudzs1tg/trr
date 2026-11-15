from itertools import permutations
import sys
def solve():
    data=sys.stdin.read().split()
    if len(data)<2:
        return
    n=int(data[0])
    k=int(data[1])
    fixed_pos={}
    used_val={}
    possible=True
    idx=2
    for _ in range(k):
        if idx+1>=len(data):
            possible=False
            break
        u=int(data[idx])
        v=int(data[idx+1])
        idx+=2
        if not (1<=u<=n and 1<=v<=n):
            possible=False
        if u in fixed_pos and fixed_pos[u]!=v:
            possible=False
        if v in used_val and used_val[v]!=u:
            possible=False
        fixed_pos[u]=v
        used_val[v]=u
    if not possible:
        sys.stdout.write("0\n")
        return
    free_positions=[i for i in range(1,n+1) if i not in fixed_pos]
    free_values=[str(val) for val in range(1,n+1) if val not in used_val]
    if len(free_positions)!=len(free_values):
        sys.stdout.write("0\n")
        return
    ans=[str(fixed_pos.get(i,0)) for i in range(1,n+1)]
    write=sys.stdout.write
    buffer=[]
    for p in permutations(free_values):
        for pos, val in zip(free_positions, p):
            ans[pos-1]=val
        buffer.append(' '.join(ans))
        if len(buffer)>=1000:
            write('\n'.join(buffer)+'\n')
            buffer.clear()
    if buffer:
        write('\n'.join(buffer)+'\n')
if __name__=="__main__":
    solve()