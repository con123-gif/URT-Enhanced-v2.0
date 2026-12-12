import sympy as s
from itertools import product
from collections import defaultdict
n=3; m=2; w=list(map(s.Integer,[2,2,3])); O=list(map(s.Integer,[4,5]))
B=[s.Matrix([[1,2,0],[2,-1,1],[0,1,1]]),s.Matrix([[2,0,1],[0,1,2],[1,2,-1]])]
# index order a,b,c,d; all real coefficients in diagnostic model
N=2*n+2*m; vac=(0,)*N
freq=w+w+O+O
one=lambda i:tuple(int(k==i) for k in range(N))
def add(out,other,k=1):
    for v,c in other.items():out[v]+=k*c
    return out
def coord(st,i,j,dag=False):
    # coordinate (annihilator at i, opposite creation at j)/sqrt(freq)
    if dag:i,j=j,i
    out=defaultdict(lambda:s.S.Zero)
    for v,c in st.items():
        if v[i]:
            z=list(v);z[i]-=1;out[tuple(z)]+=c*s.sqrt(v[i]/freq[i])
        z=list(v);z[j]+=1;out[tuple(z)]+=c*s.sqrt((v[j]+1)/freq[j])
    return out
def h(st,k,dag=False):
    out=defaultdict(lambda:s.S.Zero)
    for i,j in product(range(n),repeat=2):
        if B[k][i,j]:add(out,coord(coord(st,j,n+j,dag),i,n+i,dag),B[k][i,j])
    return out
def cubic(v):
    st={v:s.S.One};out=defaultdict(lambda:s.S.Zero)
    for k in range(m):
        add(out,coord(h(st,k),2*n+k,2*n+m+k,True),-s.S.Half)
        add(out,coord(h(st,k,True),2*n+k,2*n+m+k),-s.S.Half)
    return {v:s.simplify(c) for v,c in out.items() if c!=0}
def energy(v):return sum(x*y for x,y in zip(freq,v))
def second(a,b,filt=lambda v:True):
    A=cubic(a);C=cubic(b);Ea,Eb=energy(a),energy(b)
    return s.simplify(sum(A[v]*C[v]*(1/(Ea-energy(v))+1/(Eb-energy(v)))/2 for v in A.keys()&C.keys() if filt(v)))
def contact(a,b):
    return s.simplify(sum(sum(A[v]*C[v] for v in A.keys()&C.keys())/4 for k in range(m) for A,C in [(h({a:s.S.One},k),h({b:s.S.One},k))]))
V0=second(vac,vac);Q0=contact(vac,vac)
# Independent direct ladder versus proposed formulas, including offdiagonal on a degenerate ordinary block.
for i,l in product(range(2),repeat=2):
    a,b=one(i),one(l); delta=int(i==l)
    A=contact(a,b)-delta*Q0; C=second(a,b)-delta*V0
    predA=sum(B[k][i,j]*B[k][l,j]/(w[i]*w[j]) for j in range(n) for k in range(m))
    predB=-sum(B[k][i,j]*B[k][l,j]/(w[i]*w[j]*O[k])*(1/(O[k]+w[j]-w[i])+1/(O[k]+w[j]+w[i])) for j in range(n) for k in range(m))
    assert s.simplify(A-predA)==s.simplify(C-predB)==0
    print('ordinary',i,l,'contact',A,'cubic',C,'sum',s.simplify(A+C))
# Parent counterrotating part. Only positive-parent vacuum creation is included in filter.
def parent_virtual(v):return sum(v[2*n:2*n+m])==2 and sum(v[n:2*n])==2
def direct_pair(v):return sum(v[:n])==2 and sum(v[2*n:])==0 and sum(v[n:2*n])==0
for k,l in product(range(m),repeat=2):
    a,b=one(2*n+k),one(2*n+l)
    V=second(a,b,parent_virtual)-int(k==l)*V0/2
    # ordered pair sums give F_s F_t = 2 sum_ij B_sij B_tij/(w_i w_j)
    pred=-sum(B[k][i,j]*B[l][i,j]/(4*s.sqrt(O[k]*O[l])*w[i]*w[j])*(1/(O[k]+w[i]+w[j])+1/(O[l]+w[i]+w[j])) for i,j in product(range(n),repeat=2))
    assert s.simplify(V-pred)==0
    print('parent',k,l,'counterrotating',V)
print('vacuum cubic',V0,'vacuum contact',Q0)
