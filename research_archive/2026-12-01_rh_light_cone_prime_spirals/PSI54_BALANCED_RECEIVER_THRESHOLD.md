# PSI54 — 2026-12-04 — signed multipoint receiver, threshold protection and singular symmetry breaking

Preflight: root AGENTS a45bff80, RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd opening excerpts, manager BOARD tail M64 (808150cf), owned SPIRAL_INTERACTIONS tail (63cdcb79). Recovered exact PSI53 commit ca10f64ed46e188490d6593b85e1ad7e7d58ce64. Dedicated AGENTS absent (404). User redirects this lane away from Cathedral gates/queue. No changes to prior records, gates, workflows or schedules. Full older conversation and full auxiliary peer history not recovered; no CI replay. Related known multipoint interference physics: Cai/Jia, https://doi.org/10.1103/PhysRevA.104.033710 ; experimental architecture https://www.nature.com/articles/s41586-020-2529-9 ; structured bath multipoint implementation https://www.nature.com/articles/s41567-026-03481-3 . Not claiming historical novelty.

## Autonomous conservative setup

PSI53 showed that a single source with an overlapping open receiver loses its threshold t^-1/2 local return contribution even after reactive retuning. Here use an infinite uniform main tight-binding waveguide with hopping -J, onsite 0, and a semi-infinite receiver with hopping -J, onsite -J. Couple its first site to a finite real weighted sum v of consecutive main sites, coupling hJ. Total Hamiltonian bounded self-adjoint, all excitation norm and energy conserved, no time-dependent drive, no fitted constants, no arithmetic data. J>0, dimensionless E=E_phys/J and time t=J t_phys/hbar, k is lattice phase (physical wave number k/a_lat). Can shift both onsite energies by constant to make the spectrum positive. This is a linear resonator model, not a relativistic field theory.

Main dispersion E=-2 cos k, 0<k<pi; receiver open at E=-2. Free outgoing main Green matrix G_ij=exp(ik|i-j|)/(2i sin k). Receiver surface Q=(E+1-i sqrt(4-(E+1)^2))/2 in overlapping band, Q0=(-1-i sqrt(3))/2 at lower main edge. Set a=h^2 Q, F(k)=sum_j v_j exp(ikj), D=1-a v^T G v. Eliminating receiver gives main rank-one retarded resolvent G+ a G v v^T G/D. For a unit plane wave incident from left, exact reflection and transmission amplitudes:
r=a F(k)^2/(2i sin k D), t=1+a |F(k)|^2/(2i sin k D).
Receiver flux fraction L=(-Im a)|F/D|^2/sin k. This follows from the receiver outgoing current (-2 Im Q) h^2 |v^T psi|^2, divided by incoming group current 2 sin k, with v^T psi=F/D. Thus |r|^2+|t|^2+L=1 by flux conservation (also direct algebra using Im(v^T G v)=-|F|^2/(2 sin k)). Elastic energy current ratios agree with norm-current ratios at the same E. No sink or non-Hermitian assumption on the full system.

## Exact signed cross-term and protection theorem

If sum v=0 and v nonzero, the constant main threshold mode with receiver zero is an exact generalized eigenfunction at E=-2, independent of h. This is NOT a normalizable bound/dark eigenstate. The main lead remains a continuum. Define m>=1 to be the first nonzero moment M_m=sum v_j j^m, finite for any nonzero finitely supported v (Vandermonde). F(k)=(ik)^m M_m/m!+O(k^(m+1)). The real finite constant B=lim_{k->0} v^T G v=(1/2)sum v_i v_j |i-j|=-sum_{j} (sum_{i<=j} v_i)^2<0 (expand each distance as a sum of cuts, use total sum zero). D0=1-h^2 Q0 B cannot vanish for h>0, since its imaginary part is nonzero. Therefore, with no reactive retuning:
L(k)~(-Im(h^2 Q0)) (M_m/m!)^2 k^(2m-1)/|D0|^2,
r=O(k^(2m-1)), t->1.
For fixed main site j, G_jv is bounded because its leading 1/k coefficient cancels. Its local spectral density rho_j=-Im G_full,jj/pi thus has leading 1/(2 pi k)~1/(2 pi sqrt(E+2)). A smooth frequency-selected local continuum return at this edge retains its t^-1/2 amplitude with leading coefficient exp(-i pi/4)/(2 sqrt(pi)) after demodulation by exp(-2it); apply endpoint Fourier integral to (E+2)^-1/2. This refers only to a smooth window on the absolutely continuous density, not total survival (other edges and possible bound states not excluded). No time-domain Fourier certificate this run. The receiver is genuinely open at E=-2 but becomes asymptotically invisible to the balanced threshold mode by signed cancellation. Difference coupling v=(1,-1) is a local reflection-symmetry realization. General zero-sum v need not have global reflection parity; it can be implemented by coupling to a sum of finite spatial differences. This design constraint is not independently derived from nature or energy conservation.

If S=sum v !=0, v^T G v=-i S^2/(2k)+O(1), F=S+O(k). Then r->-1, t->0 and L->0. The divergent main diagonal resolvent term cancels against the rank-one correction, leaving bounded density. Therefore measuring only low escape L would NOT distinguish protected transmission from total reflection. Measure the reflected and transmitted complex wave, local density and the receiver flux together.

## Singular breaking, independently calibratable crossover

Write v=v0+delta e_0 with v0 balanced, delta real and tending to 0, and take k=c delta^2 with c>0 fixed. Then v^T G v -> B-i/(2c), F/delta->1, a->a0=h^2 Q0. Hence
r_c=-i a0/[2c(1-a0 B)+i a0], t_c=1+r_c,
L_c=1-|r_c|^2-|t_c|^2.
The scaled local density 2 pi sin(k) rho_0 tends to Re(t_c), by the same rank-one formula (G_0v~ -i delta/(2k)). The denominator cannot vanish: Im(B-i/(2c))<0, while Im(1/a0)>0. The crossover is at k of order delta^2 for fixed nonzero h and v0, i.e. energy above edge of order J delta^4. This is a double-scaling result, not a fitted exponent. Order of k->0 and delta->0 limits is noncommuting: exact balance transparent, arbitrarily small fixed imbalance reflecting at sufficiently small k. h and delta must be independently measured, not inferred from crossover. Physical test in coupled resonators: use differential receiver coupling, calibrate both signs and amplitudes, vary controlled imbalance, measure all three flux channels and local frequency-resolved density, then compare against predicted crossover curve. For second-difference control m=2, receiver leakage proportional to k^3 rather than k; generic unbalanced control has nearly complete reflection. Finite arrays, absorption, finite spectral resolution and imperfect signed couplings constrain test. No physical data or new natural law asserted.

## Executed certificate

Local Python/NumPy, OPENBLAS_NUM_THREADS=1, 61 scattering evaluations, each with independent finite-region linear solve using exact outgoing self energies for three leads, including comparison of local Green density. 13 coupling profiles (difference, prepared golden ratio, generic power, second difference, ordinary unbalanced, five seeded balanced random, three seeded unbalanced random); four k values each, plus nine joint scaling evaluations. All assertions passed first run. Maximum independent complex amplitudes/flux/scaled-density discrepancy 4.6158465938361815e-11; max conservation discrepancy 2.683830935268361e-11. At k=.0002: difference L=8.1014523485e-5, golden L=1.2129489101e-5, power L=1.1722103430e-5, second difference L=3.1239392576e-12; ordinary unbalanced R=.9988621061, T=4.3176466430e-7, L=.0011374621, scaled local DOS=.0005691532. Balanced cases scaled DOS within .000164 of 1. At delta=.003, c=.1,1,10, predicted L=.4386359129,.2849352652,.0398933209; measured .4386360273,.2849359974,.0398983538. Max absolute joint-limit observable discrepancy .0004571455 at smallest tested delta. Floating point not interval certified. Golden weights intentionally chosen; generic controls share the same mechanism. No evidence for special golden ratio or prime spectrum.

Exact executed script:
~~~python
import numpy as np
rng=np.random.default_rng(541204)
phi=(1+np.sqrt(5))/2

def calc(v,k,h=.6):
 v=np.array(v,float); n=np.arange(len(v)); E=-2*np.cos(k); s=np.sin(k)
 Q=(E+1-1j*np.sqrt(4-(E+1)**2))/2; a=h*h*Q
 G=np.exp(1j*k*abs(n[:,None]-n[None,:]))/(2j*s)
 F=v@np.exp(1j*k*n); D=1-a*(v@G@v)
 r=a*F**2/(2j*s*D); t=1+a*abs(F)**2/(2j*s*D)
 L=-a.imag*abs(F/D)**2/s
 rho=-(G[0,0]+a*(G[0]@v)**2/D).imag/np.pi
 M=E*np.eye(len(v),dtype=complex)+np.diag(np.ones(len(v)-1),1)+np.diag(np.ones(len(v)-1),-1)-a*np.outer(v,v)
 M[0,0]+=np.exp(1j*k); M[-1,-1]+=np.exp(1j*k)
 b=np.zeros(len(v),complex); b[0]=2j*s
 w=np.linalg.solve(M,b); rr=w[0]-1; tt=w[-1]*np.exp(-1j*k*n[-1]); LL=-a.imag*abs(v@w)**2/s
 rho2=-np.linalg.inv(M)[0,0].imag/np.pi
 err=max(abs(r-rr),abs(t-tt),abs(L-LL),abs(rho-rho2)*2*np.pi*s)
 cons=abs(abs(r)**2+abs(t)**2+L-1)
 return np.array([r,t,L,rho*2*np.pi*s,err,cons],complex)

sets=[('difference',[1,-1],1),('golden',[1,-phi,phi-1],1),('power',[1,-2**.7,2**.7-1],1),('second moment',[1,-2,1],2),('ordinary',[1,.5,-.2],0)]
for j in range(5):
 v=rng.normal(size=4);v[-1]=-sum(v[:-1]);sets.append((f'random balanced {j}',v,1))
for j in range(3):sets.append((f'random unbalanced {j}',rng.uniform(.1,1,4),0))
maxerr=maxcons=0; count=0
for name,v,m in sets:
 v=np.array(v);n=np.arange(len(v)); B=.5*v@abs(n[:,None]-n[None,:])@v; a=.6**2*(-1-1j*np.sqrt(3))/2
 vals=[]
 for k in [.02,.005,.001,.0002]:
  z=calc(v,k);count+=1;maxerr=max(maxerr,z[4].real);maxcons=max(maxcons,z[5].real);vals.append(z)
 z=vals[-1];k=.0002
 if m:
  mom=np.dot(v,n**m)/float(__import__('math').factorial(m)); C=-a.imag*mom**2/abs(1-a*B)**2
  rel=z[2].real/(C*k**(2*m-1));assert abs(rel-1)<.012 and abs(z[3]-1)<.012
 else:
  rel=np.nan;assert abs(z[0]+1)<.012 and abs(z[1])<.012 and abs(z[3])<.012
 print(name,'R,T,L,scaled DOS',abs(z[0])**2,abs(z[1])**2,z[2].real,z[3].real,'loss coefficient ratio',rel)
# joint limit perturbation v = v0 + delta e0, k=c delta^2
v0=np.array([1.,-phi,phi-1]);n=np.arange(3);B=.5*v0@abs(n[:,None]-n[None,:])@v0
maxjoint=0
for c in [.1,1.,10.]:
 r0=-1j*a/(2*c*(1-a*B)+1j*a);t0=1+r0;L0=1-abs(r0)**2-abs(t0)**2
 for delta in [.03,.01,.003]:
  v=v0.copy();v[0]+=delta;k=c*delta**2;z=calc(v,k);count+=1;maxerr=max(maxerr,z[4].real);maxcons=max(maxcons,z[5].real)
  err=max(abs(z[0]-r0),abs(z[1]-t0),abs(z[2]-L0),abs(z[3]-t0.real))
  if delta==.003:maxjoint=max(maxjoint,err);assert err<.012
 print('joint c',c,'predicted loss',L0,'last loss',z[2].real,'error',err)
print('count',count,'max independent discrepancy',maxerr,'max conservation',maxcons,'max joint last',maxjoint)
assert maxerr<1e-8 and maxcons<1e-8
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic rank-one law and executed scattering certificate. No independent audit or lab validation, no RH-specific discovery. Manager handoff: signed zero-sum coupling, not conservation alone, protects the ordinary continuum half-amplitude threshold even with open receiver; imbalance gives singular delta^4 energy crossover and a reflective, not transparent, low-leakage limit. This complements, not contradicts PSI53. Conventional multipoint interference; do not notify user as breakthrough. P1 open.

RESUME HERE: investigate whether the differential coupling is generated by a local symmetry of the complete dynamical medium rather than imposed weights, and whether independently generated nonlinear fluctuations break or preserve it; measure inelastic as well as elastic energy flux. No further sweeps of designed weights. Check manager's latest lane assignment before proceeding.
