"""Interval bridge and rigorous scalar angular moment bounds.
Requires J1 certify.py,sectors.py,trace_tail.py, pinned nov7.py and moments.json.
Run OPENBLAS_NUM_THREADS=1 python -u moment_cert.py nov7.py.
"""
from pathlib import Path
exec(Path(__file__).with_name('trace_tail.py').read_text().split('# Independent six-subinterval')[0])
import json
from math import factorial
z=json.load(open('moments.json'));mom=list(map(F,z['moments']));Q=10**10
# K1 positive by connected local graphs and positive bridge, common null lifted.
ri=I(I(piL/eU).l,I(piU/eL).u);K1=Kiv+P0;H=K1@(eye(50)*(ri*ri)+K1*I(F(1,4)))
w,u=np.linalg.eigh(mid(H));bb=(u*np.sqrt(w))@u.T;bb=(bb+bb.T)/2;B=mat(bb.tolist())
L0=mat(np.linalg.cholesky(bb-.5*np.eye(50)).tolist());Li=verified_inverse(L0)
err=normup(B-eye(50)*I(F(1,2))-L0@L0.T)
assert err*normup(Li)*normup(Li.T)<1
rooterr=2*normup(H-B@B);assert rooterr<F(1,10**9)
# sqrt(H)-B solves sqrt(H) E + E B = H-B²; spectral bound <=2 residual.
Hinv=verified_inverse(B);C0=Eg.T@Hinv@Eg
# rooterr <1e-9, B>=1/2, sqrt(H)>=1/2-rooterr; inverse difference <=5 rooterr.
L=mat(z['L']);Li=verified_inverse(L);E=Li@C0@Li.T-eye(8);ep=normup(E)+5*rooterr*normup(Li)*normup(Li.T);assert ep<F(1,10**7)
# E is symmetric, sqrt difference norm <=ep.
le=I(ep)*(I(normup(L)*normup(L.T))).sqrt();le=le.u;Lv=np.vectorize(lambda x:I(x.l-le,x.u+le),otypes=[object])(L)
M=Civ@Ei@Lv
import sympy as sp
cc=sp.Matrix(ns['C'].astype(int).tolist());ph=sp.eye(20)-cc*(cc.T*cc).inv()*cc.T;Aface=cc*cc.T;Lf=3*sp.eye(20)-Aface.applyfunc(lambda x:int(x==2));p3=ph*(5*sp.eye(20)-Lf)/2;p5=ph*(Lf-3*sp.eye(20))/2
P=mat(z['P']);Pexact=[]
for j,pp in enumerate([p3,p5]):
    assert pp*pp==pp and pp.rank()==4
    Pv=mat([[F(str(x)) for x in row] for row in pp.tolist()]);P0j=P[4*j:4*j+4,:];A=P0j@Pv;G=A@A.T-eye(4);ge=normup(G);assert ge<F(1,10**8)
    ae=(2*I(ge)*I(normup(A)*normup(A.T)).sqrt()).u
    Pexact.extend(np.vectorize(lambda x:I(x.l-ae,x.u+ae),otypes=[object])(A))
Pexact=np.array(Pexact);coeff=[];pref=I(1)
for k in [16]*4+[14]*4:
    bk=(I(k)*(ri*ri+I(F(k,4)))).sqrt();pref=pref*bk/(1+bk);coeff.append((bk/(1+bk)/4).sqrt())
maxerr=F(0);normsq=F(0)
for a in range(8):
  for i in range(8):
    for j in range(i,8):
      key=str((1<<(4*i))+(1<<(4*j)));v=F(z['terms'][a][key],Q);t=sum((Pexact[a,f]*M[f,i]*M[f,j] for f in range(20)),I(0))*coeff[a]*(1 if i==j else 2)
      maxerr=max(maxerr,(t-I(v)).absup());normsq+=v*v/(1 if i==j else 2)
eps=I(8).sqrt()*36*I(maxerr);xe=eps*(2*I(normsq).sqrt()+eps);ae=pref*72*xe
print('geometry root residual',float(rooterr),'covariance congruence residual',float(ep),'max coefficient error',float(maxerr),'sphere X error',xe.mid(),'a error upper',float(F(ae.u,S)),flush=True)
assert F(ae.u,S)<F(1,100000)
prefl,prefh=F(pref.l,S),F(pref.u,S);aerr=F(ae.u,S);S=10**75
exec(Path(__file__).with_name('trace_tail.py').read_text().split('def expminus(x):')[1].split('# e(k)=')[0].join(['def expminus(x):','']))
def gcdf(x):return I(1)-expminus(x)*sum((I(x**j/factorial(j)) for j in range(8)),I(0))
def gauss(mm):
    a,b,c,d=mm;det=a*c-b*b;assert det>0
    s=(a*d-b*c)/det;p=(b*d-c*c)/det;disc=I(s*s-4*p).sqrt();lo=(I(s)-disc)/2;hi=(I(s)+disc)/2;wh=(I(b)-lo*I(a))/(hi-lo);wl=I(a)-wh
    assert lo.l>0 and hi.l>lo.u and wl.l>0 and wh.l>0
    return lo,hi,wl,wh
lo,hi,wl,wh=gauss(mom[:4]);lr,hr,wr,vr=gauss(mom[1:]);wr=wr/lr;vr=vr/hr;wzero=1-wr-vr;assert wzero.l>0
nodes=[lo,hi,lr,hr];sums=[I(0) for _ in nodes];last=gcdf(F(0));step=F(1,128)
for j in range(1,40*128+1):
    u=step*j;now=gcdf(u);dm=now-last;assert dm.l>=0
    for k,x in enumerate(nodes):
        v=expminus(x*I(u*u));w=expminus(x*I((u-step)**2));sums[k]+=dm*I(v.l,w.u)
    last=now
for j in range(4):sums[j]=I(sums[j].l,sums[j].u+(1-last).u)
low=wl*sums[0]+wh*sums[1];up=wzero+wr*sums[2]+vr*sums[3]
anslo=I(prefl)*low-I(aerr);anshi=I(prefh)*up+I(aerr)
print('radial Gauss lower',float(F(low.l,S)),'Radau upper',float(F(up.u,S)))
print('certified native a bounds',float(F(anslo.l,S)),float(F(anshi.u,S)),flush=True)
assert F(anslo.l,S)>F(113,1000) and F(anshi.u,S)<F(116,1000)
print('all interval assertions passed')
