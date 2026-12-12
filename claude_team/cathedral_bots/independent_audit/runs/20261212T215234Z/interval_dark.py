# Rigorous interval bounds for critical dark-cone quadratic at inherited uniform twist.
import mpmath as mp, sys,pathlib,hashlib, numpy as np, sympy as sp
from math import comb
iv=mp.iv; iv.dps=45
f=iv.mpf; sqrt=iv.sqrt
p=pathlib.Path(sys.argv[1]);assert hashlib.sha256(p.read_bytes()).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
ns={};exec('\n'.join(x for x in p.read_text().split('# D6 -> H3 signed conjugate rates')[0].splitlines() if not x.startswith(('Delta=','eta=','r=','theta='))),ns)
phi=(1+sqrt(f(5)))/2; r=iv.pi/iv.e; theta=2*iv.pi/phi**2
s=[2*r*r*(1-iv.cos(2*iv.pi*j/24-theta)) for j in range(24)]; assert all(s[9].b<x.a for j,x in enumerate(s) if j!=9)
ls=[f(4),f(2),f(4),3-sqrt(f(5)),5-sqrt(f(5))]; assert sum(1/(x+3) for x in ls).b<1
M=iv.matrix([[ (ls[i]+5 if i==j else 0)-1 for j in range(5)] for i in range(5)])
b=iv.matrix([sqrt(f(x)/3) for x in (4,8,6,20,12)]); q0=sqrt(f(8)/9); e0=iv.matrix([1,0,0,0,0]); U=iv.matrix([[b[i],q0*e0[i]] for i in range(5)])
G=iv.matrix([[f(50)/3,4*sqrt(f(6))/9],[4*sqrt(f(6))/9,f(104)/15]]); z=sqrt(G[0,0]*G[1,1]-G[0,1]**2); W=sqrt(G[0,0]+G[1,1]+2*z)*(G+z*iv.eye(2))**-1
# 2 < M+s < 16, B=1-(M+s)/16 has norm <=7/8. Coefficients <=1.
assert (4*r*r).b<6
n=160; tail=2*(f(7)/8)**(n+1); rad=f([-1,1])*tail
coef=[f(comb(2*k,k))/4**k for k in range(n+1)]
def invsqrt(A):
 B=iv.eye(5)-A/16; H=coef[-1]*iv.eye(5)
 for a in coef[-2::-1]: H=H*B+a*iv.eye(5)
 H=H/4
 return iv.matrix([[H[i,j]+rad for j in range(5)] for i in range(5)])
def raw(t,root):
 A=M+t*iv.eye(5); H=invsqrt(A) if root else A**-1
 X=U.T*H*U; fun=(lambda x:1/sqrt(x+t)) if root else (lambda x:1/(x+t))
 X[1,1]+=f(16)/9*fun(4)+f(8)/3*fun(2)+f(8)/5*fun(6)
 ed=((2+f(8)/5)*fun(6)+f(8)/3*fun(2))/(f(94)/15)
 return W*X*W,ed
A,ad=raw(s[9],False); Q=A**-1/2; qe=1/(2*ad)
C2=iv.zeros(2); ce=f(0)
for t in s:
 c,ed=raw(t,True); C2+=c/24; ce+=ed/24
Cov=iv.zeros(8); pairs=[(0,7),(1,6),(2,5)]
for a,b_ in pairs:
 for i,j in [(a,a),(a,b_),(b_,a),(b_,b_)]: Cov[i,j]=C2[int(i==b_),int(j==b_)]
Cov[3,3]=Cov[4,4]=ce
xyz=[[0,a,b*phi] for a in (-1,1) for b in (-1,1)]+[[a,b*phi,0] for a in (-1,1) for b in (-1,1)]+[[a*phi,0,b] for a in (-1,1) for b in (-1,1)]
R0=[]; norm=sqrt(1+phi**2)
for x,y,z0 in xyz:
 x,y,z0=x/norm,y/norm,z0/norm
 R0.append([x/2,y/2,z0/2,(x*x-y*y)/sqrt(2)/(sqrt(f(8)/5)),(x*x+y*y-2*z0*z0)/sqrt(6)/sqrt(f(8)/5),sqrt(2)*x*y/sqrt(f(8)/5),sqrt(2)*x*z0/sqrt(f(8)/5),sqrt(2)*y*z0/sqrt(f(8)/5)])
Cc=sp.Matrix(ns['C'].astype(int)); Ph=sp.eye(20)-Cc*(Cc.T*Cc).inv()*Cc.T
P=iv.matrix([[f(int(x.p))/int(x.q) for x in Ph.row(i)] for i in range(20)])
Cmat=iv.matrix(ns['C'].astype(int).tolist()); R=Cmat*iv.matrix(R0)
for i in range(20):
 for j in range(8): assert abs(float(R[i,j].mid)-(ns['C']@ns['Iico'])[i,j])<1e-12
Z=R*Cov*R.T; H=iv.matrix([[P[i,j]*Z[i,j] for j in range(20)] for i in range(20)]); S=R.T*H*R
Tcrit=Q[0,0]/S[0,0]; cross=Q[0,1]-Tcrit*S[0,7]; gap_e=qe-Tcrit*S[3,3]; gap_t=Q[1,1]-Tcrit*S[7,7]
for label,v in [('series tail',tail),('Qdd',Q[0,0]),('Sdd',S[0,0]),('critical',Tcrit),('critical cross',cross),('critical gap diag quad',gap_e),('critical gap offdiag quad',gap_t)]:print(label,v)
assert Tcrit.a>f('.77186') and Tcrit.b<f('.77188'); assert cross.b<f('-.0406') and gap_e.a>f('.54') and gap_t.a>f('.52')
print('PASS interval proof of ordering threshold and nonzero critical cross')
