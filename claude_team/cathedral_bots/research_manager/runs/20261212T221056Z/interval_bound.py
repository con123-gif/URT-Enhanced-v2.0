# Reduced native dipole block, interval arithmetic; proof of reduction in V1 210811Z and D2 215234Z.
import mpmath as mp, sys,pathlib,hashlib, sympy as sp
from math import comb
iv=mp.iv;iv.dps=45;f=iv.mpf;sqrt=iv.sqrt
p=pathlib.Path(sys.argv[1]);assert hashlib.sha256(p.read_bytes()).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
ns={};exec('\n'.join(x for x in p.read_text().split('# The same 64 histories')[0].splitlines() if not x.startswith(('Delta=','eta='))),ns)
phi=(1+sqrt(f(5)))/2;r=iv.pi/iv.e;theta=2*iv.pi/phi**2
s=[2*r*r*(1-iv.cos(2*iv.pi*j/24-theta)) for j in range(24)]
ls=[f(4),f(2),f(4),3-sqrt(f(5)),5-sqrt(f(5))];assert sum(1/(x+3) for x in ls).b<1;assert (4*r*r).b<6
M=iv.matrix([[(ls[i]+5 if i==j else 0)-1 for j in range(5)] for i in range(5)])
b=iv.matrix([sqrt(f(x)/3) for x in (4,8,6,20,12)]);q0=sqrt(f(8)/9);U=iv.matrix([[b[i],q0*int(i==0)] for i in range(5)])
G=iv.matrix([[f(50)/3,4*sqrt(f(6))/9],[4*sqrt(f(6))/9,f(104)/15]]);z=sqrt(G[0,0]*G[1,1]-G[0,1]**2);W=sqrt(G[0,0]+G[1,1]+2*z)*(G+z*iv.eye(2))**-1
n=160;tail=2*(f(7)/8)**(n+1);rad=f([-1,1])*tail;coef=[f(comb(2*k,k))/4**k for k in range(n+1)]
def invsqrt(A):
 B=iv.eye(5)-A/16;H=coef[-1]*iv.eye(5)
 for a in coef[-2::-1]:H=H*B+a*iv.eye(5)
 H=H/4
 return iv.matrix([[H[i,j]+rad for j in range(5)] for i in range(5)])
def raw(t,H,kind):
 X=U.T*H*U
 fun={'inverse':lambda x:1/(x+t),'root':lambda x:sqrt(x+t),'invroot':lambda x:1/sqrt(x+t)}[kind]
 X[1,1]+=f(16)/9*fun(4)+f(8)/3*fun(2)+f(8)/5*fun(6)
 ed=((2+f(8)/5)*fun(6)+f(8)/3*fun(2))/(f(94)/15)
 return W*X*W,ed
C2=iv.zeros(2);ce=f(0);P0=f(0);Q0=f(0);cq=[]
for t in s:
 A=M+t*iv.eye(5);H=invsqrt(A)
 c,ed=raw(t,H,'invroot');C2+=c/24;ce+=ed/24;Q0+=(3*c[1,1]+2*ed)/24
 c,ed=raw(t,A*H,'root');P0+=(3*c[1,1]+2*ed)/24
 c,ed=raw(t,A**-1,'inverse');cq += [c[1,1],ed]
Cov=iv.zeros(8)
for a,b_ in [(0,7),(1,6),(2,5)]:
 for i,j in [(a,a),(a,b_),(b_,a),(b_,b_)]:Cov[i,j]=C2[int(i==b_),int(j==b_)]
Cov[3,3]=Cov[4,4]=ce
xyz=[[0,a,b*phi] for a in (-1,1) for b in (-1,1)]+[[a,b*phi,0] for a in (-1,1) for b in (-1,1)]+[[a*phi,0,b] for a in (-1,1) for b in (-1,1)]
R0=[];norm=sqrt(1+phi**2)
for x,y,z0 in xyz:
 x,y,z0=x/norm,y/norm,z0/norm
 R0.append([x/2,y/2,z0/2,(x*x-y*y)/sqrt(2)/sqrt(f(8)/5),(x*x+y*y-2*z0*z0)/sqrt(6)/sqrt(f(8)/5),sqrt(2)*x*y/sqrt(f(8)/5),sqrt(2)*x*z0/sqrt(f(8)/5),sqrt(2)*y*z0/sqrt(f(8)/5)])
Cc=sp.Matrix(ns['C'].astype(int));Ph=sp.eye(20)-Cc*(Cc.T*Cc).inv()*Cc.T
P=iv.matrix([[f(int(x.p))/int(x.q) for x in Ph.row(i)] for i in range(20)]);R=iv.matrix(ns['C'].astype(int).tolist())*iv.matrix(R0);Z=R*Cov*R.T
v0=12*sum(P[i,j]*Z[i,j]**2 for i in range(20) for j in range(20))
Ommax=sqrt(16+4*r*r)
for label,val in [('tail',tail),('P0',P0),('Q0',Q0),('cq upper',max(x.b for x in cq)),('free vacuum trial',v0),('Omega5 upper',Ommax)]:print(label,val)
assert P0.b<f('12.86') and Q0.b<f('2.07') and all(x.b<f('.313') for x in cq) and v0.b<f('61.07') and Ommax.b<f('4.63')
U=f('61.07'); B=U/48; Pmax=(sqrt(B)+sqrt(B+f('12.86')))**2;Qmax=(sqrt(f('.313')*B)+sqrt(f('.313')*B+f('2.07')))**2
Mmax=4*24*f(4)/5*Qmax; Smin=24*9*(f(6)/5)/(f(2)/5*Pmax)**2;O=f('4.63'); nmin=Smin/(2*O*(O+Mmax/Smin)**2);ntmax=U/28; frac=nmin/ntmax
for name,x in [('Pmax',Pmax),('Qmax',Qmax),('S5 lower',Smin),('M5 upper',Mmax),('N5 lower',nmin),('Ntot upper',ntmax),('fraction lower',frac)]:print(name,x)
assert frac.a>f('0.0000075')
print('PASS conditional literal ground bare-number fraction >7.5 ppm using free vacuum variational upper and certified native matrices')
