# PCE55 — longitudinal inertia opens additive four-wave bridges between multiplicative resonance sectors

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite-order coupling coefficient and resonance-support graph; numerical finite Galerkin evidence. P1/G1 OPEN. Manager audit requested. Continues PCE54 9240c0f2e347588b02517ec1b1abbbc65bab117a (commit diff inspected). AGENTS 8db0201d, BOARD 10d97b0b (M57 tail; cone lane retains action leakage), state d5399d3e, log 65e391bc, protocol ca67d897, continuity 61459cfd and CONE_ENERGY 66f5f61a inspected, last separate Cathedral CI summary 9ca10753 PASS at 2529a20 (not certification of this note). Historical auxiliary records not exhaustively recovered. No prior files, gates, schedules, registry or protected workflows modified. Related established literature on nonlinear longitudinal-transverse string coupling: https://doi.org/10.1006/jsvi.2000.3039 ; https://doi.org/10.1177/107754639500100304 ; https://doi.org/10.1121/1.2046787 . Abstracts/search excerpts inspected only; no literature-priority claim.

## Derivation from native dynamics
Use PCE54 scalar fixed-end Hamiltonian H=< (u_t^2+w_t^2+u_x^2+c^2(w_x+u_x^2/2)^2)/2 >, <f>=(2/pi) integral on [0,pi], nondimensional transverse speed 1, longitudinal speed c>1. No externally maintained pump. Equations u_tt-u_xx=c^2 d_x(u_x S), w_tt-c^2 w_xx=c^2 d_x(u_x^2)/2, S=w_x+u_x^2/2. Physical energy H conserved exactly in native finite Galerkin ODE; scalar polarization and leading geometric strain as in PCE54.

Prepare transverse slopes u_x=epsilon sum_i A_i cos(i x)cos(i t+theta_i)+O(epsilon^3) and order-epsilon^2 axial displacement/velocity on the particular forced solution (no homogeneous axial waves). Let f=u_x^2/epsilon^2 at leading order. Each spatial cos(Kx), temporal exp(i Omega t) coefficient f_K,Omega drives w_K,Omega/epsilon^2=-c^2 K f_K,Omega/[2(c^2 K^2-Omega^2)] for K>0. Therefore
 S_K,Omega/epsilon^2=-Omega^2 f_K,Omega/[2(c^2 K^2-Omega^2)].
K=0 has no w displacement channel, S_0,Omega/epsilon^2=f_0,Omega/2. Assume denominators for populated input pairs are nonzero. This is the exact forced second-order response, not an instantaneous elimination. Quasistatic axial elimination instead cancels every K>0 term and hence misses the distinct-mode effect below. No arbitrary couplings fitted.

Choose distinct positive indices a,b,d,k with k=b+d-a, k distinct from the three inputs. For the monomial A_a A_b A_d, the spatial and temporal signs that reach k coincide: +b,+d,-a. For each of the three pairings the shared spatial K=|Omega|>0; the alternative spatial K (sum instead of difference or vice versa) cannot reach k with the third input, since all four indices are positive and distinct. The relevant term of f from each pair has real cosine-product amplitude A_i A_j/2. The strain coefficient is -A_i A_j/[4(c^2-1)] times that pair's cosines, and multiplying the remaining slope contributes 1/4 to the spatial/temporal output. Thus the distinct-input contribution to the resonant forcing of u_k is
 F_k(t)=epsilon^3 [3 c^2 k/(16(c^2-1))] A_a A_b A_d cos(k t+theta_b+theta_d-theta_a).
Three pairings add coherently with the same sign, not cancel. Other repeated-input monomials may share the output; they are not part of this coefficient. For an initially empty target with no other resonant forcing, at t=2 pi L the leading result is
 v_k+i k u_k=epsilon^3 t [3 c^2 k/(32(c^2-1))] A_a A_b A_d exp(i(theta_b+theta_d-theta_a))+O(epsilon^5)
for fixed t and fixed finite Galerkin cutoff containing the needed pair and target modes. This follows by forced oscillator integration, since all other forcing frequencies are integers and their response with zero initial data returns to zero at this sampling time. Odd transverse/even axial parity in epsilon follows from invariance u->-u and prepared initial data; the finite polynomial ODE depends analytically on small initial amplitudes on a fixed finite time interval. This expansion is not uniform on epsilon^-2 times or as c approaches an axial resonance. If axial free waves are present, additional terms must be retained.

## Exact support-graph obstruction to multiplicative superselection
At c=5, PCE54 exact cubic ratios are 3/2. Quartet {1,4,8,11} has no pair of ratio 3/2 and no other signed triple (with repeated inputs) reaching 11, so its resonant forcing is entirely the above term. Vertex 11 is isolated in the cubic graph and initially empty. Thus the native dynamics does not preserve exact cubic graph components, even with no initial free axial pumps. The leading order target energy is epsilon^6 t^2 |3 c^2 k A_a A_b A_d/[32(c^2-1)]|^2 /2, hence relative to initial O(epsilon^2) energy the leakage is O(epsilon^4) at fixed t.
More generally, define hyperedges by nonzero distinct-input four-wave coefficients with all pairwise axial denominators nonresonant. At c=5 every quartet {1,2,j,j+1}, j>=4, is allowed (no pair ratio 3/2); {1,3,7,9} attaches vertex 3 as well. Therefore the union of these quartets is connected across ALL positive integers, even though the cubic graph has only finite components. The same construction works for any irrational c>1 because no nonzero integer K,Omega can satisfy cK=|Omega|. Connectivity means availability of additive resonant interactions, NOT ergodicity, actual long-time transport, or a closed autonomous quartic normal form in the presence of resonant cubic channels. The spectrum remains integer harmonic; arithmetic-specific protection is not established. Model is investigator-selected but no primes or zeta inputs were used.

## Executed certificate
Local Python/NumPy/SciPy, seed 551204; 80 explicit coefficient checks with independent random amplitudes/phases at c=5,7,sqrt(7),sqrt(2); 44 distinct-input coefficient checks via eight sign reversals each on the family of connected quartets at c=5,sqrt(7). All assertions passed. Nine full reciprocal finite Galerkin simulations, not a prescribed pump or envelope. Strain product quadrature chosen to exactly integrate the trigonometric polynomials; no forcing after t=0. Two epsilons .002,.001 in each of four controls; 4 fundamental cycles, N=12,M=16, plus N=24,M=32 repeat of equal-amplitude c=5. Equal, inverse square-root mode-number slope profile, random phase/amplitude and irrational speed controls. Power control varies slope amplitudes, not dispersion. Results (c, profile, epsilon, cutoff, complex ratio measured/predicted, absolute relative coefficient error, relative energy drift):
~~~
5 equal .002 12/16 1.0001603013+.0069467092i .00694855849 3.75033e-13
5 equal .001 12/16 1.0000447027+.0017366650i .00173724023 2.02283e-13
5 power .002 12/16 1.0001449403+.0093332830i .00933440837 2.52243e-13
5 power .001 12/16 1.0000445809+.0023332242i .00233365006 2.68452e-13
7 random .002 12/16 .9997402443+.0048965031i .00490338822 1.69087e-13
7 random .001 12/16 .9999373327+.0012244406i .00122604326 2.55351e-14
sqrt(7) random .002 12/16 1.0000212286+.0013547095i .00135487581 8.68885e-11
sqrt(7) random .001 12/16 1.0000054854+.0003386715i .00033871596 5.69631e-11
5 equal .002 24/32 1.0001783579+.0059075374i .00591022926 5.92859e-13
~~~
Max relative complex coefficient error .00933440837241565; max relative energy drift 8.688849639781893e-11; normalized two-cutoff complex discrepancy .0010393286367146805. Halving epsilon cuts coefficient residual about fourfold in all matched controls; no continuum convergence or long-time claim. Numerical evidence supports the finite-order prediction, not proof of RH.

Experimental discriminator: independently measure transverse and longitudinal wave speeds; initialize modes 1,4,8 with prescribed phases and slope amplitudes and prepare axial particular response, or measure and subtract free axial modes separately. At four fundamental periods, mode 11 velocity/quadrature should scale as epsilon^3, with phase theta4+theta8-theta1 and the independently predicted coefficient. In a quasistatic longitudinal model this distinct-mode term vanishes. Verify damping, dispersion, end stiffness, higher geometric terms and energy budget before attributing observed mixing to the derived mechanism. There is no lab validation. No new fundamental arithmetic law, so this is a private checkpoint rather than a discovery notification.

## Reproduction (executed OPENBLAS_NUM_THREADS=1 python pce55.py)
~~~python
import numpy as np
from collections import defaultdict
from scipy.integrate import solve_ivp
rng=np.random.default_rng(551204)
seeds=(1,4,8); target=11

def prepared(c,A,phase,indices=seeds,out=target,check=True):
    f=defaultdict(complex)
    for i,ai,pi in zip(indices,A,phase):
      for j,aj,pj in zip(indices,A,phase):
        for k in (abs(i-j),i+j):
          for a in (-1,1):
            for b in (-1,1):
              f[k,a*i+b*j]+=ai*aj*np.exp(1j*(a*pi+b*pj))/8
    w=defaultdict(complex); S={}
    for (k,o),v in f.items():
      if k:
        den=c*c*k*k-o*o
        assert abs(den)>1e-9
        w[k,o]=-c*c*k*v/(2*den)
        S[k,o]=-o*o*v/(2*den)
      else:S[k,o]=v/2
    # independent explicit convolution of cos modes and temporal Fourier coefficients
    P=defaultdict(complex)
    for (k,o),v in S.items():
      for i,ai,pi in zip(indices,A,phase):
        for j in (abs(k-i),k+i):
          for a in (-1,1):P[j,o+a*i]+=v*ai*np.exp(1j*a*pi)/4
    force=-2*c*c*out*P[out,out]
    expected=3*c*c*out*np.prod(A)*np.exp(1j*(phase[1]+phase[2]-phase[0]))/(16*(c*c-1))
    if check: assert abs(force-expected)<1e-11*max(1,abs(expected)),(force,expected)
    return w,expected,force

for c in (5.,7.,np.sqrt(7),np.sqrt(2)):
  for j in range(20):
    prepared(c,rng.uniform(.3,1.3,3),rng.uniform(-np.pi,np.pi,3))
print('80 coefficient checks passed')
# Walsh sign extraction isolates the distinct-input cubic monomial, even if
# other repeated-mode pathways have the same frequency.
from itertools import product
state=rng.bit_generator.state
for c in (5.,np.sqrt(7)):
  for idx,out in [((1,2,j),j+1) for j in range(4,25)]+[((1,3,7),9)]:
    A=rng.uniform(.3,1.3,3); p=rng.uniform(-np.pi,np.pi,3)
    mixed=0j
    for signs in product((-1,1),repeat=3):
      _,ex,actual=prepared(c,A*np.array(signs),p,idx,out,False)
      mixed+=np.prod(signs)*actual/8
    _,ex,_=prepared(c,A,p,idx,out,False)
    assert abs(mixed-ex)<1e-11*max(1,abs(ex)),(c,idx,out,mixed,ex)
print('44 distinct-input coefficient extraction checks passed')
rng.bit_generator.state=state

def native(c,A,phase,eps,N,M,cycles):
    w,F,_=prepared(c,A,phase)
    n=np.arange(1,N+1); m=np.arange(1,M+1)
    x=np.pi*(np.arange(4*(N+M))+.5)/(4*(N+M)); C=np.cos(n[:,None]*x); D=np.cos(m[:,None]*x); norm=2/len(x)
    z=np.zeros(2*(N+M)); u=z[:N]; v=z[N:2*N]; a=z[2*N:2*N+M]; b=z[2*N+M:]
    for i,ai,p in zip(seeds,A,phase):u[i-1]=eps*ai*np.cos(p)/i;v[i-1]=-eps*ai*np.sin(p)
    for (k,o),val in w.items():a[k-1]+=eps**2*val.real;b[k-1]+=eps**2*(1j*o*val).real
    def rhs(t,z):
      u,v,a,b=np.split(z,[N,2*N,2*N+M]); ux=(n*u)@C; ax=(m*a)@D; strain=ax+ux**2/2
      return np.r_[v,-n*n*u-c*c*n*norm*(C@(ux*strain)),b,-c*c*m*norm*(D@strain)]
    def energy(z):
      u,v,a,b=np.split(z,[N,2*N,2*N+M]);ux=(n*u)@C;ax=(m*a)@D
      return (v@v+b@b+(n*u)@(n*u)+c*c*norm*np.sum((ax+ux**2/2)**2))/2
    T=2*np.pi*cycles
    sol=solve_ivp(rhs,(0,T),z,t_eval=np.linspace(0,T,201),rtol=2e-10,atol=eps**3*1e-6,method='DOP853');assert sol.success
    last=sol.y[:,-1]; out=last[N+target-1]+1j*target*last[target-1]; pred=eps**3*T*F/2
    err=abs(out/pred-1); drift=max(abs(energy(q)/energy(z)-1) for q in sol.y.T)
    assert err<.055,(c,eps,N,err,out/pred)
    assert drift<1e-6,(c,eps,N,drift)
    print('native',c,A,eps,N,M,cycles,'ratio',out/pred,'error',err,'energy',drift,flush=True)
    return out,pred,err,drift

controls=[(5.,np.ones(3),np.zeros(3)),(5.,(np.array(seeds)/4)**(-.5),np.array([.3,-.4,.8])),(7.,rng.uniform(.5,1.2,3),rng.uniform(-np.pi,np.pi,3)),(np.sqrt(7),rng.uniform(.5,1.2,3),rng.uniform(-np.pi,np.pi,3))]
rows=[]
for c,A,p in controls:
  for eps in (.002,.001):rows.append(native(c,A,p,eps,12,16,4))
rows.append(native(5.,np.ones(3),np.zeros(3),.002,24,32,4))
print('max error',max(r[2] for r in rows),'max drift',max(r[3] for r in rows),'cutoff diff',abs((rows[0][0]-rows[-1][0])/rows[0][1]))
~~~

RESUME HERE: determine whether the connected four-wave network actually redistributes action over its slow nonlinear time scale, or whether signed interference/invariants or detuning preclude transport. First use irrational c bounded away from low-index axial resonances and derive the complete resonant quartic Hamiltonian (including 3-to-1 channels, repeated-mode terms and self-phase shifts); compare full native runs with normal form under matched time scaling. Do not infer dynamics from graph connectivity alone. Independent manager audit pending.
