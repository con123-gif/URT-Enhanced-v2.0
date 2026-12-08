"""
Native NOV7 ballistic first-return operator, 2026-12-08T164203Z.
Conditional candidate for manager reproduction; NOT promoted. No RH work.

PROVENANCE: original research_archive/2026-11-07_joint_interacting_native/
cathedral_constructed_joint_dynamics_2026_11_07.py, blob
7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, hash checked. Geometry prefix
only, omit frozen Delta and eta. STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00,
leading RESEARCH_STATE 91e1c96fdf5cc470174397d83fde377bc05685fd, AGENTS
inspected. All seven supplied Dec8 archives materialized and REPORT openings
inspected. Prior hidden runs aa12ff3a4cfe93041ebfb69da2b8eeb3f12e0f42 and
2e0b29b7244fe99dab493e314749f97da624bf2c read; manager
d27baf53480853eb27c02f313cb88b523455c6aa, control
864cc3ffd59354c08c90129160451cbade7977fc and source
1cc6715febdf8735d6dfe84c8e571a918dfcb8ca read. Private checkpoint search
found energy_exchange 155231Z but not named hidden ZIP; history incomplete.

MECHANISM: retain all active vertex multiplets and clock labels. Conditional
canonical Lorentzian dispersion, unit stripped cubic gains, no inserted
entropy term. Gaussian distribution of parents at rest in lowest clock mode
decays with native tree widths. Each open ordered channel contributes one
daughter with momentum p from two-body conservation; 2 times branching
fraction gives two daughters per parent. Equal conjugate populations give
net charge zero. Include selected neutral P5+anti-P5 annihilation into
lightest x+anti-x, threshold sigma*v from actual exchange diagram, one
daughter per sign. Annihilation count is a prepared independent control,
not self-consistent with initial parent count. Use independent isotropic
same-charge daughter marginals; omit correlated sibling collisions,
stimulation and backreaction. Parent centers independent; finite momentum
width, polarization correlations and parent motion neglected. Weak tree
decay, physical time and gains not derived.

For incoming masses a,b and momenta p,q, energies E,F, parent mass Y
at winding m+h, c=cos(angle)=(a²+b²+2EF-Y²)/(2pq). On shell iff |c|<=1.
Isotropic angle average of delta(S-Y²) is 1/(4pq), with half endpoints
tested against exclusion. Squared matrix element averaged over incoming
polarizations is 16G/(N d_i d_j), G=Tr(P_s(H_i elementwise H_j))/4.
Inverse production kernel is this times 2pi/(4EF)/(4pq); factor 1/2
removes ordered double counting. Energy, momentum and charge conserved
per event, including moving parent. Two normalized Gaussian densities
width sigma emitted at s,u have spatial overlap
(4pi sigma²)^(-3/2) exp[-|v_a(t-s)-v_b(t-u)|²/(4sigma²)].
Integrate t>=max(s,u) exactly: if relative displacement squared is
A t'^2+2B t'+C, integral is sigma sqrt(pi/A) exp[-(C-B²/A)/(4sigma²)]
erfc(B/(2sigma sqrt(A))) times normalization. For independent exponential
emissions, positive delay in s has conditional exponential rate lambda_a
and probability lambda_b/(lambda_a+lambda_b); opposite analogous.
Gauss-Laguerre integration; prompt annihilation control. Dilute Born
return yields Y_s=N^T K_s N. Exact kinematic selection and spatial
overlap, not an autonomous quantum channel; continuum/time unselected.
Gaussian width is an independent preparation, not a fit.

ALTERNATIVE CONDITIONAL GENERATION SHAPE: if each returning parent is
hypothetically recentered and reset to rest, and generations separated,
r=N5/N3 obeys f(r)=(B00+2B01 r+B11 r²)/(A00+2A01 r+A11 r²).
Descartes sign rule gives unique positive root when A11,2A01-B11,
A00-2B01,B00 positive. f' numerator coefficients 2(B01 A00-B00 A01),
2(B11 A00-B00 A11),2(B11 A01-B01 A11) positive => f increasing. The
sign of f(r)-r follows unique root, so nonnegative starts converge
monotonically (infinite odds by continuity). Numerical coefficient signs
checked, not rigorously enclosed. Actual population shrinks quadratically
at low density: no positive count attractor. Reset costs energy and is
not derived. Neutral pair pool strongly favors P5 return. P3 decay pool
prefers P3 without an externally narrow beam, but odds not universal.
Posthoc Pure odds approximately 6.196066e-6, not reproduced.

Reproduce: OPENBLAS_NUM_THREADS=1 python ballistic.py /path/to/original_NOV7.py
Requires NumPy, SciPy, git. Local executable passed. No independent CI or
manager replay. Sigma10 coarse delayed quadrature discrepancy ~1.16%;
refined genealogy 192 nodes, no rigorous error bounds. Numerical
symmetry, Gaussian direct integral and prompt scaling passed. No gate closure.
NEXT: propagate moving parents and charge-neutral annihilation daughters
without reset; self-consistent space-time Boltzmann collision kernel,
outgoing transport, separately derived supply if needed, finite momentum
wavepacket uncertainty. Need physical time, absolute gains, neutral
preparation. Do not treat normalized genealogy as population.

EXACT LOCAL STDOUT:
active masses [2.         2.38085331 4.         6.         6.30208326 7.40756305
 8.43736443 9.        ] degeneracies [5 3 3 8 3 3 3 3] k 18 decay widths [np.float64(0.007544745622543369), np.float64(0.0005987911779443971)] neutral pair sigma*v 1.613731761047607e-09 pool sizes [131, 80, 1]
sigma 10.0 max quadrature relative error 0.011564516483661115
mix [1. 0. 0.] yields [1.11187573e-07 5.01585287e-09] odds 0.0451116317760524
mix [0. 1. 0.] yields [1.77502626e-10 2.25611023e-09] odds 12.71029214236744
mix [0. 0. 1.] yields [2.21084338e-11 2.13418499e-09] odds 96.53261759161177
mix [1. 1. 0.] yields [1.36921473e-07 1.10071463e-08] odds 0.08039021240496269
mix [1. 1. 1.] yields [1.62807830e-07 1.45816856e-08] odds 0.08956378588583445
sigma 100.0 max quadrature relative error 6.094418953390022e-05
mix [1. 0. 0.] yields [2.88846266e-09 1.90979270e-10] odds 0.06611796399226808
mix [0. 1. 0.] yields [1.22368522e-11 1.58557758e-10] odds 12.957397449327294
mix [0. 0. 1.] yields [2.21084338e-13 2.13418499e-11] odds 96.53261759161175
mix [1. 1. 0.] yields [3.79389908e-09 5.89672531e-10] odds 0.15542651979610253
mix [1. 1. 1.] yields [5.34035862e-09 7.17853360e-10] odds 0.13442044077297183
delayed matrix
[[[2.88846266e-09 4.46599786e-10 7.72307338e-10]
  [4.46599786e-10 1.22368522e-11 8.11889463e-13]
  [7.72307338e-10 8.11889463e-13 2.21084338e-13]]

 [[1.90979270e-10 1.20067752e-10 3.70693625e-11]
  [1.20067752e-10 1.58557758e-10 1.63501271e-11]
  [3.70693625e-11 1.63501271e-11 2.13418499e-11]]]
prompt matrix
[[[3.60627296e-09 2.22997335e-09 1.45480263e-09]
  [2.22997335e-09 4.22183966e-11 1.13385302e-11]
  [1.45480263e-09 1.13385302e-11 2.21084338e-13]]

 [[2.66360739e-10 5.07997168e-10 6.82244129e-11]
  [5.07997168e-10 6.21553372e-10 2.26824032e-10]
  [6.82244129e-11 2.26824032e-10 2.13418499e-11]]]
strict endpoint matrix
[[[2.49844607e-09 4.46599786e-10 7.72307338e-10]
  [4.46599786e-10 1.22368522e-11 8.11889463e-13]
  [7.72307338e-10 8.11889463e-13 2.21084338e-13]]

 [[1.90979270e-10 1.20067752e-10 3.70693625e-11]
  [1.20067752e-10 1.07094834e-10 1.63501271e-11]
  [3.70693625e-11 1.63501271e-11 2.13418499e-11]]]
local angular matrix
[[[5.18013179e-04 3.09005389e-04 3.32269817e-04]
  [3.09005389e-04 5.57010147e-06 2.64956202e-06]
  [3.32269817e-04 2.64956202e-06 4.39135921e-08]]

 [[5.54766945e-05 1.01129790e-04 1.41465347e-05]
  [1.01129790e-04 9.67124985e-05 5.04096068e-05]
  [1.41465347e-05 5.04096068e-05 3.79156070e-06]]]
sigma 1000.0 max quadrature relative error 2.381109481737981e-13
mix [1. 0. 0.] yields [3.52820950e-11 2.57983173e-12] odds 0.07312014023114846
mix [0. 1. 0.] yields [3.31068758e-13 4.63230504e-12] odds 13.991972745169347
mix [0. 0. 1.] yields [2.21084338e-15 2.13418499e-13] odds 96.53261759161177
mix [1. 1. 0.] yields [6.49472575e-11 1.45771538e-11] odds 0.22444602532460042
mix [1. 1. 1.] yields [9.23555650e-11 1.82052382e-11] odds 0.1971211831972629
PASS: overlap formula, symmetry, prompt scaling; conditional dilute first-return, not closed attractor
genealogy sigma 10.0 fixed odds and slope [(0.04622612525761755, np.float64(0.024769908842667627))] starts converge [np.float64(0.04622612525761755), np.float64(0.04622612525761755), np.float64(0.04622612525761755), np.float64(0.04622612525761755), np.float64(0.04622612525761755)] refined yields [1.11187559e-07 5.01584564e-09] [1.76522961e-10 2.22925657e-09]
upper total yield coefficient 1.1620340454298905e-07
genealogy sigma 100.0 fixed odds and slope [(0.07072403441905915, np.float64(0.06751058282992932))] starts converge [np.float64(0.07072403441905915), np.float64(0.07072403441905915), np.float64(0.07072403441905915), np.float64(0.07072403441905915), np.float64(0.07072403441905915)] refined yields [2.88846266e-09 1.90979270e-10] [1.22368384e-11 1.58557682e-10]
upper total yield coefficient 3.079441928572262e-09
genealogy sigma 1000.0 fixed odds and slope [(0.08587746448017963, np.float64(0.149102370360998))] starts converge [np.float64(0.08587746448017963), np.float64(0.08587746448017963), np.float64(0.08587746448017963), np.float64(0.08587746448017963), np.float64(0.08587746448017963)] refined yields [3.52820950e-11 2.57983173e-12] [3.31068758e-13 4.63230504e-12]
upper total yield coefficient 3.7861926744115393e-11
GENEALOGY PASS; repeated localization/rest reset not derived, no finite nonzero number attractor
genealogy sign certificate 10.0 [np.float64(0.0015876143239001563), np.float64(0.21078362735234574), np.float64(0.966142015278637), np.float64(0.0451115726126829)] [np.float64(0.01172236934188508), np.float64(0.01997789466588353), np.float64(0.0022871694946313137)]
genealogy sign certificate 100.0 [np.float64(0.004236453734593206), np.float64(0.25433604940747007), np.float64(0.9168637672364752), np.float64(0.06611796399226796)] [np.float64(0.03134530390965019), np.float64(0.054613344864947184), np.float64(0.008311235732270942)]
genealogy sign certificate 1000.0 [np.float64(0.009383477879034097), np.float64(0.7001225035658717), np.float64(0.7912534098496475), np.float64(0.07312014023114848)] [np.float64(0.07397667256165294), np.float64(0.1306072455199736), np.float64(0.05360030988046583)]
MONOTONICITY PASS (numerical coefficient signs)
"""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.special import erfc, roots_laguerre
raw=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(raw)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(line for line in raw.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not line.startswith(('Delta=','eta='))),s);assert 'Delta' not in s
idx=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
K=(s['D']@s['D']+s['Cbridge'])[np.ix_(idx,idx)];R=s['C']@s['Plinear'];w,U=np.linalg.eigh(K)
groups=[]
for i,v in enumerate(w):
    if not groups or abs(v-w[groups[-1][0]])>1e-8: groups.append([i])
    else:groups[-1].append(i)
B=[R@U[:,g] for g in groups];active=[i for i,b in enumerate(B) if np.linalg.norm(b)>1e-9];B=[B[i] for i in active];l=np.array([w[groups[i][0]] for i in active]);d=np.array([b.shape[1] for b in B]);H=[b@b.T for b in B]
N=s['N'];r=s['r'];theta=s['theta'];n=np.arange(N);sh=lambda q:r*r*(2-2*np.cos(q*theta-2*np.pi*n/N))
x=np.sqrt(l[:,None]+sh(1));ys=np.sqrt(np.array([18,16])[:,None]+sh(2));k=int(np.argmin(ys[0]));G=np.array([[[np.trace(P@(a*b))/4 for b in H] for a in H] for P in [s['P3'],s['P5']]])
assert G.min()>-1e-10;G=np.maximum(G,0)
# Each ordered decay channel contributes one first daughter; multiply by two.
pools=[];rates=[]
for S in range(2):
    M=ys[S,k]; rows=[]
    for i,j in np.ndindex(len(l),len(l)):
        for m in n:
            h=(k-m)%N;a,b=x[i,m],x[j,h]
            if M<=a+b or G[S,i,j]<1e-10:continue
            p=np.sqrt((M*M-(a+b)**2)*(M*M-(a-b)**2))/(2*M)
            width=G[S,i,j]*p/(4*np.pi*N*M*M)
            rows.append([i,m,p,width])
    a=np.array(rows);rate=a[:,3].sum();a[:,3]*=2/rate
    assert abs(a[:,3].sum()-2)<1e-12
    pools.append(a);rates.append(rate)
# Neutral pair annihilation, selected single native x+anti-x channel.
i,m=np.unravel_index(np.argmin(x),x.shape);M=ys[1,k];a=x[i,m];p=np.sqrt(M*M-a*a)
ev,V=np.linalg.eigh(s['P5']);v=V[:,ev>.5];T=[np.einsum('fa,fi,fj->aij',v,B[i],b) for b in B];C=np.stack([np.einsum('aiq,bjq->abij',t,t) for t in T]);internal=x[:,(k-m)%N]**2
amp=4/N*np.einsum('c,cabij->abij',1/(a*a-M*M-internal),C);sv=p*np.sum(amp**2)/16/(32*np.pi*M**3)
assert sv>0
pools.append(np.array([[i,m,p,1.]]));rates.append(np.inf)
print('active masses',l,'degeneracies',d,'k',k,'decay widths',rates[:2],'neutral pair sigma*v',sv,'pool sizes',[len(a) for a in pools])
# Ordered independent same-charge daughters; unpolarized product marginals.
# Polarization average is valid because each one-particle reduced matrix is
# replaced by its isotropic multiplet average (closure, not native theorem).
def kernel(A,B,S,endpoint=.5):
    i,m,p,w=A.T;i=i.astype(int);m=m.astype(int);j,h,q,z=B.T;j=j.astype(int);h=h.astype(int)
    i,m,p,w=i[:,None],m[:,None],p[:,None],w[:,None];j,h,q,z=j[None,:],h[None,:],q[None,:],z[None,:]
    a=x[i,m];b=x[j,h];E=np.sqrt(a*a+p*p);F=np.sqrt(b*b+q*q);Y=ys[S,(m+h)%N]
    c=(a*a+b*b+2*E*F-Y*Y)/(2*p*q);edge=np.abs(abs(c)-1)<1e-9
    support=np.where(edge,endpoint,(abs(c)<1).astype(float));c=np.clip(c,-1,1)
    va=p/E;vb=q/F;A2=va*va+vb*vb-2*va*vb*c
    # For allowed channels relative speed must be nonzero; threshold exceptions excluded.
    mat=G[S,i,j]*16/(N*d[i]*d[j]); pref=w*z*mat*2*np.pi/(4*E*F)/(4*p*q)*support
    assert np.min(A2[pref>0])>1e-14 if np.any(pref>0) else True
    return pref,np.maximum(A2,1e-30),va,vb,c

def integral(A2,va,vb,c,sigma,ra,rb,order):
    # Spatial overlap of normalized Gaussian densities integrated over t>=max(s,u).
    norm=(4*np.pi*sigma*sigma)**(-1.5);base=norm*sigma*np.sqrt(np.pi)/np.sqrt(A2)
    nodes,weights=roots_laguerre(order)
    def later(rate,vel,Bcoef):
        if np.isinf(rate):return np.ones_like(A2)
        out=np.zeros_like(A2)
        for z,w in zip(nodes,weights):
            delta=z/rate
            b=Bcoef*delta;cc=vel*vel*delta*delta
            out+=w*np.exp(-np.maximum(cc-b*b/A2,0)/(4*sigma*sigma))*erfc(b/(2*sigma*np.sqrt(A2)))
        return out
    if np.isinf(ra) and np.isinf(rb):return base
    if np.isinf(ra):return base*later(rb,va,va*va-va*vb*c)
    if np.isinf(rb):return base*later(ra,vb,vb*vb-va*vb*c)
    return base*(rb/(ra+rb)*later(ra,vb,vb*vb-va*vb*c)+ra/(ra+rb)*later(rb,va,va*va-va*vb*c))

def measure(sigma,order,delayed=True,endpoint=.5):
    out=np.zeros((2,3,3));local=np.zeros_like(out)
    for S in range(2):
        for i,j in np.ndindex(3,3):
            pref,A2,va,vb,c=kernel(pools[i],pools[j],S,endpoint)
            out[S,i,j]=np.sum(pref*integral(A2,va,vb,c,sigma,rates[i] if delayed else np.inf,rates[j] if delayed else np.inf,order))/2
            local[S,i,j]=pref.sum()/2
    assert np.max(abs(out-out.transpose(0,2,1)))<1e-10*max(1,out.max())
    return out,local
np.set_printoptions(precision=8)
for sigma in [10.,100.,1000.]:
    out,local=measure(sigma,48);fine,_=measure(sigma,96)
    print('sigma',sigma,'max quadrature relative error',np.max(abs(out-fine))/fine.max())
    for mix in [np.array([1.,0,0]),np.array([0,1.,0]),np.array([0,0,1.]),np.array([1.,1.,0]),np.array([1.,1.,1.])]:
        y=np.einsum('i,sij,j->s',mix,fine,mix);print('mix',mix,'yields',y,'odds',y[1]/y[0] if y[0]>0 else np.inf)
    if sigma==100.:
        prompt,_=measure(sigma,48,False);strict,_=measure(sigma,96,True,0.)
        print('delayed matrix',fine,'prompt matrix',prompt,'strict endpoint matrix',strict,'local angular matrix',local,sep='\n')
# Alternative: conditional prompt scaling independent of source width.
a,_=measure(10,16,False);b,_=measure(100,16,False);assert np.allclose(a,100*b,rtol=1e-12,atol=1e-15)
# Single-speed head-on Gaussian overlap direct quadrature crosscheck.
from scipy.integrate import quad
A2=.7**2;sig=10.;expected=(4*np.pi*sig*sig)**(-1.5)*sig*np.sqrt(np.pi/A2)
num=quad(lambda t:(4*np.pi*sig*sig)**(-1.5)*np.exp(-A2*t*t/(4*sig*sig)),0,np.inf,epsabs=1e-14)[0]
assert abs(num/expected-1)<1e-10
print('PASS: overlap formula, symmetry, prompt scaling; conditional dilute first-return, not closed attractor')
# Second route: normalized genealogy of separated recycling generations.
# This resets each new parent to rest and re-centers its packet; not autonomous
# NOV7. Number decreases quadratically at low density even if shape converges.
for sigma in [10.,100.,1000.]:
    Y,_=measure(sigma,192);A=Y[0,:2,:2];Bmat=Y[1,:2,:2]
    scale=Y.max();A=A/scale;Bmat=Bmat/scale
    coeff=[A[1,1],2*A[0,1]-Bmat[1,1],A[0,0]-2*Bmat[0,1],-Bmat[0,0]]
    roots=np.roots(coeff);real=sorted(float(z.real) for z in roots if abs(z.imag)<1e-9 and z.real>=0)
    def f(r):return (Bmat[0,0]+2*Bmat[0,1]*r+Bmat[1,1]*r*r)/(A[0,0]+2*A[0,1]*r+A[1,1]*r*r)
    def df(r):return (2*Bmat[0,1]+2*Bmat[1,1]*r-f(r)*(2*A[0,1]+2*A[1,1]*r))/(A[0,0]+2*A[0,1]*r+A[1,1]*r*r)
    for root in real:assert abs(f(root)-root)<1e-8
    ends=[]
    for start in [0.,.01,1.,10.,100.]:
        rr=start
        for _ in range(1000):rr=f(rr)
        assert abs(f(rr)-rr)<1e-9
        ends.append(rr)
    print('genealogy sigma',sigma,'fixed odds and slope',[(z,df(z)) for z in real],'starts converge',ends,'refined yields',Y[:,0,0],Y[:,1,1])
    print('upper total yield coefficient',np.sum(Y[:,:2,:2],axis=0).max())
print('GENEALOGY PASS; repeated localization/rest reset not derived, no finite nonzero number attractor')
for sigma in [10.,100.,1000.]:
    Y,_=measure(sigma,192);A=Y[0,:2,:2]/Y.max();Bmat=Y[1,:2,:2]/Y.max()
    positive=[A[1,1],2*A[0,1]-Bmat[1,1],A[0,0]-2*Bmat[0,1],Bmat[0,0]]
    deriv=[Bmat[0,1]*A[0,0]-Bmat[0,0]*A[0,1],Bmat[1,1]*A[0,0]-Bmat[0,0]*A[1,1],Bmat[1,1]*A[0,1]-Bmat[0,1]*A[1,1]]
    print('genealogy sign certificate',sigma,positive,deriv)
    assert min(positive)>0 and min(deriv)>0
print('MONOTONICITY PASS (numerical coefficient signs)')
