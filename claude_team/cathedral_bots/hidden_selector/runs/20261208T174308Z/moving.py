"""Conditional moving-parent NOV7 first return. See REPORT.md."""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.special import log_ndtr, ndtri_exp
raw=Path(sys.argv[1]);assert subprocess.check_output(['git','hash-object',str(raw)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(line for line in raw.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not line.startswith(('Delta=','eta='))),s);assert 'Delta' not in s
idx=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];K=(s['D']@s['D']+s['Cbridge'])[np.ix_(idx,idx)];R=s['C']@s['Plinear'];w,U=np.linalg.eigh(K)
groups=[]
for i,v in enumerate(w):
    if not groups or abs(v-w[groups[-1][0]])>1e-8:groups.append([i])
    else:groups[-1].append(i)
B=[R@U[:,g] for g in groups];active=[i for i,b in enumerate(B) if np.linalg.norm(b)>1e-9];B=[B[i] for i in active];l=np.array([w[groups[i][0]] for i in active]);d=np.array([b.shape[1] for b in B]);H=[b@b.T for b in B]
N=s['N'];r=s['r'];theta=s['theta'];n=np.arange(N);sh=lambda q:r*r*(2-2*np.cos(q*theta-2*np.pi*n/N))
x=np.sqrt(l[:,None]+sh(1));ys=np.sqrt(np.array([18,16])[:,None]+sh(2));k=int(np.argmin(ys[0]));G=np.array([[[np.trace(P@(a*b))/4 for b in H] for a in H] for P in [s['P3'],s['P5']]]);assert G.min()>-1e-10;G=np.maximum(G,0)
# Ordered decay marginal, all parent clock labels. Each parent gives two daughters.
pools={};rates=np.zeros((2,N))
for S,K0 in np.ndindex(2,N):
    M=ys[S,K0];rows=[]
    for i,j in np.ndindex(len(l),len(l)):
        for m in n:
            h=(K0-m)%N;a,b=x[i,m],x[j,h]
            if M<=a+b or G[S,i,j]<1e-10:continue
            p=np.sqrt((M*M-(a+b)**2)*(M*M-(a-b)**2))/(2*M)
            rows.append([i,m,p,G[S,i,j]*p/(4*np.pi*N*M*M)])
    z=np.array(rows);rates[S,K0]=z[:,3].sum();z[:,3]/=rates[S,K0];pools[S,K0]=z
assert rates.min()>0
# Selected neutral pair subset, same as earlier worker certificate, per sign.
i,m=np.unravel_index(np.argmin(x),x.shape);M=ys[1,k];a=x[i,m];pairp=np.sqrt(M*M-a*a)
ev,V=np.linalg.eigh(s['P5']);v=V[:,ev>.5];T=[np.einsum('fa,fi,fj->aij',v,B[i],b) for b in B];C=np.stack([np.einsum('aiq,bjq->abij',t,t) for t in T]);internal=x[:,(k-m)%N]**2
amp=4/N*np.einsum('c,cabij->abij',1/(a*a-M*M-internal),C);sv=pairp*np.sum(amp**2)/16/(32*np.pi*M**3);pairi,pairm=i,m
print('rest widths',rates[:,k],'neutral threshold sv',sv,flush=True)
# Isotropic moving parents with stored lab energy and creation spacetime.
# Columns S,k,E,t, radius of position; orientation reconstructed isotropically
# only for initial centered cloud. For second generation use actual vector
# positions and momentum, preserving correlation. Source Gaussian width is
# a declared common packet width, not a derived physical parameter.
def unit(rng,L):
    z=rng.normal(size=(L,3));return z/np.linalg.norm(z,axis=1)[:,None]
def perp(rng,v):
    u=rng.normal(size=v.shape);u-=np.sum(u*v,axis=1)[:,None]*v;return u/np.linalg.norm(u,axis=1)[:,None]
def initial(rng,L,mix,speed):
    S=rng.choice(2,size=L,p=mix);K0=np.full(L,k);M=ys[S,K0];E=M/np.sqrt(1-speed**2);P=unit(rng,L)*(E*speed)[:,None]
    return S,K0,E,P,np.zeros((L,3)),np.zeros(L)
def daughters(rng,parents):
    S,K0,E,P,X,t=parents;L=len(S);M=ys[S,K0];vel=P/E[:,None];gam=E/M
    ii=np.empty(L,int);mm=ii.copy();p=np.empty(L)
    for ss,kk in np.ndindex(2,N):
        ix=np.flatnonzero((S==ss)&(K0==kk));z=pools[ss,kk]
        if len(ix):
            rows=z[rng.choice(len(z),size=len(ix),p=z[:,3])];ii[ix]=rows[:,0].astype(int);mm[ix]=rows[:,1].astype(int);p[ix]=rows[:,2]
    a=x[ii,mm];q=p[:,None]*unit(rng,L);e=np.sqrt(a*a+p*p);dot=np.sum(q*vel,axis=1)
    labE=gam*(e+dot);labP=q+vel*(gam*e+gam**2/(gam+1)*dot)[:,None]
    assert np.max(abs(labE**2-np.sum(labP**2,axis=1)-a*a))<1e-10
    # Unobserved sibling momentum and energy audit.
    sibE=E-labE;sibP=P-labP;assert np.min(sibE)>0 and np.min(sibE**2-np.sum(sibP**2,axis=1))>0
    delay=rng.exponential(size=L)*gam/rates[S,K0];birth=t+delay;center=X+vel*delay[:,None]
    return ii,mm,labE,labP,center,birth
# Isotropic independent decay clouds: choose angle-conditioned orientation
# exactly by rotating whole second history around origin. This is legitimate
# for isotropic independent parent records and preserves internal X/P geometry.
def rotate_to(rng,vecs,v,new):
    oldperp=perp(rng,v);newperp=perp(rng,new);oldthird=np.cross(v,oldperp);newthird=np.cross(new,newperp)
    return [np.sum(z*v,axis=1)[:,None]*new+np.sum(z*oldperp,axis=1)[:,None]*newperp+np.sum(z*oldthird,axis=1)[:,None]*newthird for z in vecs]
def evaluate(rng,A,Bb,sigma,endpoint=.5):
    i,m,E,P,X,t=A;j,h,F,Q,Y,u=Bb;L=len(i);p=np.linalg.norm(P,axis=1);q=np.linalg.norm(Q,axis=1);n1=P/p[:,None];n2=Q/q[:,None];a=x[i,m];b=x[j,h];KK=(m+h)%N;results=[]
    for S in range(2):
        MM=ys[S,KK];c0=(a*a+b*b+2*E*F-MM*MM)/(2*p*q);edge=abs(abs(c0)-1)<1e-9;support=np.where(edge,endpoint,(abs(c0)<1).astype(float));c=np.clip(c0,-1,1)
        new=c[:,None]*n1+np.sqrt(np.maximum(0,1-c*c))[:,None]*perp(rng,n1);Yrot,=rotate_to(rng,[Y],n2,new);Qrot=q[:,None]*new
        va=P/E[:,None];vb=Qrot/F[:,None];t0=np.maximum(t,u);xa=X+va*(t0-t)[:,None];xb=Yrot+vb*(t0-u)[:,None];offset=xa-xb;vel=va-vb;AA=np.sum(vel*vel,axis=1);bb=np.sum(offset*vel,axis=1);cc=np.sum(offset*offset,axis=1);AA=np.maximum(AA,1e-30)
        # Exact Gaussian overlap integrated over all later times, stable log form.
        arg=bb/(np.sqrt(2*AA)*sigma);logI=-1.5*np.log(4*np.pi*sigma*sigma)+np.log(2*sigma*np.sqrt(np.pi/AA))-np.maximum(cc-bb*bb/AA,0)/(4*sigma*sigma)+log_ndtr(-arg)
        mat=16*G[S,i,j]/(N*d[i]*d[j]);weight=mat*2*np.pi/(4*E*F)/(4*p*q)*support*np.exp(logI)/2
        assert np.all(np.isfinite(weight)) and np.min(weight)>=0
        mask=weight>0;outP=P+Qrot;outE=E+F
        assert np.max(abs((outE**2-np.sum(outP*outP,axis=1)-MM**2)[mask]),initial=0)<1e-9
        # Sample collision time from exact lower-truncated normal, and collision
        # position from Gaussian product. Returned parents retain P,X,t (no reset).
        tau=np.maximum(0,-bb/AA-np.sqrt(2)*sigma/np.sqrt(AA)*ndtri_exp(log_ndtr(-arg)+np.log(rng.uniform(size=L))))
        birth=t0+tau;pos=(xa+xb+(va+vb)*tau[:,None])/2
        # Store Gaussian product center, not random sample: product width sigma/sqrt(2).
        results.append((weight,(np.full(L,S),KK,outE,outP,pos,birth)))
    return results

def trial(seed,speed,mix,sigma,L,generations=2):
    rng=np.random.default_rng(seed);parents=[initial(rng,L,mix,speed) for _ in range(2)];number=1.;energy=sum(np.mean(z[2]) for z in parents)/2
    for g in range(generations):
        A,Bb=[daughters(rng,z) for z in parents];res=evaluate(rng,A,Bb,sigma)
        # Each parent contributes two daughters, ordered-pair factor in evaluate.
        ws=np.array([4*r[0].mean() for r in res]);newN=number**2*ws.sum();newE=number**2*sum(4*np.mean(w*z[2]) for w,z in res)
        assert newN>0 and newE<=energy*(1+1e-12)
        print('seed speed mix width gen',seed,speed,mix,sigma,g,'coeff',ws,'odds',ws[1]/ws[0],'count',newN,'energy',newE,'retained',newE/energy,flush=True)
        allw=np.concatenate([w for w,z in res]);allz=[np.concatenate([z[a] for w,z in res],axis=0) for a in range(6)]
        prob=allw/allw.sum();ess=1/np.sum(prob**2);print('ESS',ess,'mean lab E',newE/newN,flush=True)
        if g+1<generations:
            parents=[]
            for _ in range(2):
                choose=rng.choice(2*L,size=L,p=prob);parents.append(tuple(z[choose] for z in allz))
        number,energy=newN,newE;sigma/=np.sqrt(2)
# Controls: independent rest and moving pools, two widths, two sample sizes.
for speed,mix,sigma in [(0.,[1.,0.],100.),(0.4,[1.,0.],100.),(0.8,[1.,0.],100.),(0.4,[0.,1.],100.),(0.4,[.5,.5],100.),(0.4,[1.,0.],10.)]:
    for seed,L in [(21,40000),(22,80000)]:trial(seed,speed,mix,sigma,L)
# Neutral pair loss in initial stationary localized gas. Born first-event
# integrated competing spontaneous decays. Per sign N5=1 benchmark.
for sig in [10.,100.,1000.]:
    loss=sv/(2*rates[1,k])*(4*np.pi*sig*sig)**(-1.5)
    assert 0<loss<1
    print('pair rest sigma',sig,'loss per sign at N5=1',loss,'energy carried',2*ys[1,k]*loss,flush=True)
print('PASS conditional moving genealogy and energy audit; no nonzero population attractor')
