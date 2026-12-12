import numpy as np
from scipy.linalg import eigh
from pathlib import Path
import sys
src=Path(sys.argv[1]).read_text().split('# The same 64 histories')[0]
exec('\n'.join(l for l in src.splitlines() if not l.startswith(('Delta=','eta='))))
vi=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in geom.values()])
K=(D@D+Cbridge)[np.ix_(vi,vi)]
lam,U=eigh(K); keep=lam>1e-9; lam=lam[keep]; U=U[:,keep]
R=C@Iico; L=R@Eglobal.T@U
Q=np.column_stack([eigh(P)[1][:,-4:] for P in (P3,P5)])
T=np.einsum('fa,fi,fj->aij',Q,L,L)
k=2*np.pi*np.arange(N)/N
w=np.sqrt(lam[None,:]+2*r*r*(1-np.cos(k[:,None]-theta)))
cs=np.mean(1/w,axis=0)
Cov=(Eglobal.T@U*cs)@(U.T@Eglobal)
Ts=np.einsum('fa,fi,fj->aij',Q,R,R)
S=np.einsum('aij,alk,jk->il',Ts,Ts,Cov)
S0=np.einsum('aij,alj,j->il',T,T,cs)
assert np.max(abs(S0-U.T@Eglobal@S@Eglobal.T@U))<1e-12
v0=N/2*np.einsum('aij,aij,i,j',T,T,cs,cs)
print('v0',v0,'S source eig',np.linalg.eigvalsh(S))
for m in range(N):
 s=2*r*r*(1-np.cos(k[m]-theta))
 A=(Eglobal.T@U/(lam+s))@(U.T@Eglobal)
 H=.5*np.linalg.inv(A)-S
 dark=np.eye(8)[:,:3]; Hd=dark.T@H@dark
 gcrit=np.sqrt(eigh(.5*np.linalg.inv(A)[:3,:3],S[:3,:3],eigvals_only=True)[0])
 print(m,'s',round(s,10),'all',np.linalg.eigvalsh(H)[0],'dipole',np.linalg.eigvalsh(Hd)[0],'gcrit',gcrit)
 assert np.max(abs(np.einsum('aij,i,j->a',Ts,dark[:,0],dark[:,0])))<1e-12
EK=Eglobal.T@K@Eglobal
print('EK',EK)
a,V=eigh(EK+2*r*r*np.eye(8)); Cj=(V/np.sqrt(a))@V.T
Sj=np.einsum('aij,alk,jk->il',Ts,Ts,Cj)
print('Cj eigen',np.linalg.eigvalsh(Cj),'Sjj',Sj[0,0], 'gap',S[0,0]-Sj[0,0])
m=np.argmin(2*r*r*(1-np.cos(k-theta)));s=2*r*r*(1-np.cos(k[m]-theta));A=(Eglobal.T@U/(lam+s))@(U.T@Eglobal)
print('trial energy using minimizer', .5*np.linalg.inv(A)[0,0], 'simple E trial', .5*(EK[0,0]+s),'S',S[0,0]); print('T squared row',np.sum(Ts[:,0,:]**2),'Cj min bound', np.linalg.eigvalsh(Cj)[0]*np.sum(Ts[:,0,:]**2))
print('eig test independent source compression',np.min(np.linalg.eigvalsh(Cov-Cj)))
sig2=1/128
row2=np.sum(Ts[:,0,:]**2)
quad=.5*(EK[0,0]+s)
coef_normal=N*(quad-S[0,0]+sig2*row2)
coef_literal=N*(quad+sig2*row2)
print('trial winding',m,'Gaussian variance',sig2,'exact displacement quadratic coefficients literal/normal',coef_literal,coef_normal)
for amp in (1,2,4,8,16,32):
 print('amplitude',amp,'energy change literal/normal',coef_literal*amp**2,coef_normal*amp**2)
assert coef_normal<0<coef_literal
lo=[]; hi=[]
for m in range(N):
 s=2*r*r*(1-np.cos(k[m]-theta)); A=(Eglobal.T@U/(lam+s))@(U.T@Eglobal)
 B=.5*np.linalg.inv(A)
 lo.append(eigh(B,S,eigvals_only=True)[0]); hi.append(eigh(B[:3,:3],S[:3,:3],eigvals_only=True)[0])
print('all-mode quadratic positivity t<',min(lo),'pure-dipole unbounded t>',min(hi),'at windings',np.argmin(lo),np.argmin(hi))
