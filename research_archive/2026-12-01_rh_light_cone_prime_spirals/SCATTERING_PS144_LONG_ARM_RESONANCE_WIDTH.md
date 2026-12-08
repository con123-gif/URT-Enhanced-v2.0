# PS144 — Long-arm resonance widths are geometry-selected, not fixed by cutoff
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped analytic result and local numerical certificate); P1/G1 OPEN. Manager independent audit requested. No literature novelty claim.

Continuity: root AGENTS, continuity protocol, research state/log/protocol excerpts, SCATTERING.md tail, BOARD tail through M156 and full PS143 read on newtons-cathedral. PS143 commit f465c80ba2a55bf136494a82e5dbab9ba0de4348 establishes point-junction reciprocal scattering on two massive strings, not complex poles. PS142 commit 7c7191c0fecf4b92666a503e26fbb7f25a95e2ea derives point spring from continuum slab. This follows PS143 RESUME HERE, rather than redoing the older main-record eigenbranch torque assignment (still present in M156; manager may reconcile). No complete historical transcript, auxiliary archive sweep or native CI readback. No old files, gates, registry, workflows or schedules changed.

## Physical model and actual outgoing poles
Use PS143 model unchanged: equal tension/density strings, independently calibrated wave speed c and length Rc, common restoring cutoff c/(2Rc), two identical point spring couplers g>0 (dimensionless integrated difference stiffness), arms of length Rc(m+d/2), Rc(m-d/2). Positive conserved wave+spring energy; open leads carry energy away. The cutoff is imposed, not generated. Dimensionless frequency omega=omega_phys Rc/c, q=sqrt(omega^2-1/4) on the outgoing continuation from q>0; time convention exp(-i omega t). Let a=d/(2m), |a|<1, z=mq. The single-junction reflection in common/difference basis is diag(0,j), j=g/(2iq-g); internal propagation has diagonal p=exp(iz)cos(az). An outgoing homogeneous solution satisfies A=r P B, B=r P A, i.e. determinant 1-j^2 p^2=0. Equivalently, for q!=0 and 2iq!=g,
    exp(iz) cos(az) = s(1-2iz/(gm)), s=+1 or -1.     (1)
At a simple root the measured difference-channel transmission T_dd=(1+j)^2 p/(1-j^2 p^2) has nonzero numerator, so the pole is not a spurious phase feature or canceled singularity. Real q>0 gives |j|<1 and |p|<=1; there are no real positive poles. The threshold root q=0 is excluded. For the roots here Re q>0, Im q<0; take omega near +1/2. Amplitude pole decay Gamma=-Im omega; isolated energy ringdown rate 2Gamma, in physical units multiply either by c/Rc. Branch cuts, other poles and excitation overlap can prevent a single exponential from describing the whole time trace. This is an open point model, not exact modular surface or finite slab pole convergence.

## Three scaling laws
1. Near equal arms, fixed n>=1, q close to n pi/m, d=o(m), fixed g>0. Choose s=(-1)^n. In the local logarithm branch,
    i(m+2/g)q = i n pi + [2/g^2+d^2/8]q^2 + O(q^3/g^3+(qd)^4).
Let M=m+2/g and C=2/g^2+d^2/8. The root exists and is simple for large m: in z variables analytic implicit function at (z,1/m,a^2)=(n pi,0,0) has derivative i(-1)^n, so nearby unique branch. More explicitly with e=1/m, u=a^2, the analytic Taylor expansion of z has imaginary terms -2(n pi)^2 e^2/g^2 -(n pi)^2 u/2 plus O(e^3+|e|u+u^2); first-order e term is real. Thus q=n pi/M+o(1/m) and Im q ~ -C(n pi)^2/M^3 for d=o(m); the remainder is o(e^2+u) in z. Since omega=1/2+q^2+O(q^4) (real Taylor coefficients),
    Gamma ~ 2 C (n pi)^3/M^4.
Fixed arm difference gives m^-4, d=D m^beta for 0<beta<1 gives m^(-4+2beta), no fitted exponent. E.g. beta=1/2 gives m^-3. Geometry changes the decay without changing the threshold or wave speed.
2. Fixed nonzero fractional mismatch a, commensurate branch n>=1 and an=k integer. Set z0=n pi and s=(-1)^(n+k), write z=z0+delta. Equation (1) becomes exp(i delta)cos(a delta)=1-2i(z0+delta)/(gm). Simple derivative i at e=0 again gives analytic branch. Real leading delta=-2z0/(gm). Taking logs,
    i delta = -2i(z0+delta)/(gm)+2(z0+delta)^2/(g^2 m^2)+a^2 delta^2/2+O(m^-3).
Hence Im delta=-2(1+a^2)z0^2/(g^2 m^2)+O(m^-3),
    Gamma ~ 4(1+a^2)(n pi)^3/(g^2 m^4).
Long lifetimes return at rational phase alignment even at fixed fractional mismatch.
3. Fixed a, any simple limiting root z_inf of exp(iz)cos(az)=s with Re z_inf>0, Im z_inf<0 persists analytically in 1/m. Then
    Gamma ~ -Im(z_inf^2)/m^2.
The only real roots of limiting equation are z=n pi with an integer (|cos|=1, exp(iz)=+/-1). For 0<|a|<1 no roots in upper half plane, since |exp(iz)cos(az)|<=exp(-(1-|a|) Im z)<1 there. Existence of the relevant complex first branch is numerically tested for selected a, not asserted for all ratios or all n. Irrational a has no nonzero real limiting root; no uniform-in-n bound is claimed. For example golden a=1/phi^2 yields z_inf=2.7608950000-0.6052479559i on the tracked first branch, versus linear a=1/4 giving 3.0645757434-0.3214902768i. No zeta spectrum inserted or observed.

## Physical discriminator and limitations
Vary independently measured mean junction separation with fixed integrated stiffness g and common cutoff. Use phase-resolved difference-channel drive and fit the complex line response locally or use an isolated mode pulse ringdown, controlling lead impedances, losses, pulse bandwidth and finite junction width. At fixed low mode index, doubling length asymptotically reduces pole amplitude decay by factors 16 (fixed difference), 8 (square-root-growing difference), or 4 (tested generic fractional difference). Commensurate higher branches recover factor 16. This discriminates physical leakage due to arm coherence from threshold-only decay; it does not predict arithmetic-specific behavior. A high-Q branch may require a long pulse or narrow detector bandwidth; intrinsic losses may dominate. The model permits continuously adjustable lengths, so it does not select primes or a universal half exponent. Different geometric scaling families are deliberate controls, not fits. No actual laboratory data, exact hyperbolic solution, or full continuum slab pole limit. Branch tracking is numerical and no exhaustive pole count claimed.

## Executed local certificate
mpmath 45 decimal digits, numpy RNG seed 144. Three strengths, seven mean lengths, ten profiles each = 210 finite complex roots. 9 generic limiting roots (some repeated ratios). For each finite root checked residual <1e-32, sign of q and omega imaginary parts, nonzero residue/derivative, and high-length predicted coefficient and last-octave slope per profile. Three outgoing null-vector checks using physical-channel 4x4 matching, not independent material law. All assertions passed; max finite equation residual 6.138739597694043e-46, max direct matching residual 1.0137217099362237e-45. Last length ratio actual/predicted over profiles ranged .9980073164 to 1.0002002369. Last-octave slopes equal/fixed/golden-fixed -3.99717797 to -3.99929453; sqrt-growing -3.00027879 to -2.99958221; commensurate -3.99700309 to -3.99928891; fixed generic -1.99733252 to -1.99956101. These are numerical consistency checks of asymptotic derivations, not proof via numerics. No failed assertions. Reproduction below (printing condensed; same calculation). 

~~~python
import mpmath as mp
import numpy as np
mp.mp.dps=45
phi=(1+mp.sqrt(5))/2
rng=np.random.default_rng(144)
def pole(m,g,a,n,comm=False):
    m,g,a=map(mp.mpf,(m,g,a));z0=n*mp.pi
    sign=(-1)**n
    if comm:sign*=(-1)**int(mp.nint(a*n))
    z=z0/(1+2/(g*m))-1j*mp.mpf('.0001')
    for aa in ([a] if comm else [a*j/16 for j in range(17)]):
        f=lambda z:mp.exp(1j*z)*mp.cos(aa*z)-sign*(1-2j*z/(g*m))
        z=mp.findroot(f,(z,z+mp.mpf('.001')*(1-1j)),tol=mp.mpf('1e-38'),maxsteps=80)
    err=abs(f(z));assert err<mp.mpf('1e-32') and z.real>0 and z.imag<0
    q=z/m;w=mp.sqrt(mp.mpf('.25')+q*q);assert w.imag<0
    j=g/(2j*q-g);p=mp.exp(1j*z)*mp.cos(a*z)
    jp=j*(-2j)/(2j*q-g);pp=m*mp.exp(1j*z)*(1j*mp.cos(a*z)-a*mp.sin(a*z))
    Dp=-2*j*p*(jp*p+j*pp);residue=(1+j)**2*p/Dp
    assert abs(residue)>0 and abs(Dp)>0
    return z,w,err,residue
ms=[128,256,512,1024,2048,4096,8192]
maxres=mp.mpf(0);num=0
for g in [.5,1,2]:
 for name,d,beta in [('equal',0,0),('fixed',2,0),('power',2,.5),('golden_fixed',2*phi,0)]:
    vals=[];rat=[]
    for m in ms:
      dd=mp.mpf(d)*mp.mpf(m)**beta;a=dd/(2*m)
      z,w,e,_=pole(m,g,a,1);num+=1;maxres=max(maxres,e)
      M=m+2/mp.mpf(g);C=2/mp.mpf(g)**2+dd**2/8
      pred=2*C*mp.pi**3/M**4
      vals.append(-w.imag);rat.append(float(-w.imag/pred))
    slope=float(mp.log(vals[-1]/vals[-2],2));expected=-4+2*beta
    print('small',g,name,rat[-1],slope)
    assert abs(rat[-1]-1)<.003 and abs(slope-expected)<.03
 for a,n in [(mp.mpf(1)/3,3),(mp.mpf(1)/2,2),(mp.mpf(2)/5,5)]:
    vals=[];rat=[]
    for m in ms:
      z,w,e,_=pole(m,g,a,n,True);num+=1;maxres=max(maxres,e)
      pred=4*(1+a*a)*(n*mp.pi)**3/(mp.mpf(g)**2*m**4)
      vals.append(-w.imag);rat.append(float(-w.imag/pred))
    slope=float(mp.log(vals[-1]/vals[-2],2))
    print('comm',g,float(a),n,rat[-1],slope)
    assert abs(rat[-1]-1)<.01 and abs(slope+4)<.03
 for name,a in [('linear',mp.mpf(1)/4),('golden',1/phi**2),('random',mp.mpf(float(rng.uniform(.1,.45))))]:
    zinf=mp.pi
    for l in range(1,17):
      aa=a*l/16;f=lambda z:mp.exp(1j*z)*mp.cos(aa*z)+1
      zinf=mp.findroot(f,(zinf,zinf+.001-.001j),tol=mp.mpf('1e-38'))
    assert zinf.imag<0 and zinf.real>0
    vals=[];rat=[]
    for m in ms:
      z,w,e,_=pole(m,g,a,1);num+=1;maxres=max(maxres,e)
      pred=-mp.im(zinf*zinf)/m**2
      vals.append(-w.imag);rat.append(float(-w.imag/pred))
    slope=float(mp.log(vals[-1]/vals[-2],2))
    print('fraction',g,name,float(a),complex(zinf),rat[-1],slope)
    assert abs(rat[-1]-1)<.01 and abs(slope+2)<.03
print('poles',num,'max residual',float(maxres))
Q=mp.matrix([[1,1],[1,-1]])/mp.sqrt(2)
for a,n,comm in [(0,1,False),(mp.mpf(1)/3,3,True),(1/phi**2,1,False)]:
 m=mp.mpf(128);g=mp.mpf(1);z,w,e,res=pole(m,g,a,n,comm);q=z/m
 r=Q*mp.diag([0,g/(2j*q-g)])*Q.T
 P=mp.diag([mp.exp(1j*z*(1+a)),mp.exp(1j*z*(1-a))]);A=mp.eye(4)
 for i in range(2):
  for k in range(2):A[i,k+2]=-(r*P)[i,k];A[i+2,k]=-(r*P)[i,k]
 u=Q[:,1];b=r*P*u;v=mp.matrix([u[0],u[1],b[0],b[1]])
 er=mp.norm(A*v);assert er<mp.mpf('1e-32');print('outgoing residual',float(er),'residue magnitude',float(abs(res)))
~~~

Manager audit request: verify the outgoing sheet and the two-parameter imaginary Taylor expansion, plus the commensurate coefficient. These are concrete physical predictions but not an arithmetic discovery; no routine notification. RESUME HERE: before more generic resonances, test a genuinely arithmetic-specific potential discriminator: high-mode near-commensurability of irrational arm ratios versus ordinary rational-approximation controls, carefully separating n and m limits and asking whether the golden ratio selects robust behavior without prescribing primes. If only standard Diophantine effects survive, retire this junction family as a prime-mode generator. Coordinate with manager assignment; no board edit.
