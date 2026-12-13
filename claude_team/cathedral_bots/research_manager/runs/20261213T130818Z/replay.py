# Python3, SymPy, NumPy, NetworkX; no rail, measured data or fitted inputs.
from itertools import combinations, product
from collections import Counter
import sympy as s
import networkx as nx
import numpy as np
from scipy.linalg import expm
p=(1+s.sqrt(5))/2
v=[s.Matrix(z) for a,b in product((-1,1),repeat=2) for z in [(0,a,b*p),(b*p,0,a),(a,b*p,0)]]
e={ij for ij in combinations(range(12),2) if s.simplify((v[ij[0]]-v[ij[1]]).dot(v[ij[0]]-v[ij[1]]))==4}
f=[x for x in combinations(range(12),3) if all(t in e for t in combinations(x,2))];assert len(f)==20
C=s.Matrix(20,12,lambda i,j:int(j in f[i]));A=s.Matrix(20,20,lambda i,j:int(len(set(f[i])&set(f[j]))==2));L=3*s.eye(20)-A
Ph=s.eye(20)-C*(C.T*C).inv()*C.T;P3=Ph*(5*s.eye(20)-L)/2;P5=Ph*(L-3*s.eye(20))/2
neg=[next(j for j,w in enumerate(v) if w==-z) for z in v];af=[f.index(tuple(sorted(neg[i] for i in x))) for x in f];pairs=[(i,j) for i,j in enumerate(af) if i<j];ix=[i for i,j in pairs]
G3=2*P3.extract(ix,ix);G5=2*P5.extract(ix,ix)
stars=[I for I in combinations(range(10),4) if all(G3[i,j]!=0 for i,j in combinations(I,2))];E=[tuple(a for a,I in enumerate(stars) if i in I) for i in range(10)]
assert len(stars)==5 and sorted(E)==list(combinations(range(5),2))
B=s.zeros(5,10);N=s.zeros(5,10)
for i,(a,b) in enumerate(E):B[a,i]=1;B[b,i]=-1;N[a,i]=N[b,i]=1
D=next(s.diag(1,*t) for t in product((-1,1),repeat=9) if s.diag(1,*t)*B.T*B*s.diag(1,*t)==5*G3);P=s.eye(5)-s.ones(5)/5
assert G5==N.T*P*N/3
Fm=s.zeros(20,10);Fp=s.zeros(20,10)
for i,(j,k) in enumerate(pairs):Fm[j,i]=1/s.sqrt(2);Fm[k,i]=-1/s.sqrt(2);Fp[j,i]=Fp[k,i]=1/s.sqrt(2)
T3=Fm*D*B.T/s.sqrt(5);T5=Fp*N.T*P/s.sqrt(3)
assert T3*T3.T==P3 and T5*T5.T==P5 and T3.T*T3==P and T5.T*T5==P
F=[sum((v[i] for i in x),s.zeros(3,1)) for x in f];r2=s.simplify(F[0].dot(F[0]));W=s.zeros(20)
for I in stars:
    choices=[t for t in product((-1,1),repeat=4) if all(s.simplify(t[a]*t[b]*F[ix[I[a]]].dot(F[ix[I[b]]])+r2/3)==0 for a,b in combinations(range(4),2))];assert len(choices)==2
for i,j in combinations(range(20),2):
    shared=set(f[i])&set(f[j])
    if len(shared)==1:W[i,j]=s.sign(s.simplify(v[next(iter(shared))].dot(F[i].cross(F[j]))));W[j,i]=-W[i,j]
assert W*W==-15*Ph and s.simplify(T5.T*W*T3/s.sqrt(15))==-P
cnt=Counter();rob=Counter()
for k in range(11):
    for I in combinations(range(10),k):
        g=nx.Graph();g.add_nodes_from(range(5));g.add_edges_from(E[i] for i in I)
        rr=B[:,I].rank()==4 and (P*N[:,I]).rank()==4;assert rr==nx.is_connected(g)
        if rr:cnt[k]+=1;rob[k]+=int(not list(nx.bridges(g)))
print('both channels recoverable',dict(cnt),'robust',dict(rob))
vp=[(i,j) for i,j in enumerate(neg) if i<j];words=[{t[(h>>i)&1] for i,t in enumerate(vp)} for h in range(64)]
M=s.Matrix(64,20,lambda i,j:int(set(f[j])<=words[i]));U=M*Ph/s.sqrt(2);Q=U*U.T;V=M*W*M.T/2
H=15*s.eye(64)
for h in range(64):
    for i,j in combinations(range(6),2):H[h,h^(1<<i)^(1<<j)]=-1
assert U.T*U==Ph and H*U*P3==18*U*P3 and H*U*P5==16*U*P5
S=s.Matrix(64,64,lambda i,j:2*V[i,j] if (int(i)^int(j)).bit_count()==2 else 0)
assert set(S)=={-1,0,1} and S.T==-S and S*Q==Q*S==V and S**3==-15*S
assert S*s.ones(64,1)==s.zeros(64,1)
comm=lambda a,b:a*b-b*a
assert comm(H,comm(H,S))==4*S and comm(L,comm(L,W))==4*W
print('S rank',S.rank(),'nonzeros',sum(int(x!=0) for x in S),'row degree census',Counter(sum(int(x!=0) for x in S[i,:]) for i in range(64)))
print('S charpoly',s.factor(S.charpoly().as_expr()))
for label,K in [('Hermitian',H+s.I*S),('Markov',-H+S)]:print(label,s.factor(K.charpoly().as_expr()))
D0=s.Matrix.vstack(*[z.T for z in v]);Dp=s.simplify(D0*(D0.T*D0).inv()*D0.T);J=s.Matrix(12,12,lambda i,j:int(neg[i]==j));Qp=(s.eye(12)+J)/2-s.ones(12)/12
X=s.simplify(C*Dp*C.T);Y=C*Qp*C.T;had=lambda a,b:a.multiply_elementwise(b)
assert s.simplify(4*P3*had(X,Y)*P3-(6+12*s.sqrt(5)/5)*P3)==s.zeros(20) and P5*had(Y,Y)*P5==P5
print('exact source frames PASS; exchange commutator cancellation PASS')
for k in (0.,.25,.5,.9,1.):
    g=np.array(-H+k*S,float);p0=np.eye(64)+g/15;assert p0.min()>=-1e-14
    gr=nx.DiGraph();gr.add_nodes_from(range(64));gr.add_edges_from(zip(*np.where(p0>0)));assert sorted(map(len,nx.strongly_connected_components(gr)))==[32,32]
    a=np.array(S,int);flow=np.maximum(g,0)/64;plus=flow[a==1].sum();minus=flow[a==-1].sum();assert abs(plus-15/8*(1+k))<1e-12 and abs(minus-15/8*(1-k))<1e-12
    print('stationary k,plus,minus',k,plus,minus)
