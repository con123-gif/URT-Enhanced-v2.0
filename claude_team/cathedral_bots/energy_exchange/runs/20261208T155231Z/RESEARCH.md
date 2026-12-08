# NOV7: closed kinetic attractor, coherent portal null, and beam recycling fraction
2026-12-08T155231Z — conditional candidate for manager audit, not promoted.

## Source and scope
Original NOV7 `research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py` blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 is checked in the executable. Execute only original geometry prefix, omitting unused Delta and eta definitions. Actual vertex stiffness block of D²+Cbridge, source R=C Plinear, 24 covariant clock and Hbits 18/16 quartets. All seven specified Dec8 packages materialized; principal reports inspected. STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, opening RESEARCH_STATE 91e1c96fdf5cc470174397d83fde377bc05685fd, AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d. Library title search returned no matches; mounted prior 115004Z,125549Z,135100Z ZIPs accessible. Recovered intervening 145418Z public REPORT.md (24b885068c6485d4afd8eca612ffd1d3cd295603) during coordination: already has finite count microcanonical balance and exact count covariance. Current pooled thermodynamic ODE is a distinct continuum limit check, NOT a new equilibrium direction. Manager 151232Z dd7b1267feda287e4bb8429db08fbf855e1f6540; hidden selector 154319Z 46c46586e02dc387800c5bceefe3f01c3e52302b; source interactions 151653Z 93386d2b2f68e6b4d0e1218973d1dfb29ffbfa7f read. New constructive work is the analytic C5 portal-null preparation and direct decay return fraction on manager's beam support, not comprehensive history. No RH work.

## 1. Closed continuum kinetics and linear noise
Conditional external Lorentzian 3+1 dynamics, 24-clock internal, weak canonical complex cubic L_int=-g y* (Rx)^2+h.c., a common coupling divided out of time. This differs by a factor two in width from previous real-component convention for the same numerical symbol; no physical coupling normalization derived. Only positive-charge particles, dilute MB, active eigenspaces, rapid elastic momentum/branch/clock mixing. No prescribed flux or bath temperature. The original action does not derive this closure. Conservation of total energy and charge Q=n_v+2(n3+n5) is imposed by reaction stoichiometry and on-shell phase space; density and E/Q are initial data, not fitted or selected constants.

For native projected vertex tensor T_aij, G_s(i,j)=Tr(P_s[(R E_i R^T) elementwise (R E_j R^T)])/4. The clock rule k=m+n mod24 gives 1/sqrt(24). Ordered daughter sums and factor 1/2! yield Gamma_s(k)/g²=W_s(k)/(8pi), W=sum G sqrt(Kallen)/(24 M³). This convention takes canonical complex Lagrangian without a 1/2 kinetic factor. With dPi=d³p/[(2pi)^3 2E], two-body invariant integral is sqrt(Kallen)/(8pi M²). Direct integrated time-dilated forward rate coefficient A_s(T)=4 sum_k Gamma_s(k) M_s(k)^2 T K1(M_s(k)/T)/(2pi²), in units with g² divided out. On the delta function E_h=E_i+E_j the inverse product of MB factors has the same exp(-E_h/T); conjugate amplitudes have identical squares. Consequently F_s=A_s(z_v²-z_s) is net creation, where z_j=n_j/Z_j and Z_j=sum_modes d_j m² T K2(m/T)/(2pi²). n'=B F, B=[[-2,-2],[1,0],[0,1]]. Energy E=sum n_j e_j(T), e_j=-d_beta log Z_j, solves T uniquely since e'_j=Var_j/T²>0. T is a state variable inferred from E, not selected from an experiment. Numerics reconstruct 5915 ordered open channels. Three independent momentum quadratures check K1; inverse equality is analytical, not separate six-dimensional quadrature.

Entropy S=sum n_j(1-log(n_j/Z_j))+E/T obeys dS/dt=sum_s A_s(z_v²-z_s) log(z_v²/z_s)>=0. Along the charge plane gradient in x=(n3,n5) is log(z_v²/z_s); negative Hessian H=B^T[diag(1/n)+e e^T/(sum n Var)]B strictly positive. Equilibrium z_s=z_v², unique for given admissible E,Q since entropy strictly concave. For the tested E/Q>=3, all boundary mixtures have minimum energy below E, T is bounded away from zero and infinity, rates positive, and boundary flows point into simplex (or reach interior via decay then creation). Compactness and entropy monotonicity imply attraction to unique equilibrium under this ODE. Because every M5(k)<M3(k), Z5>Z3 at T>0: lighter sector dominates among histories independently of common gains. This reproduces preceding microcanonical direction by an independent closure, not a physical proof. A_s unequal can affect relaxation but not the odds.

At equilibrium let R*=A_s z_v², J=-diag(R*)H. This is similar to negative definite symmetric matrix; Gaussian system-size linear noise of independent forward/inverse jumps has diffusion 2diag(R*) per unit volume and stationary scaled covariance C=H^-1 solving JC+CJ^T+2diag(R*)=0. This is a local Gaussian approximation, not exact connected quantum correlations; exact finite classical count covariance was in 145418Z. Finite difference Jacobian agrees with analytic one within 1e-6 relative. Nine Radau runs from three inequivalent populations at each of E/Q=3,6,12, Q=.001 converge to independently solved equilibrium. Chosen initial data are arbitrary controls; p5=0.609005717,0.523839005,0.506311946. Maximum final relative population error 1.76e-7, exact Bessel energy audit <=3.86e-15 absolute; tiny negative entropy steps at roundoff. Integrator uses 1601-point log-spaced temperature spline for speed; direct Bessel energy re-evaluation at every output. Initial unsplined run timed out; subsequent full run passed. No physical clock or gain derived, no antiparticles/pair annihilation, no full momentum distribution evolution.

## 2. Different coherent construction from native C5 stabilizer
For any unit icosahedral vertex axis u, take real vertex quadrupole b_i=(vhat_i dot u)^2-1/3, normalize; take transverse dipole a_i=vhat_i dot t, t perpendicular to u from another vertex, normalize. They are orthogonal by inversion. Define x=(a+b)/sqrt(2), native 50-vector z=Eglobal Iico^T x so Plinear z=x exactly in the shared 3+5 image. Then P5(Cx)^2=0 by symmetry: (Ca)^2 transforms in Sym²(3)=1+5 and cannot contain hidden 4; (Cb)^2 is C5 invariant whereas restriction of the A5 quartet to C5 has no invariant line (character -1 on each nonidentity rotation); cross term is inversion odd and P5 even. P3 only receives cross term. Native direct calculation across all 120 oriented axis/transverse-vertex preparations gives squared P3 gain 1.13665631459994–1.13665631459996 and P5 leakage <2.41e-15. This is a parameter-free geometric family of prepared profiles (not selected state), distinct from momentum-detuned beam. It selects P3 at the instantaneous portal without a relative gain. But free NOV7 vertex acceleration Kz at rest gives a nonzero second derivative of P5 source, 0.0422–0.0814; it is not dynamically invariant under the free action. The native clock is not included in this static preparation. Next repair: use the portal-null constraints as a variational search for invariant manifolds of the full nonlinear Galerkin dynamics, with conserved charge and energy; derive a dynamically stable preparation rather than externally impose one. No target numbers used.

## 3. Direct scattering leakage from manager's beam
At k=18 and parent at rest, integrate all open native modes. Manager's coherent mixed beam uses daughter clock m=n=9 and branches 0,1, particular polarizations and narrow directions. Even accepting ALL polarizations and solid angles in those branches gives at most 0.0833553994 of P3 decay events and 0.000702970637 of P5 decay events. Same-clock inclusive fractions 0.144277618 and 0.176658314. Weighted daughter speed 0.534769788 and 0.506737229. Thus the bare spontaneous decay process predominantly leaves the prepared support; an actual regenerative mechanism needs coherent stimulated/inverse returns or spatial recycling, not perfect recycling by assumption. These probabilities are quartet averages; a particular prepared polarization may differ, so bounds apply to the mixed quartet population, not every pure polarization. Narrow solid angles further reduce these fractions for isotropic scalar decay. No scattering/escape boundary chosen. This complements manager 151232Z and sibling 154319Z, not a measurement or identification with hidden density.

Next: use polarization-resolved tensor and momentum/clock conserving finite wavepacket transport to compute stimulated returns and feed the C5 null construction into the Galerkin solver. Need actual physical time, normalization, reservoir preparation, pair annihilation and coherent backreaction. No independent reproduction/CI or gate closure. No changes to original sources or schedules.

Reproduce: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > /tmp/nov7.py; OPENBLAS_NUM_THREADS=1 python -u certificate.py /tmp/nov7.py. Python numpy scipy git. Exact captured results.txt. Local sandbox only.


Executed code blob SHA-1: `19748da93dd2c27caf68dee660f9bbd54a37c45f` (git hash-object). Save the following as `certificate.py`.

```python
"""Conditional NOV7 closed kinetic construction, not a native time derivation.
Run: OPENBLAS_NUM_THREADS=1 python certificate.py /path/to/original/nov7.py
Requires numpy scipy git. All densities/energies in unspecified native mass units.
"""
import numpy as np
from scipy.special import kn, kve
from scipy.optimize import brentq
from scipy.integrate import solve_ivp, quad
from scipy.interpolate import CubicSpline
from pathlib import Path
import subprocess,sys
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
raw=p.read_text().split('# For any 50-component complex vertex scalar')[0]
ns={};exec(compile('\n'.join(l for l in raw.splitlines() if not l.startswith(('Delta=','eta='))),str(p),'exec'),ns)
assert 'Delta' not in ns and 'eta' not in ns
D=ns['D']; K=D@D+ns['Cbridge']; idx=[i for g in ns['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
R=ns['C']@ns['Plinear']; w,U=np.linalg.eigh(K[np.ix_(idx,idx)]); groups=[]
for i,a in enumerate(w):
    if not groups or abs(a-w[groups[-1][0]])>1e-8: groups.append([i])
    else: groups[-1].append(i)
b=[]
for g in groups:
    X=R@U[:,g]; H=X@X.T
    if np.trace(H)>1e-10: b.append((w[g[0]],len(g),H))
l=np.array([x[0] for x in b]); d=np.array([x[1] for x in b]); assert len(b)==8
Gs=np.array([[[np.trace(P@(H*J))/4 for _,_,J in b] for _,_,H in b] for P in [ns['P3'],ns['P5']]])
assert Gs.min()>-1e-11; Gs=np.maximum(Gs,0)
N=ns['N']; m=np.arange(N); r=ns['r']; theta=ns['theta']; sh=lambda q:r*r*(2-2*np.cos(q*theta-2*np.pi*m/N))
a=np.sqrt(l[:,None]+sh(1)); M=np.sqrt(np.array([18,16])[:,None]+sh(2)); W=np.zeros_like(M); counts=np.zeros_like(M,dtype=int)
for s in range(2):
    for k in m:
        for j in m:
            x=a[:,j,None]; y=a[None,:,(k-j)%N]; mass=M[s,k]; ok=(mass>x+y)&(Gs[s]>1e-12)
            W[s,k]+=np.sum(Gs[s][ok]*np.sqrt(((mass**2-(x+y)**2)*(mass**2-(x-y)**2))[ok]))/(N*mass**3)
            counts[s,k]+=ok.sum()
assert np.all(W>0)
# For L_int=-g y* x^2+h.c. with canonical complex fields, ordered final state sum includes 1/2!.
# All rates here divided by common g^2; g is NOT derived. Positive charge only, dilute MB, fast elastic mixing.
Gamma=W/(8*np.pi)
ms=[a.ravel(),M[0],M[1]]; ds=[np.repeat(d,N),np.full(N,4),np.full(N,4)]
print('active branches',len(b),'ordered channels total',counts.sum(axis=1),'rest width/g^2 min,max',[(float(v.min()),float(v.max())) for v in Gamma])
# Z per volume for one unit fugacity; e=-d_beta log Z, variance=d_beta^2 log Z.
def thermo(T):
    Z=[]; E=[]; V=[]; modeZ=[]
    for mass,deg in zip(ms,ds):
        x=mass/T; ratio=kve(1,x)/kve(2,x); z=deg*mass**2*T*kn(2,x)/(2*np.pi**2)
        # derivative of K1/K2: R'=R^2+3R/x-1
        ee=3*T+mass*ratio; vv=T*T*(3-x*x*(ratio*ratio+3*ratio/x-1))
        zz=z.sum(); assert zz>0
        en=np.dot(z,ee)/zz; var=np.dot(z,vv+(ee-en)**2)/zz
        Z.append(zz); E.append(en); V.append(var); modeZ.append(z)
    return np.array(Z),np.array(E),np.array(V),modeZ
# Check integrated forward phase space against direct momentum integral including time dilation.
for s,k,T in [(0,0,.7),(1,13,1.4),(1,23,3.)]:
    mass=M[s,k]; v=quad(lambda p:p*p*np.exp(-np.hypot(p,mass)/T)*mass/np.hypot(p,mass),0,np.inf,epsabs=1e-12)[0]
    assert abs(v/(mass*mass*T*kn(1,mass/T))-1)<1e-9
print('3 time dilation quadratures passed')
def direct_coeff(T):
    Z,e,V,zs=thermo(T)
    A=np.array([np.dot(zs[s+1],Gamma[s]*kve(1,M[s]/T)/kve(2,M[s]/T)) for s in range(2)])
    return np.r_[np.log(Z),e,V,np.log(A)]
# Interpolate smooth thermodynamic integrals for ODE speed only; audit direct quadratures below.
TT=np.geomspace(.03,20,1601); table=CubicSpline(TT,np.array([direct_coeff(t) for t in TT]),axis=0)
def coeff(T):
    v=table(T); return np.exp(v[:3]),v[3:6],v[6:9],np.exp(v[9:])
Q=.001 # independent dilute test density; not a selected physical density
B=np.array([[-2.,-2.],[1.,0.],[0.,1.]])
assert np.all(np.array([1,2,2])@B==0)
def state(x): return np.r_[Q-2*np.sum(x),x]
def T_at(n,E):
    return brentq(lambda T:np.dot(n,coeff(T)[1])-E,.03,20,xtol=2e-12)
def flux(n,T):
    Z,e,var,A=coeff(T); f=n/Z
    return A*(f[0]**2-f[1:]),A,Z,e,var
# Entropy density at fixed energy; derivative w.r.t x is log(f0^2/fs).
def entropy(n,T,E):
    Z=coeff(T)[0]; return np.dot(n,1-np.log(n/Z))+E/T
# Independent equilibrium solve using charge and energy constraints.
def eq(T):
    Z,e,_,_=coeff(T); z=2*Q/(Z[0]+np.sqrt(Z[0]**2+8*Q*sum(Z[1:])))
    n=Z*np.array([z,z*z,z*z]); return n,np.dot(n,e)
for energy_per_charge in [3.,6.,12.]:
    E=Q*energy_per_charge; Te=brentq(lambda T:eq(T)[1]-E,.03,20); ne=eq(Te)[0]; F,A,Z,ee,V=flux(ne,Te); assert np.max(abs(F))<1e-15
    # entropy Hessian on conserved charge+energy slice; inverse gives Gaussian covariance*volume.
    H=B.T@(np.diag(1/ne)+np.outer(ee,ee)/np.dot(ne,V))@B
    Rstar=A*(ne[0]/Z[0])**2; J=-np.diag(Rstar)@H; C=np.linalg.inv(H)
    assert np.linalg.eigvalsh(H).min()>0 and np.max(np.linalg.eigvals(J).real)<0
    assert np.linalg.norm(J@C+C@J.T+2*np.diag(Rstar))<1e-14
    def rhs(t,x):
        n=state(x); T=T_at(n,E); return flux(n,T)[0]
    # Use small independent central differences relative to tiny equilibrium populations.
    Jfd=np.column_stack([(rhs(0,ne[1:]+np.eye(2)[j]*ne[j+1]*1e-4)-rhs(0,ne[1:]-np.eye(2)[j]*ne[j+1]*1e-4))/(2*ne[j+1]*1e-4) for j in range(2)])
    assert np.linalg.norm(Jfd-J)/np.linalg.norm(J)<1e-6
    print('E/Q',energy_per_charge,'T',Te,'p5 among histories',ne[2]/sum(ne[1:]),'history densities',ne[1:],'eigenvalues/g^2',np.linalg.eigvals(J),'Gaussian corr',C[0,1]/np.sqrt(C[0,0]*C[1,1]))
    duration=32/min(-np.linalg.eigvals(J).real)
    for fractions in [[.05,.02],[.30,.01],[.01,.30]]:
        x0=Q*np.array(fractions); sol=solve_ivp(rhs,(0,duration),x0,method='Radau',rtol=2e-8,atol=1e-15,t_eval=np.linspace(0,duration,101)); assert sol.success
        nsim=np.array([state(x) for x in sol.y.T]); assert np.min(nsim)>0
        ts=np.array([T_at(n,E) for n in nsim]); ss=np.array([entropy(n,t,E) for n,t in zip(nsim,ts)])
        energy_error=max(abs(np.dot(n,thermo(t)[1])-E) for n,t in zip(nsim,ts)); err=np.max(abs(nsim[-1]-ne)/ne)
        assert energy_error<1e-11 and np.min(np.diff(ss))>-1e-12 and err<1e-6
        print(' initial',fractions,'T0',ts[0],'max energy error',energy_error,'min entropy step',np.min(np.diff(ss)),'final relative error',err)
print('ALL ASSERTIONS PASSED')
# Different constructive route: a C5-zonal quadrupole plus transverse dipole
# sources P3 but exactly nulls P5 at the instantaneous NOV7 portal.
pts=ns['ico']['points']; unit=pts/np.linalg.norm(pts,axis=1)[:,None]; Cface=ns['C']; P3=ns['P3']; P5=ns['P5']; Iico=ns['Iico']; Eg=ns['Eglobal']
leaks=[]; gains=[]; dyn=[]
for axis in unit:
    bq=(unit@axis)**2-1/3; bq/=np.linalg.norm(bq)
    # a transverse dipole defined by projecting one other native vertex.
    for v in unit:
        t=v-axis*np.dot(v,axis)
        if np.linalg.norm(t)<1e-8: continue
        ad=unit@t; ad/=np.linalg.norm(ad)
        x=(ad+bq)/np.sqrt(2); v50=Eg@(Iico.T@x)
        assert np.linalg.norm(ns['Plinear']@v50-x)<1e-12
        f=(R@v50)**2; h3=P3@f; h5=P5@f
        leaks.append(np.linalg.norm(h5)); gains.append(np.linalg.norm(h3)**2)
        # K does not generally preserve the selected portal profile.
        acc=K[np.ix_(idx,idx)]@v50
        dyn.append(np.linalg.norm(P5@(2*(R@v50)*(R@acc))))
assert max(leaks)<1e-12 and min(gains)>1e-6
print('coherent C5-zonal pump',len(gains),'P3 squared gain range',min(gains),max(gains),'P5 leakage max',max(leaks),'P5 second derivative magnitude at rest range',min(dyn),max(dyn))
print('COHERENT PORTAL ASSERTIONS PASSED')
# Manager's coherent beam support is k=18, m=n=9, branches 0,1.
# Branch-integrated leakage is a lower bound on leakage out of a narrow beam.
for s in range(2):
    k=18; mass=M[s,k]; weights=[]; speed=[]
    for j in m:
        x=a[:,j,None]; y=a[None,:,(k-j)%N]; ok=(mass>x+y)&(Gs[s]>1e-12)
        rad=(mass**2-(x+y)**2)*(mass**2-(x-y)**2)
        q=np.zeros_like(rad); q[ok]=np.sqrt(rad[ok])/(2*mass)
        g=Gs[s]*2*q/(N*mass**2); weights.append(g)
        speed.append(2*q/(mass+(x*x-y*y)/mass))
    weights=np.array(weights); speed=np.array(speed); assert abs(weights.sum()-W[s,k])<1e-12
    retain=(weights[9,0,1]+weights[9,1,0])/weights.sum(); clock=weights[9].sum()/weights.sum()
    print('beam rest-decay sector',s,'same clock fraction',clock,'same mixed branch+clock fraction',retain,'weighted daughter speed',np.sum(weights*speed)/weights.sum())
    assert 0<=retain<=clock<=1
```

## Exact local stdout

```text
active branches 8 ordered channels total [3684 2231] rest width/g^2 min,max [(0.00732830550622997, 0.009192017487775556), (0.0005531041208868643, 0.0006151910504264944)]
3 time dilation quadratures passed
E/Q 3.0 T 0.44904528665591986 p5 among histories 0.609005717037696 history densities [1.12674523e-08 1.75499826e-08] eigenvalues/g^2 [-0.00677116 -0.00051293] Gaussian corr -7.168379710795497e-05
 initial [0.05, 0.02] T0 0.46757853350313927 max energy error 3.856723967965436e-15 min entropy step -3.469446951953614e-18 final relative error 1.3450262321837495e-10
 initial [0.3, 0.01] T0 0.5789685318244889 max energy error 3.749171112454874e-15 min entropy step -1.734723475976807e-18 final relative error 2.681085911901058e-11
 initial [0.01, 0.3] T0 0.6153440680106038 max energy error 3.6550623638831325e-15 min entropy step -3.469446951953614e-18 final relative error 3.286220740498839e-10
E/Q 6.0 T 1.5299762462908209 p5 among histories 0.5238390047024508 history densities [4.31685438e-10 4.74910109e-10] eigenvalues/g^2 [-0.00516299 -0.00037833] Gaussian corr -3.3489225669202748e-06
 initial [0.05, 0.02] T0 1.6604355627069503 max energy error 3.2803620930721422e-15 min entropy step -3.469446951953614e-18 final relative error 2.673833585957094e-09
 initial [0.3, 0.01] T0 2.317198106826355 max energy error 3.279494731334154e-15 min entropy step -3.469446951953614e-18 final relative error 3.1944381194679424e-09
 initial [0.01, 0.3] T0 2.34621867757671 max energy error 3.2803620930721422e-15 min entropy step -3.469446951953614e-18 final relative error 1.1371221792758453e-08
E/Q 12.0 T 3.714437794090075 p5 among histories 0.5063119456846731 history densities [3.20413607e-11 3.28606769e-11] eigenvalues/g^2 [-0.00336465 -0.00024217] Gaussian corr -2.3043934227463223e-07
 initial [0.05, 0.02] T0 4.006163885821707 max energy error 2.1510571102112408e-15 min entropy step -6.938893903907228e-18 final relative error 1.7872572753572927e-08
 initial [0.3, 0.01] T0 5.458306674843616 max energy error 2.8709673527416157e-15 min entropy step -1.3877787807814457e-17 final relative error 1.1027614446850743e-08
 initial [0.01, 0.3] T0 5.476599075096654 max energy error 2.6107588313450947e-15 min entropy step -6.938893903907228e-18 final relative error 1.751245630131966e-07
ALL ASSERTIONS PASSED
coherent C5-zonal pump 120 P3 squared gain range 1.1366563145999447 1.1366563145999535 P5 leakage max 2.409919909389651e-15 P5 second derivative magnitude at rest range 0.04220388107165664 0.08134708181145538
COHERENT PORTAL ASSERTIONS PASSED
beam rest-decay sector 0 same clock fraction 0.1442776181216942 same mixed branch+clock fraction 0.08335539937397567 weighted daughter speed 0.5347697877993974
beam rest-decay sector 1 same clock fraction 0.1766583137412123 same mixed branch+clock fraction 0.0007029706367259695 weighted daughter speed 0.5067372294583575
```
