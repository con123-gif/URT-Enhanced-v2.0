# S2 — held-out phase-slip control with a conserved dark-plane rotation
20261209T160514Z. Conditional numerical application benchmark; manager / Exact Certification replay requested. No RH work or gate closure.

## Provenance and scope
Manager 151410Z report and 133500Z allocation assign S2 rotation after shared-strip work. Prior S1 150621Z public commit 1374a0adf481a7ccafc9da95cce4bc4f83c5a433 read and commit verified; 140058Z checkpoint also read. J1 155741Z active Euclidean ring leaves common gauge action and normalizable full state open. A2 152440Z report and clock.py propose a circle kinetic term with inertia g=(pi/e)^2 and establish standing-mode parametric instability for a few dark preparations. Here extend to held-out bright/dark joint dynamics and derive a global phase-slip exclusion criterion. Native NOV7 pinned blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, path research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py. Code executes geometry prefix only, dropping Delta/eta. AGENTS, STATE, RESEARCH_STATE, PROGRAMME and registry excerpts, seven Dec8 package report openings and Dec9 excitation report/replay README inspected. No historical application or lab claim assumed. Equal stripped unit portal gains, single winding, real fields, canonical time and rotor kinetic metric are additional premises, not a selected complete native action. No fitted constants, measured data or target insertion. This is phase-control simulation, not superconductivity, plasma or a laboratory experiment.

## Analytic result
Let z in R^50, y in R^8, d the phase offset and h=P^T[(Rz)^2]. K is vertex block of D^2+Cbridge, R=C Plinear, mu=(18,18,18,18,16,16,16,16). Energy per site:
E=(|z'|²+|y'|²+g(d')²+z^T K z+sum mu_a y_a²)/2 + g[(1-cos d)|z|²+(1-cos 2d)|y|²]+|h|²/4-y^T h.
Potential nonnegative by square completion (mu>=16 and 1/4-1/(2mu)>0).

Take orthonormal D1,D2 with K D_i=6D_i, R D_i=0. For z=x1 D1+x2 D2+z_perp, the portal ignores x and the angular stiffness multiplies the plane isotropically. Thus x_i''=-w(d)^2 x_i, w(d)^2=6+2g(1-cos d). This holds even with arbitrary non-dark z_perp and y in the same winding, including reciprocal backreaction. L=x1 x2'-x2 x1' is exactly conserved. Positivity of other energy and Cauchy-Schwarz/AM-GM give E >= (|x'|²+w(d)^2|x|²)/2 >= w(d)|L|. If E<sqrt(6+4g)|L|, a continuous orbit starting inside a phase well cannot reach d=pi modulo 2pi. Explicit bound: |wrapped d|<=acos(1-[(E/L)^2-6]/(2g)). Equality requires zero other energy and circular instantaneous motion. Above threshold does not prove slip. Time reversal preserves this sufficient bound; no attraction or selected hidden population follows. This is ordinary internal angular-momentum protection, not a unique golden mechanism.

Exact existence of dark plane: icosahedron even antipodal quotient adjacency J6-I6 gives 5-dimensional Laplacian E6; octahedron quotient 2(J3-I3) gives 2-dimensional E6. Both annihilate per-solid constants and dipoles, hence the bridge. Global even quadrupole map has rank at most five on the seven-dimensional space, giving at least two vectors annihilating R. Cube xyz is another E6 mode orthogonal to constants, dipoles and quadrupoles by sign parity. At least 3 dark dimensions. Numerical SVD gives exactly 3, not an exact upper-rank certificate. The theorem uses exact dark vectors; numerical residual checked separately.

## Held-out numerical benchmark
Seed 20261209, 12 draws of amplitude .65–3.2, initial angle -.6–.6, phase velocity -.2–.2, bright harmonic superpositions with alternating norms .35 and 1.2 and bright velocity norm .15. For each compare standing, ellipticity .6, circular 1 with identical bright state, rotor state and total energy; real fields have same zero U(1) charge. No feedback gain. 60 time units, phase slips at |d|>=pi, late wrapped RMS, conserved energy and L. Two Verlet resolutions, DOP853 on six predefined indices. All assertions passed locally. Standing 7/12 slip at both resolutions, other preparations zero; 11/12 elliptic and all 12 circular analytically protected. Median fine late RMS 1.040486622, .395582604, .262052692. Max protected excess over bound -0.029449765. Adaptive slip decisions agree, but unwrapped standing excursion magnitudes are chaotic and not trajectory-converged. No statistical generalization from designed ensemble. Same mechanism holds for generic central oscillator with positive spectator energy, no demonstrated advantage over ordinary angular-momentum stabilization.

## Reproduction
From repo root: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
Save exact Python below as benchmark.py; OPENBLAS_NUM_THREADS=1 python -u benchmark.py nov7.py. NumPy/SciPy. Floating last digits platform dependent.
No CI or independent manager replay yet.

## Manager register
S2-phase-protection: owner Native Computation; checker Exact Certification; dependencies A2 physical inertia, J1/B1 physical matter and clock/gauge action. Next executable test: multi-winding perturbations under same canonical extension, determine if global dark-plane angular momentum survives and if local holonomy slips remain bounded. Closure requires independent physical preparation/readout and phase trajectory test or derived bound for physically specified action. S1 common action, Gauss constraints, interacting 528-link Hessian/current pole and full vacuum remain open; resume shared strip resolution when common action available. No notification candidate. No original or RH source changed.

## Executed code
```python
"""S2 phase-slip benchmark of A2 rotor extension, not superconductivity.
Reproduce: OPENBLAS_NUM_THREADS=1 python benchmark.py nov7.py
"""
import sys,hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import eigh, null_space
from scipy.integrate import solve_ivp
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(l for l in raw.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),s)
g=s['r']**2
ix=[i for a in s['geom'].values() for i in range(a['offset'],a['offset']+a['V'])]
K=(s['D']@s['D']+s['Cbridge'])[np.ix_(ix,ix)]
P=np.column_stack([eigh(s['P'+str(j)])[1][:,-4:] for j in (3,5)])
R=s['C']@s['Plinear'];mu=np.repeat([18.,16.],4)
W=null_space(np.vstack([K-6*np.eye(50),R]),rcond=1e-11); assert W.shape[1]>=2
# Fix plane by projecting cube xyz and a seeded orthogonal vector.
a=s['geom']['cube']; D=np.zeros(50);D[a['v_offset']:a['v_offset']+a['V']]=np.prod(a['points'],axis=1);D/=np.linalg.norm(D)
rng=np.random.default_rng(20261209);D2=W@W.T@rng.normal(size=50);D2-=D*(D@D2);D2/=np.linalg.norm(D2);U=np.column_stack([D,D2]); print('dark dimension and residuals',W.shape[1],np.linalg.norm(K@U-6*U),np.linalg.norm(R@U))
assert np.linalg.norm(K@U-6*U)<1e-11 and np.linalg.norm(R@U)<1e-11

def force(z,y,d):
    f=z@R.T; h=(f*f)@P
    return (-z@K-2*g*(1-np.cos(d))[...,None]*z-((h-2*y)@P.T*f)@R,
            h-(mu+2*g*(1-np.cos(2*d))[...,None])*y,
            -np.sin(d)*(np.sum(z*z,axis=-1)+4*np.cos(d)*np.sum(y*y,axis=-1)))
def ledger(z,y,d,p,v,b):
    f=z@R.T;h=(f*f)@P
    E=.5*(np.sum(p*p+z*(z@K),axis=-1)+np.sum(v*v+mu*y*y,axis=-1)+g*b*b)+g*((1-np.cos(d))*np.sum(z*z,axis=-1)+(1-np.cos(2*d))*np.sum(y*y,axis=-1))+.25*np.sum(h*h,axis=-1)-np.sum(y*h,axis=-1)
    x=z@U;u=p@U;L=x[...,0]*u[...,1]-x[...,1]*u[...,0]
    return E,L
# Held-out initial preparations, predetermined seed and ranges. Real fields => Q=0.
# Each trial uses identical bright fields and exactly matched initial E across lambda.
rows=[];meta=[]
for j in range(12):
    amp=rng.uniform(.65,3.2); d=rng.uniform(-.6,.6); b=rng.uniform(-.2,.2)
    bright=s['Eglobal']@rng.normal(size=8);bright-=U@(U.T@bright);bright/=np.linalg.norm(bright);bright*= (.35 if j%2==0 else 1.2)
    brightp=s['Eglobal']@rng.normal(size=8);brightp-=U@(U.T@brightp);brightp*=.15/np.linalg.norm(brightp)
    w=np.sqrt(6+2*g*(1-np.cos(d))); Ed=.5*(np.sqrt(6)*amp*w)**2
    for lam in [0.,.6,1.]:
        A=np.sqrt(2*Ed/(w*w*(1+lam*lam)))
        z=bright+A*D;p=brightp+lam*w*A*D2;y=np.zeros(8);v=y.copy()
        rows.append((z,y,d,p,v,b));meta.append((j,lam))
z,y,d,p,v,b=[np.array(x) for x in zip(*rows)];E,L=ledger(z,y,d,p,v,b)
assert np.max(np.ptp(E.reshape(-1,3),axis=1))<1e-10
bound=np.full_like(E,np.pi); q=abs(L)>1e-12; arg=np.ones_like(E);arg[q]=1-((E[q]/L[q])**2-6)/(2*g);protected=q&(arg>-1);bound[protected]=np.arccos(np.clip(arg[protected],-1,1));assert np.all(abs(d)<=bound+1e-10)
print('held-out pairs',len(rows),'protected per ellipticity',protected.reshape(-1,3).sum(axis=0),'initial matched E error',np.max(np.ptp(E.reshape(-1,3),axis=1)))

def run(dt):
    z,y,d,p,v,b=[a.copy() for a in ziparrays]; f,h,t=force(z,y,d); maxd=abs(d);err=0.;ell=0.;sq=np.zeros_like(d);n=0;stride=round(.1/dt)
    for i in range(round(60/dt)):
        p+=dt*f/2;v+=dt*h/2;b+=dt*t/2;z+=dt*p;y+=dt*v;d+=dt*b;f,h,t=force(z,y,d);p+=dt*f/2;v+=dt*h/2;b+=dt*t/2
        maxd=np.maximum(maxd,abs(d))
        if (i+1)%stride==0:
            en,l=ledger(z,y,d,p,v,b);err=max(err,np.max(abs(en-E)/E));ell=max(ell,np.max(abs(l-L)/E))
            if (i+1)*dt>=40:
                sq+=np.angle(np.exp(1j*d))**2;n+=1
    assert err<.001 and ell<1e-10 and np.max(maxd[protected]-bound[protected])<.001
    return maxd,np.sqrt(sq/n),err,ell
ziparrays=(z,y,d,p,v,b); a=run(.004); c=run(.002)
print('Verlet dt=.004 and .002 energy errors, L errors',a[2:],c[2:]); print('trial lambda bound max_phase_coarse max_phase_fine late_rms_fine')
for i,(j,lam) in enumerate(meta):print(j,lam,*[round(x,8) for x in (bound[i],a[0][i],c[0][i],c[1][i])])
for l in range(3):
    m=np.arange(len(E))%3==l;print('ellipticity',l,'slips coarse/fine',np.sum(a[0][m]>=np.pi),np.sum(c[0][m]>=np.pi),'median late RMS fine',np.median(c[1][m]),'protected',np.sum(protected[m]))
print('max protected excess over bound fine',np.max(c[0][protected]-bound[protected]))
# Independent adaptive integration on fixed trial indices, not chosen by outcome.
for i in [0,2,15,17,30,32]:
    def rhs(t,x):
        z,y,d,p,v,b=x[:50],x[50:58],x[58],x[59:109],x[109:117],x[117];f,h,k=force(z,y,d);return np.r_[p,v,b,f,h,k]
    x=np.r_[z[i],y[i],d[i],p[i],v[i],b[i]];sol=solve_ivp(rhs,(0,60),x,rtol=2e-10,atol=1e-11,method='DOP853',t_eval=np.linspace(0,60,6001));assert sol.success
    o=sol.y.T; en,el=ledger(o[:,:50],o[:,50:58],o[:,58],o[:,59:109],o[:,109:117],o[:,117]);md=np.max(abs(o[:,58]));er=np.max(abs(en-E[i])/E[i]);le=np.max(abs(el-L[i])/E[i]);assert er<1e-7 and le<1e-7
    if protected[i]:assert md<=bound[i]+1e-7
    print('adaptive',i,'max phase',md,'slip',bool(md>=np.pi),'energy/L errors',er,le)
```

## Exact local stdout
```text
dark dimension and residuals 3 2.719469549783037e-15 1.1939914047232357e-15
held-out pairs 36 protected per ellipticity [ 0 11 12] initial matched E error 5.684341886080802e-14
Verlet dt=.004 and .002 energy errors, L errors (np.float64(4.654128487898026e-05), np.float64(2.9820101036191042e-15)) (np.float64(1.1744351658802409e-05), np.float64(4.690505504708417e-15))
trial lambda bound max_phase_coarse max_phase_fine late_rms_fine
0 0.0 3.14159265 33.07408267 31.31153995 1.47932874
0 0.6 1.24582423 0.7858509 0.78584064 0.3974069
0 1.0 0.25598481 0.22653332 0.22653505 0.15956593
1 0.0 3.14159265 0.70526979 0.70529536 0.39208644
1 0.6 1.46091096 0.38033505 0.38035833 0.24304817
1 1.0 0.63643943 0.26397386 0.26396285 0.18431428
2 0.0 3.14159265 0.52195712 0.52195726 0.29391444
2 0.6 1.46122996 0.52245038 0.52245137 0.3235942
2 1.0 0.63685468 0.52633487 0.52633605 0.36843161
3 0.0 3.14159265 1.5619617 1.56195981 0.65648857
3 0.6 1.90803653 1.14258673 1.14259004 0.61176623
3 1.0 1.09141589 0.55028677 0.55027371 0.34840962
4 0.0 3.14159265 7.72873 17.28238883 1.41217752
4 0.6 1.38440614 0.7430595 0.74306379 0.40193979
4 1.0 0.52939476 0.46371271 0.46371759 0.27405224
5 0.0 3.14159265 34.16174088 21.09066762 1.906561
5 0.6 1.53540346 0.76187701 0.76190193 0.39245493
5 1.0 0.72817914 0.57725736 0.5772743 0.40453248
6 0.0 3.14159265 65.04168308 103.7581519 1.6413822
6 0.6 1.34699296 0.69743892 0.69744878 0.42893542
6 1.0 0.46986671 0.44039505 0.44039883 0.30946143
7 0.0 3.14159265 0.61557493 0.61557008 0.33144652
7 0.6 3.14159265 0.69804478 0.69804191 0.41346546
7 1.0 1.67662138 0.68326192 0.68328175 0.42153904
8 0.0 3.14159265 0.29468673 0.29469059 0.1656471
8 0.6 1.31495297 0.27582121 0.27582281 0.17234094
8 1.0 0.41315582 0.26880204 0.26880153 0.18779699
9 0.0 3.14159265 14.12763583 27.67228208 1.61877196
9 0.6 1.63958731 0.69398779 0.69392469 0.39375831
9 1.0 0.84286936 0.18605976 0.18606343 0.12793528
10 0.0 3.14159265 20.47124901 14.48110455 0.66879572
10 0.6 1.35750955 0.84744741 0.8474463 0.42433686
10 1.0 0.4872243 0.40744911 0.40745735 0.17615302
11 0.0 3.14159265 102.5106555 39.17451853 1.78817356
11 0.6 1.39669564 0.69494699 0.6949166 0.35475716
11 1.0 0.54774695 0.35603626 0.35604289 0.25005314
ellipticity 0 slips coarse/fine 7 7 median late RMS fine 1.0404866220001434 protected 0
ellipticity 1 slips coarse/fine 0 0 median late RMS fine 0.3955826041459316 protected 11
ellipticity 2 slips coarse/fine 0 0 median late RMS fine 0.2620526916384086 protected 12
max protected excess over bound fine -0.029449765041018622
adaptive 0 max phase 32.63527782740698 slip True energy/L errors 3.3587305282803847e-09 8.070015797434798e-17
adaptive 2 max phase 0.22651678128946973 slip False energy/L errors 3.0478697168873046e-10 1.7996969094653522e-10
adaptive 15 max phase 32.78021874497898 slip True energy/L errors 2.5479528708466506e-09 7.473353263207451e-17
adaptive 17 max phase 0.577257788803363 slip False energy/L errors 7.594697347451567e-10 9.525555472494717e-11
adaptive 30 max phase 27.55141006265983 slip True energy/L errors 2.261237813505085e-09 5.601608616000758e-17
adaptive 32 max phase 0.40744753471532075 slip False energy/L errors 5.6238230279186e-10 1.9851809261716875e-10
```
