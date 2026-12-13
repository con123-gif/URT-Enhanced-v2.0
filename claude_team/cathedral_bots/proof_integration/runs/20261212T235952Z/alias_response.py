#!/usr/bin/env python3
'''J1 continuum-in-auxiliary-time global-neutral derivative alias diagnostic.
Run python alias_response.py /path/to/nov7.py. No Delta, measured input or target.
'''
import sys,hashlib, numpy as np
from scipy.linalg import block_diag
from scipy.special import logsumexp
p=sys.argv[1]; raw=open(p,'rb').read()
assert hashlib.sha256(raw).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
src=raw.decode().split('# D6 -> H3')[0]
src='\n'.join(l for l in src.splitlines() if not l.startswith(('Delta=','eta=','r=','theta=')))
g={};exec(src,g)
N=24; phi=g['phi']; r=np.pi/np.e; theta=2*np.pi/phi**2
K=np.zeros((190,190)); embed=np.zeros((190,50))
for v in g['geom'].values():
 o=v['offset']; nv,ne,nf=v['V'],v['E'],v['F']; b1,b2=v['b1'],v['b2']; K[o:o+nv+ne+nf,o:o+nv+ne+nf]=block_diag(b1@b1.T,b2@b2.T,b2.T@b2); embed[o:o+nv,v['v_offset']:v['v_offset']+nv]=np.eye(nv)
K+=g['Cbridge']; ev,U=np.linalg.eigh(K); ev[np.abs(ev)<1e-10]=0
assert sum(ev==0)==47
hv=np.array([0]*2+[10]*12+[16]*30+[18]*20,dtype=float); active=np.zeros(64,dtype=bool); active[14:18]=True; active[44:48]=True
assert np.allclose(np.linalg.eigvalsh(g['Hbits']),hv)
# Charge one ordinary, charge two history. Twist parameter is TOTAL extra angle.
ks=2*np.pi*np.arange(N)/N
freq=[];low=[];charge=[]
for c,e,mask in [(1,ev,np.zeros(190,dtype=bool)),(2,hv,active)]:
 a=ks-c*theta
 lam=e[None,:]+2*r*r*(1-np.cos(a[:,None])); freq.append(np.sqrt(lam).ravel()); charge.append(np.full(lam.size,c));
omega=np.concatenate(freq); c=np.concatenate(charge)
print('mode count',len(omega),'nulls',sum(ev==0),sum(hv==0),'min omega/c',min(omega/c),'min omega',min(omega))
# Vacuum variance of linear face coordinate at one site, per real component.
A=g['C']@g['Iico']@g['Eglobal'].T@embed.T@U
cov=(A*(np.mean(1/np.sqrt(ev[None,:]+2*r*r*(1-np.cos((ks-theta)[:,None]))),axis=0)/2))@A.T
# proper complex Gaussian: E[f_i^2 conjugate(f_j^2)]=8 cov_ij^2.
quartic=N/4*8*np.sum(g['Ph']*cov**2)
assert quartic>0
Etrial=omega.sum()+quartic
print('trial E0, contact, total',omega.sum(),quartic,Etrial)

def major(R):
 out=[]
 for q,e,mask in [(1,ev,np.zeros(190,dtype=bool)),(2,hv,active)]:
  a=ks-q*theta; u=q*R/N
  # bounding cos complex perturbation by its absolute Taylor coefficients
  loss=2*r*r*(np.abs(np.sin(a))*np.sinh(u)+np.abs(np.cos(a))*(np.cosh(u)-1))
  lam=e[None,:]+2*r*r*(1-np.cos(a[:,None]))-loss[:,None]-2*mask[None,:]
  if lam.min()<=0:return None
  out.append(np.sqrt(lam).ravel())
 return np.concatenate(out)

def logZ(beta,w,mu):
 if min(w-mu*c)<=0:return np.inf
 return -beta*w.sum()-np.log(-np.expm1(-beta*(w-mu*c))).sum()-np.log(-np.expm1(-beta*(w+mu*c))).sum()
# Cauchy bound on exact alias trace derivative j: j!/R^j * 2 exp(-beta mu M) Zminus(mu).
# Relative log bounds; upper Uj on |Z0^(j)|/Z0 and a_j on |Zalias^(j)-Z0^(j)|/Z0.
# Real angle at centre: Zalias>=Z0>0 because each sector positive.
# |Falias''-F0''| <= a2+U2*a0+(a1+U1*a0)*(2*U1+a1+U1*a0).
for R in [1/128,1/64,1/32,1/16,1/8]:
 w=major(R)
 if w is None: print('R',R,'nonpositive majorant');continue
 gap=min(w/c)
 print('R',R,'major gap/c',gap,'zero-point shift',omega.sum()-w.sum())
 for beta in [4,8,16]:
  logU=logZ(beta,w,0)+beta*Etrial
  for M in [4096,8192,16384,32768]:
   # optimize analytic witness only, not a model constant; finite grid suffices for bound
   mus=np.linspace(.01,.95,95)*gap
   vals=np.array([logZ(beta,w,mu)-beta*mu*M+beta*Etrial+np.log(2) for mu in mus]); ix=vals.argmin(); la=vals[ix]
   lu1=logU-np.log(R); lu2=logU+np.log(2)-2*np.log(R)
   la1=la-np.log(R); la2=la+np.log(2)-2*np.log(R)
   ld=logsumexp([la1,lu1+la]); lf=logsumexp([la2,lu2+la,ld+logsumexp([np.log(2)+lu1,ld])])
   print(f'beta={beta} M={M} mu={mus[ix]:.9g} logU0={logU:.6f} logalias={la:.6f} logF2error={lf:.6f}')
# independent finite-dimensional algebra test of actual second derivative alias bound
# for a noncommuting complex perturbation preserving sectors. No fitted parameters.
from scipy.linalg import expm
from math import factorial
rng=np.random.default_rng(1213); R=.125; beta=2.; M=8; ns=np.arange(-24,25); H=[]; B=[]; C=[]
for n in ns:
 X=rng.normal(size=(3,3)); H.append(X@X.T+np.eye(3)*(1+abs(n))); X=rng.normal(size=(3,3)); B.append((X+X.T)/2*.1); X=rng.normal(size=(3,3)); C.append((X+X.T)/2*.1)
H=np.array(H); B=np.array(B); C=np.array(C)
def Z(z,mask):return sum(np.trace(expm(-beta*(h+z*b+z*z*c))) for h,b,c in zip(H[mask],B[mask],C[mask]))
for mask in [ns==0,ns%M==0]:
 Nfft=64; ang=2*np.pi*np.arange(Nfft)/Nfft; sample=np.array([Z(R*np.exp(1j*t),mask) for t in ang]); ds=[np.mean(sample*np.exp(-1j*j*ang))*factorial(j)/R**j for j in range(3)]; F2=-(ds[2]/ds[0]-(ds[1]/ds[0])**2); print('test mask',sum(mask),'Z derivatives',ds,'F2',F2)
 if sum(mask)==1: z0=ds; f0=F2
 else: dz=np.abs(np.array(ds)-z0); a=dz/z0[0].real; U=np.abs(z0)/z0[0].real; d=a[1]+U[1]*a[0]; bd=a[2]+U[2]*a[0]+d*(2*U[1]+d); assert abs(F2-f0)<=bd+1e-14; print('test actual diff',abs(F2-f0),'triangle bound',bd)
print('PASS')
print('\nImproved real-axis moments and neutral Gibbs trial:')
wreal=major(0)
# form bounds from ordinary/history stiffness at real point, including -2 on active y modes
first=[]; second=[]
for q,e,mask in [(1,ev,np.zeros(190,dtype=bool)),(2,hv,active)]:
 a=ks-q*theta; lam=e[None,:]+2*r*r*(1-np.cos(a[:,None]))-2*mask[None,:]
 first.append(np.max(2*r*r*(q/N)*abs(np.sin(a[:,None]))/lam)); second.append(np.max(2*r*r*(q/N)**2*abs(np.cos(a[:,None]))/lam))
a=max(first); b=max(second)
print('relative form bounds a,b',a,b)
from scipy.special import erf
for beta in [4,8,16]:
 # neutral free Gaussian twist integral lower bound via log(1+x)<=x
 rr=np.exp(-beta*omega); S=np.sum(rr*c*c/(1-rr)**2)
 problo=erf(np.pi*np.sqrt(S))/(2*np.sqrt(np.pi*S))
 ow=np.sqrt(ev[None,:]+2*r*r*(1-np.cos((ks-theta)[:,None])))
 covb=(A*(np.mean(1/(2*ow*np.tanh(beta*ow/2)),axis=0)))@A.T
 qb=N/4*8*np.sum(g['Ph']*covb**2)
 logZlower=max(-beta*Etrial,logZ(beta,omega,0)+np.log(problo)-beta*qb)
 # use Gibbs moment bound from half-temperature trace and lower Z0
 t=beta/2; T=max(0,(logZ(beta-t,wreal,0)-logZlower)/t)
 m1=T+1/t; m2=T*T+2*T/t+2/t**2
 U1=beta*a*m1; U2=4*beta**2*a*a*(m2+m1/beta)+beta*b*m1
 print('beta',beta,'p0 lower',problo,'quartic thermal',qb,'log lower improvement',logZlower+beta*Etrial,'tail threshold',T,'U1,U2',U1,U2)
 for R in [1/256,1/128,1/32]:
  w=major(R); gap=min(w/c)
  for M in [2048,4096,8192]:
   mus=np.linspace(.01,.95,95)*gap; vals=np.array([logZ(beta,w,mu)-beta*mu*M-logZlower+np.log(2) for mu in mus]); ix=vals.argmin(); la=vals[ix]
   la1=la-np.log(R); la2=la+np.log(2)-2*np.log(R); lu1=np.log(U1);lu2=np.log(U2)
   ld=logsumexp([la1,lu1+la]); lf=logsumexp([la2,lu2+la,ld+logsumexp([np.log(2)+lu1,ld])])
   print(f'beta={beta} R={R} M={M} mu={mus[ix]:.9g} logalias={la:.6f} improved_logF2error={lf:.6f}')
# Verify the form-moment bound algebra on the finite noncommuting test.
from scipy.linalg import eigh
h=H[ns==0][0]; v=B[ns==0][0]; j=2*C[ns==0][0]; ee,uu=eigh(h); v=uu.T@v@uu;j=uu.T@j@uu
inv=np.diag(1/np.sqrt(ee)); aa=np.linalg.norm(inv@v@inv,2); bb=np.linalg.norm(inv@j@inv,2)
beta=2.; pp=np.exp(-beta*ee);pp/=pp.sum(); L=np.empty((len(ee),len(ee)))
for i in range(len(ee)):
 for k in range(len(ee)):
  L[i,k]=pp[i] if i==k else (pp[i]-pp[k])/(np.log(pp[i])-np.log(pp[k]))
D=np.sum(L*abs(v)**2); bound=4*aa*aa*(pp@ee**2+(pp@ee)/beta)
assert D<=bound
print('finite Duhamel',D,'form bound',bound,'PASS')
print('\nFinite Strang Gaussian majorant, no continuum extrapolation:')
# For real lower H0, positive Aminus=exp(-d H0/2) exp(d|yactive|^2) exp(-d H0/2).
# Its oscillator step epsilon satisfies cosh eps=cosh(d*w0)-d*m*sinh(d*w0)/w0.
# w0 is the positive complex-disk lower frequency BEFORE subtracting active 2.
maskall=np.concatenate([np.zeros(N*190,dtype=bool),np.tile(active,N)])
for beta,L in [(4,24),(4,48),(8,96),(8,192),(16,192)]:
 d=beta/L; rr=np.exp(-beta*omega); S=np.sum(rr*c*c/(1-rr)**2); problo=erf(np.pi*np.sqrt(S))/(2*np.sqrt(np.pi*S))
 ow=np.sqrt(ev[None,:]+2*r*r*(1-np.cos((ks-theta)[:,None])))
 covb=(A*(np.mean(1/(2*ow*np.tanh(beta*ow/2)),axis=0)))@A.T
 qb=N/4*8*np.sum(g['Ph']*covb**2)
 lo=max(-beta*Etrial,logZ(beta,omega,0)+np.log(problo)-beta*qb)
 R=1/256; w0=np.sqrt(major(R)**2+2*maskall)
 eps=np.arccosh(np.cosh(d*w0)-d*maskall*np.sinh(d*w0)/w0)
 wt=eps/d; gap=min(wt/c)
 logU=logZ(beta,wt,0)-lo
 for M in [4096,8192,16384]:
  mus=np.linspace(.01,.95,95)*gap; vals=np.array([logZ(beta,wt,mu)-beta*mu*M-lo+np.log(2) for mu in mus]); ix=vals.argmin(); la=vals[ix]
  lu1=logU-np.log(R); lu2=logU+np.log(2)-2*np.log(R); la1=la-np.log(R); la2=la+np.log(2)-2*np.log(R)
  ld=logsumexp([la1,lu1+la]); lf=logsumexp([la2,lu2+la,ld+logsumexp([np.log(2)+lu1,ld])])
  print(f'beta={beta} L={L} M={M} mu={mus[ix]:.9g} logU={logU:.6f} logalias={la:.6f} logF2error={lf:.6f}')
 # Direct complex gaussian sandwich spectrum at sampled circle phases, independent from radial domination proof.
 mins=[]
 for angle in np.linspace(0,2*np.pi,17):
  z=R*np.exp(1j*angle); freqz=[]
  for q,e in [(1,ev),(2,hv)]:
   aa=ks-q*(theta+z/N); freqz.append(np.sqrt(e[None,:]+2*r*r*(1-np.cos(aa[:,None]))).ravel())
  wz=np.concatenate(freqz); aa=wz/np.tanh(d*wz/2); bb=wz/np.sinh(d*wz/2); D=2*aa.real-2*d*maskall
  assert min(D)>0
  cp=(D*aa.real-(bb**2).real)/abs(bb)**2
  assert min(cp)>1
  et=np.arccosh(cp)
  mins.append(np.min(et-eps))
 print('complex sandwich min epsilon excess',min(mins));assert min(mins)>-1e-10
print('FINITE STRANG PASS')
print('\nFinite Strang positive projected-path moment bound (all real bounded temporal profiles):')
lam1=[];lam2=[]
for q,e in [(1,ev),(2,hv)]:
 aa=ks-q*theta
 lam1.append(np.broadcast_to(-2*r*r*q/N*np.sin(aa[:,None]),(N,len(e))).ravel())
 lam2.append(np.broadcast_to(2*r*r*(q/N)**2*np.cos(aa[:,None]),(N,len(e))).ravel())
l1=np.concatenate(lam1);l2=np.concatenate(lam2);wp=l1/(2*omega);wpp=l2/(2*omega)-l1*l1/(4*omega**3)
for beta,L in [(4,24),(4,48),(8,96),(8,192),(16,192)]:
 d=beta/L; rr=np.exp(-beta*omega); S=np.sum(rr*c*c/(1-rr)**2); problo=erf(np.pi*np.sqrt(S))/(2*np.sqrt(np.pi*S))
 ow=np.sqrt(ev[None,:]+2*r*r*(1-np.cos((ks-theta)[:,None])))
 covb=(A*(np.mean(1/(2*ow*np.tanh(beta*ow/2)),axis=0)))@A.T
 qb=N/4*8*np.sum(g['Ph']*covb**2);lo=max(-beta*Etrial,logZ(beta,omega,0)+np.log(problo)-beta*qb)
 x=d*omega; ct=1/np.tanh(x);cs=1/np.sinh(x)
 aw=ct-x*cs**2;aww=2*d*cs**2*(x*ct-1)
 bw=cs*(1-x*ct);bww=d*cs*(-2*ct+x*(ct**2+cs**2))
 lp=1/omega-d*ct;lpp=-1/omega**2+d*d*cs**2
 ap=aw*wp;app=aww*wp**2+aw*wpp;bp=bw*wp;bpp=bww*wp**2+bw*wpp
 logbp=lp*wp;logbpp=lpp*wp**2+lp*wpp
 C1=L*np.sum(abs(logbp));C2=L*np.sum(abs(logbpp));D1=max(abs(ap)+abs(bp));D2=max(abs(app)+abs(bpp))
 # independent finite difference at a few well-separated oscillators; use complex-step for first and centered for second
 j=np.array([0,101,1500,3800,5000,6095]); h=1e-4
 def funcs(z):
  w=np.sqrt(omega[j]**2+l1[j]*z+.5*l2[j]*z*z); return np.array([w/np.tanh(d*w),w/np.sinh(d*w),np.log(w/np.sinh(d*w))])
 fd1=funcs(1j*1e-5).imag/1e-5;fd2=(funcs(h)+funcs(-h)-2*funcs(0))/h**2
 assert np.max(abs(fd1-np.array([ap[j],bp[j],logbp[j]])))<1e-8
 assert np.max(abs(fd2-np.array([app[j],bpp[j],logbpp[j]])))<3e-5
 v=d*min(omega**2)/8
 epst=np.arccosh(np.cosh(d*omega)-(d*maskall+v)*np.sinh(d*omega)/omega)
 wt=epst/d; logtilt=logZ(beta,wt,0)-lo
 T=max(0,logtilt/v);m1=T+1/v;m2=T*T+2*T/v+2/v**2
 U1=C1+D1*m1;U2=C1*C1+2*C1*D1*m1+D1*D1*m2+C2+D2*m1
 print(f'beta={beta} L={L} C1={C1:.9g} D1={D1:.9g} C2={C2:.9g} D2={D2:.9g} v={v:.9g} T={T:.9g} U1={U1:.9g} U2={U2:.9g}')
 R=1/256; w0=np.sqrt(major(R)**2+2*maskall); eps=np.arccosh(np.cosh(d*w0)-d*maskall*np.sinh(d*w0)/w0);wt=eps/d;gap=min(wt/c)
 for M in [2048,4096,8192]:
  mus=np.linspace(.01,.95,95)*gap;vals=np.array([logZ(beta,wt,mu)-beta*mu*M-lo+np.log(2) for mu in mus]);ix=vals.argmin();la=vals[ix]
  la1=la-np.log(R);la2=la+np.log(2)-2*np.log(R);lu1=np.log(U1);lu2=np.log(U2)
  ld=logsumexp([la1,lu1+la]);lf=logsumexp([la2,lu2+la,ld+logsumexp([np.log(2)+lu1,ld])])
  print(f'beta={beta} L={L} M={M} logalias={la:.6f} improved_logF2error={lf:.6f}')
print('PROFILE BOUND PASS')
