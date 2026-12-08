#!/usr/bin/env python3
"""
Independent audit: native spectator-induced clock kinetic response
2026-12-08T144308Z. Conditional constructive result, local execution;
manager review pending. No physical gate closure.
Reproduce: OPENBLAS_NUM_THREADS=1 python certificate.py /path/to/NOV7.py.
Python 3, numpy, scipy, mpmath. No fitted constants or target rail inputs.

PROVENANCE AND COORDINATION
Read AGENTS.md, STATE.md (dd68baf057d534da9f1b36a4f01bb2ca747f2c00),
opening RESEARCH_STATE.md, seven December 8 package reports and original
NOV7 source research_archive/2026-11-07_joint_interacting_native/
cathedral_constructed_joint_dynamics_2026_11_07.py (blob checked below).
Read manager 141634Z fe5146d953ec8a63a04e0f3e06b889fc8f4bb3c9,
strategy reset a71f2ea66c584b8d8457d9c64bd40f8c4f002653,
exact certification 7ccc5d0c12681c0d791600280667230eed98f1e5,
geometric transfer 0bb71b33fa4053b62b5c1833f3cbc5c5a259dc52,
energy exchange 6bb80eacfef4fb1d48e9305adab91e8a5238113b,
spectral normalization a484b3c072056e33c25df3aab752793f8eeaf488.
Manager already reproduced the portal overlap. His designated independent
audit was collective rotor/Gauss law; this run extends it with induced
clock dynamics. Prior private ZIP title search missed archives; seven
source packages and previous red-team attachment recovered. Full historical
novelty and CI replay not performed. No original or RH files changed.

PROOF AND CONSTRUCTIVE MECHANISM
Assume the external canonical quantum-time completion proposed by proof
integration and manager, specifically kinetic form
1/2 |dot z|^2+1/2 |dot y|^2 in dimensionless Euclidean time (not derived
from primitive chronology). Fix temporal gauge and prescribed uniform
ring link theta_j=Phi/N, N=24, varying in external time. No additional
physical Gauss projection or full gauge measure is claimed.
Exact NOV7 geometry K uses b1 b1^T on vertices, b2 b2^T on edges,
b2^T b2 on faces and Cbridge. Nonvertex 140-dimensional subspace is
invariant; the entire nonlinear portal and entropy depend only on
vertices and range(Uh) histories. Orthogonal 56 history complement is
invariant under Hbits. These spectators are exactly quadratic at
prescribed clock even with nonlinear retained fields. Separate positive
local stiffness and flat subspaces, invariant under uniform clock
histories; no fields deleted. 94 positive of 140 nonvertex (46 flat:
45 edge nulls plus common face constant); 54 positive of 56 history
complement (2 flat). All vertex and 8 coupled history modes and 48 flat
spectators remain explicit. Prior 45 count refers to edge nulls only;
full geometry has also a common face and common vertex constant.
This is not a new physical gauge quotient.

For each complex positive spectator stiffness lambda and q=1 or 2,
constant ring Fourier basis diagonalizes time-dependent stiffness:
kappa=lambda+2r^2(1-cos[(q Phi-2pi m)/N]), omega=sqrt(kappa), r=pi/e.
Complex oscillator gives effective action Tr log(-d_tau^2+kappa);
two real oscillators each half-log. Static energy is omega per mode.
Expand logdet to second order about constant Phi. With G(p)=1/(p^2+omega^2),
bubble integral int dp/(2pi) G(p)G(p+nu)=1/[omega(nu^2+4omega^2)]
by Fourier transform G(t)=exp(-omega|t|)/(2omega).
D(nu)=kappa''/(2 omega)-kappa'^2/[omega(nu^2+4omega^2)].
Primes denote Phi derivatives. D(0)=omega''.
Exact nonlocal quadratic dynamical increment:
D(nu)-D(0)=kappa'^2 nu^2/[4 omega^3(nu^2+4omega^2)].
Sum over all positive spectators and ring modes.
Leading induced inertia M(Phi)=sum kappa'^2/(16 omega^5) is positive
at every holonomy, 2pi-periodic, fixed by actual quadratic operators
within canonical-time completion. Sum sin^2=N/2, so each lambda
contributes between r^4 q^2/[8N(lambda+4r^2)^(5/2)] and
r^4 q^2/[8N lambda^(5/2)]. For lambda_min>0:
M/(1+nu^2/(4lambda_min)) <= [Dtot(nu)-Dtot(0)]/nu^2 <= M.
This provides induced slow holonomy kinetics without choosing a bare
coefficient in this conditional model. It does not determine whether a
bare term exists, native time normalization, or Gauss-constrained current.

REPAIR AND SELF-CONSISTENCY
Integrating flat spectators too makes M diverge at zero holonomy:
per complex zero local mode m=0 gives M~N/(4 r q |Phi|^3).
Retaining them explicitly repairs positive-spectator derivative expansion
uniformly without a mass regulator. Total leading coefficient 47*N/(4r).
Free rotor estimate 1/(2M)=32.60 is far above lowest positive spectator
pair threshold 1.748. A rotor quantized from the slow expansion alone
is not self-consistent. Exact nonlocal kernel or explicit spectator
dynamics is the alternative; at would-be rotor frequency effective
coefficient is only 2.08% of static inertia. Next include soft and
interacting vertex/history modes, derive electric/Gauss constraints
and kinetic time normalization from native dynamics. Do not identify
a=1/(2NM) as a physical constant.

Manager's confinement inequality follows by completing
||sqrt(a)Df+sqrt(b)R sin(Phi)cos(Phi)f||^2, using integration by parts
for cos(2Phi); Gauss-law integer flux minimization is algebraically
correct under its assumptions. This work shares assumed canonical time.
Reconstructed K/Hbits, 25 independent bubble quadratures, four Fourier
cutoff response checks, three direct coordinate-basis finite-time
determinant Hessians, 65 phases and four frequencies, three soft
asymptotic controls. All final assertions locally passed.
No external data, target Delta or desired coupling, no golden phase
selection, no nonlinear ground-state solution or physical gate closure.
Manager must independently audit before promotion.

EXACT FINAL STDOUT:
source SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd
spectators all, positive, flat [(140, 94, 46), (56, 54, 2)]
positive gap 0.7639320225002124 9.999999999999986
25 independent bubble quadratures max error 1.7763568394002505e-15
4 independent finite-time Fourier bubble max subtracted error 1.0737015920456172e-10
3 direct finite-time logdet Hessians max error 2.306481579512909e-09
uniform analytic inertia bounds 0.004506315517495271 0.09810970295302024
65-phase inertia min,max 0.01533717221461886 0.01533720645933379 periodicity error 6.938893903907228e-18 nu=.01 max relative deviation 7.753696384393827e-06
inertia at Phi=0,pi/2,pi 0.015337172214618864 0.015337189336978313 0.01533720645933379
soft Phi, Phi^3 M, leading coefficient 0.01 244.00218056430427 244.00218619989874
soft Phi, Phi^3 M, leading coefficient 0.005 244.0021851576043 244.00218619989874
soft Phi, Phi^3 M, leading coefficient 0.0025 244.0021908957289 244.00218619989874
free rotor estimate 1/(2M), lowest spectator pair threshold 32.60053372312122 1.7480640977952866
kernel/nu^2 at rotor estimate relative to M 0.020784490032034964
gapless sector retained explicitly; no time selection, full nonlinear vacuum or physical gate closure
ALL ASSERTIONS PASSED
"""
from pathlib import Path
import sys,hashlib
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigvalsh, null_space
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
# Only definitions needed for the native quadratic sector; remove unused rail assignments.
s=raw.decode().split('def history_source_solve')[0]
s='\n'.join(x for x in s.splitlines() if not x.startswith(('Delta=','eta=')))
g={};exec(compile(s,'native_nov7.py','exec'),g)
N,r=g['N'],g['r']; H=g['Hbits']; U=g['Uh']; K=g['Cbridge'].copy(); vertices=[]
for item in g['geom'].values():
    o,V,E,F=[item[x] for x in ('offset','V','E','F')]; b1,b2=item['b1'],item['b2'];vertices.extend(range(o,o+V))
    K[o:o+V,o:o+V]+=b1@b1.T
    K[o+V:o+V+E,o+V:o+V+E]+=b2@b2.T
    K[o+V+E:o+V+E+F,o+V+E:o+V+E+F]+=b2.T@b2
rest=np.setdiff1d(np.arange(190),vertices); W=null_space(U.T)
assert W.shape==(64,56)
assert np.linalg.norm(K[np.ix_(rest,vertices)])<1e-12
assert np.linalg.norm(U.T@H@W)<1e-12
assert abs(np.trace(K)-700)<1e-10 and abs(np.trace(H)-960)<1e-10
full=[eigvalsh(K[np.ix_(rest,rest)]),eigvalsh(W.T@H@W)]
assert all(x.min()>-1e-10 for x in full)
lam=[x[x>1e-8] for x in full]
print('source SHA256',hashlib.sha256(raw).hexdigest())
print('spectators all, positive, flat',[(len(x),len(y),len(x)-len(y)) for x,y in zip(full,lam)])
print('positive gap',*[float(x.min()) for x in lam])
# Uniform holonomy Phi, 24 ring internal, external canonical Euclidean time assumed.
def arrays(Phi,charge,eigs):
    ang=(charge*Phi-2*np.pi*np.arange(N))/N
    k=eigs[:,None]+2*r*r*(1-np.cos(ang)); d=np.broadcast_to(2*r*r*charge/N*np.sin(ang),k.shape)
    dd=np.broadcast_to(2*r*r*(charge/N)**2*np.cos(ang),k.shape)
    return np.sqrt(k),d,dd

def quantities(Phi):
    M=0.; Mlo=0.; Mhi=0.; K0=0.; e0=0.
    for q,l in enumerate(lam,1):
        w,d,dd=arrays(Phi,q,l)
        M+=np.sum(d*d/(16*w**5)); K0+=np.sum(dd/(2*w)-d*d/(4*w**3));e0+=w.sum()
        Mlo+=np.sum(r**4*q*q/(8*N*(l+4*r*r)**2.5)); Mhi+=np.sum(r**4*q*q/(8*N*l**2.5))
    return M,Mlo,Mhi,K0,e0

def subtracted_kernel(Phi,nu):
    return sum(np.sum(d*d*nu**2/(4*w**3*(nu**2+4*w*w))) for q,l in enumerate(lam,1) for w,d,_ in [arrays(Phi,q,l)])
# Quadrature independent of closed-form bubble. Positive masses avoid IR issue.
maxquad=0.
for w in [0.27,0.9,1.4,3.8,7.1]:
    for nu in [0.,.13,1.,4.,19.]:
        val,err=quad(lambda p:1/((p*p+w*w)*((p+nu)**2+w*w))/(2*np.pi),-np.inf,np.inf,epsabs=1e-12,epsrel=1e-12)
        expected=1/(w*(nu*nu+4*w*w)); maxquad=max(maxquad,abs(val-expected))
        assert abs(val-expected)<2e-11
print('25 independent bubble quadratures max error',maxquad)
# Independent finite periodic time Fourier bubble check for one native spectator mode.
# Spectral time derivative, cosine perturbation: Hessian per time and per amplitude = D(nu)/2.
w,d,dd=[float(a[0,2]) for a in arrays(.61,1,lam[0])]
T=40.; nt=512; p=2*np.pi*np.fft.fftfreq(nt,d=T/nt); G=1/(p*p+w*w)
errs=[]
for harmonic in [1,4,12,32]:
    nu=2*np.pi*harmonic/T
    discrete=(dd*G.sum()-d*d*np.dot(G,np.roll(G,harmonic)))/T
    expected=dd/(2*w)-d*d/(w*(nu*nu+4*w*w))
    # contact high-frequency truncation is O(1/pmax); compare the UV-convergent subtracted part.
    sub=d*d*(np.dot(G,G)-np.dot(G,np.roll(G,harmonic)))/T
    ex=d*d*nu*nu/(4*w**3*(nu*nu+4*w*w))
    errs.append(abs(sub-ex)); assert abs(sub-ex)<2e-9
print('4 independent finite-time Fourier bubble max subtracted error',max(errs))
# Direct logdet finite difference in the time-coordinate basis (finite cutoff).
nt=128; T=20.; t=np.arange(nt)*T/nt; p=2*np.pi*np.fft.fftfreq(nt,d=T/nt)
F=np.exp(2j*np.pi*np.outer(np.arange(nt),np.arange(nt))/nt)/np.sqrt(nt)
kin=(F*p**2)@F.conj().T; G=1/(p*p+w*w); a0=(.61-2*np.pi*2)/N
err=[]
for harmonic in [1,5,13]:
    c=np.cos(2*np.pi*harmonic*t/T); eps=.003
    def L(x):
        k=lam[0][0]+2*r*r*(1-np.cos(a0+x*c/N))
        return np.linalg.slogdet(kin+np.diag(k))[1]
    measured=(L(eps)+L(-eps)-2*L(0))/eps**2/T
    exact=(dd*G.sum()-d*d*np.dot(G,np.roll(G,harmonic)))/(2*T)
    err.append(abs(measured-exact)); assert abs(measured-exact)<5e-8
print('3 direct finite-time logdet Hessians max error',max(err))
# Audit global positivity, periodicity and low-frequency error bound.
ms=[]; maxper=0.; maxrel=0.
for Phi in np.linspace(0,2*np.pi,65):
    m,lo,hi,k0,e0=quantities(Phi); ms.append(m)
    assert 0<lo<=m<=hi
    maxper=max(maxper,abs(m-quantities(Phi+2*np.pi)[0]))
    for nu in [.01,.1,.5,2.]:
        v=subtracted_kernel(Phi,nu)/nu**2
        gap=min(x.min() for x in lam)
        assert m/(1+nu*nu/(4*gap))-1e-14<=v<=m+1e-14
        if nu==.01: maxrel=max(maxrel,abs(v/m-1))
print('uniform analytic inertia bounds',lo,hi)
print('65-phase inertia min,max',min(ms),max(ms),'periodicity error',maxper,'nu=.01 max relative deviation',maxrel)
print('inertia at Phi=0,pi/2,pi',*[quantities(p)[0] for p in [0,np.pi/2,np.pi]])
# Retain all flat fields: integrating them out at the zero-holonomy crossing
# would generate a divergent derivative expansion. q labels charges 1 and 2.
for Phi in [.01,.005,.0025]:
    msoft=0.; predicted=0.
    for q,x,y in zip([1,2],full,lam):
        w,d,_=arrays(Phi,q,np.array([0.])); count=len(x)-len(y)
        msoft+=count*d[0,0]**2/(16*w[0,0]**5)
        predicted+=count*N/(4*r*q)
    assert abs(msoft*Phi**3/predicted-1)<2e-6
    print('soft Phi, Phi^3 M, leading coefficient',Phi,msoft*Phi**3,predicted)
m0=quantities(0)[0]; gap=min(x.min() for x in lam)
print('free rotor estimate 1/(2M), lowest spectator pair threshold',1/(2*m0),2*np.sqrt(gap))
print('kernel/nu^2 at rotor estimate relative to M',subtracted_kernel(0,1/(2*m0))/(1/(2*m0))**2/m0)
print('gapless sector retained explicitly; no time selection, full nonlinear vacuum or physical gate closure')
print('ALL ASSERTIONS PASSED')
