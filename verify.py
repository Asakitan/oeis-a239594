"""Recompute the reachable residue states and the GF numerator."""
from itertools import product
R=[(0,0,0,0)]
edges=[]
for p,q,u,v in R:
    neighbors=[]
    for a,b in product(range(4),repeat=2):
        if a in {0,1,(1+p)%4,(1+v)%4} or b in {a,1,(1+q)%4,(1+u)%4}:
            continue
        next_state=((p+a)%4,(q+b)%4,a,b)
        if next_state not in R:
            R.append(next_state)
        neighbors.append(R.index(next_state))
    edges.append(neighbors)
assert edges==[[1,2,3,4],[5],[],[6,7],[],[1,3,4],[8],[],[9],[5]]
ways=[1]+[0]*9
a=[0]
for n in range(1,7):
    new=[0]*10
    for i,adj in enumerate(edges):
        for j in adj:
            new[j]+=ways[i]
    ways=new
    a.append(sum(ways))
p=[u-(a[i-2] if i>=2 else 0)-(a[i-5] if i>=5 else 0) for i,u in enumerate(a)]
assert p==[0,4,3,0,1,1,-1]
if __name__=='__main__':
    print('All ten states and all edges checked; numerator:',p)
