# PA82 — passive mass budget obstructs seventh-order amplitude cancellation in a symmetric three-site resonant device (2026-12-05)

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the fixed finite harmonic model. P1/G1 OPEN. Manager handoff, not user notification. No priority claim. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD M82 blob 426604f39d664ee49e78d597ee7790a2b77b31c4, AUDIT e667c91f, PA81 commit 77d1119cc08878292104546b071de0e168a8644d. Cathedral CI summary 4bbdc466, PASS run 47478172973 on 33429ff (not this experiment). Checked relevant prior board entries M81/M82 and PA81; searched full main board and audit for three-site, compliance moments and internal resonance; no identical construction retrieved. Full auxiliary/historical coverage incomplete. PA81 gives static five-site fifth-order amplitude construction; M82 excludes cubic cancellation in exact moment-null profiles. Here three sites with dynamic central mass can cancel the cubic term but positive available mass strictly limits next-order cancellation. No arithmetic input, no fit to data.

## Independent audit: AGREE M82, scoped

Summing internal Newton equations gives force lambda*(m_total*u+m^T*w). The sign of the eliminated mass correction is positive below the clamped internal spectrum; expansion d=d0+k²B+O(k⁴) valid at fixed positive stiffness. Applying the PA81-checked M81 Green/Neumann expansion, dynamic part contributes i B k³/2; all mixed rescattering terms enter at k⁴ or later, hence r=-M1 k²+i[(sum C_l²+B)/2-M2]k³+O(k⁴) when M0=0. For identical leads the discrete Wronskian ensures unit flux, real d; time-averaged strain at unit complex peak displacement is w* K w/4, so S/k⁴ -> B/4. At d0=0, R~4 S²/k². No sign, phase or factor-of-two objection. Scope: fixed finite support; no zero clamped modes; monochromatic response and energy-normalized packet averaging, not bare displacement spectrum or time survival. Numerical M82 not independently replayed in full; new full Newton solve below independently tests the dynamic elimination for a different geometry.

## New result: strict tenth-power energy floor despite nonlinear cubic compensation

Uniform infinite ungrounded spring chain, lead mass M, stiffness K0, spacing ell; dimensionless time sqrt(M/K0), energy unit K0 U². All central internal masses are positive, stiffness matrix K positive definite from passive springs, coupled only to central backbone site. Normalize by M and K0. Outer sites each have mass 1+a; central site has total mass 1-2a, including internal masses m and strictly positive bare mass. Thus 0<a<1/2, m_total=sum m <1-2a. Hamiltonian is M82's positive quadratic kinetic + elastic energy, translation invariant, reciprocal and conservative. No imposed time law. With Dm=diag(m), lambda=4sin²(k/2), define B=m^T K^-1 m and D=m^T K^-1 Dm K^-1 m. Eliminated mass contrasts (a,-2a+lambda B+lambda²D+O(lambda³),a).

Exact proof independent of the Neumann calculation: x=2cos k=2-lambda, z=exp(ik), A=x-lambda*a, C=x+2lambda*a-lambda²B-lambda³D+O(lambda⁴). The product of the three transfer matrices [[A,-1],[1,0]], [[C,-1],[1,0]], [[A,-1],[1,0]] is [[A²C-2A,1-AC],[AC-1,-C]]. Its action on (z,1) has reflected coefficient of magnitude |F|/(2sin k), with
F=C(1-lambda*a*A)-2A+x.
Indeed top minus z times bottom equals zF, and basis determinant z-z^-1. For actual unit incident wave, |r|=|t| |F|/(2sin k) since propagation phases have unit modulus. t -> 1 in modulus at low k (finite-support Green inverse tends to identity), or by transfer flux and F=O(lambda²). Thus
F=(4a-2a²-B)lambda² + (2Ba-D+2a³+a²-a)lambda³+O(lambda⁴).
Cubic reflection cancels iff B=4a-2a². At this tuning F=-(D+2a³-9a²+a)lambda³+O(lambda⁴). A further seventh-order-amplitude target would require D=9a²-2a³-a. This is IMPOSSIBLE for any passive finite central cluster of the specified available mass:
B² <= m_total D (Cauchy-Schwarz on Dm^(1/2)K^-1 m and Dm^(-1/2)m).
Hence at the cubic compensation point
D+2a³-9a²+a > (4a-2a²)²/(1-2a)+2a³-9a²+a = a(a+1)(4a+1)/(1-2a)>0.
Consequently the exact limit R/k^10 = [(D+2a³-9a²+a)/2]² is strictly greater than [a(a+1)(4a+1)/(2(1-2a))]². This is a nonzero bound at fixed a, uniform over arbitrarily many finite passive internal masses/springs under the stated mass budget, but not a uniform k-neighborhood across devices with arbitrarily small internal eigenfrequencies. The infimum is approached by a single internal mass tending to all available central mass (bare mass tends to zero, excluded boundary), with stiffness m_total²/B. A cubic-compensated positive device exists for EVERY a in (0,1/2) and EVERY chosen m_total in (0,1-2a), by that stiffness formula. No seventh-order amplitude cancellation by merely adding central passive resonators. Wider support, springs varied on backbone, resonators on outer sites, active/grounded networks and other symmetry classes are outside scope. Not a fundamental physical no-go.

Physical discriminator: calibrate B and D independently from the low-frequency response of the clamped cluster (or masses/stiffness), then tune B only and measure complex reflection. At fixed a, matched device energy slope 10 and bounded coefficient above; rigid and deliberately detuned controls slope 6. The extra internal moment D cannot be freely tuned independently of B and the finite inertial mass budget. In a lab, loss, residual cubic mismatch, finite lead echoes and noise dominate sufficiently low k; verify those independently. This gives a constructive design and a precise material restriction, not evidence for RH. Deliberate cubic tuning is not autonomous critical selection.

## Executed independent experiment and controls

Local Python/SymPy exact coefficient identities and mpmath 65-digit paired transfer and full Newton-system outgoing boundary solves. Three a values 1/20,1/5,2/5; for each, a single oscillator, power-law mass/stiffness triple, seeded connected random triple (all tuned B), 10% compliance-detuned single oscillator, and rigid controls. 5 k values .002/2^i, i=0..4. 75 pairs = 150 stationary wave calculations, excluding internal auxiliary solves. All final assertions passed. Nine tuned slopes 10.0000000223–10.0000012527; detuned slopes 6.0000006517–6.0000128934; rigid slopes 5.9999999672–5.9999999882. Max absolute complex amplitude discrepancy 4.811970649086215e-62, flux discrepancy 1.1869459682199748e-65, max relative final-k asymptotic energy discrepancy 2.979013067335177e-6. First two runs failed due to mpmath RHS shape and empty matrix constructor respectively; corrected these programming errors, no tolerance relaxation. Power-law control stiffness exponents chosen distinct from mass exponent to avoid identical compliance-per-mass. No interval-certified numerical error, hardware observation, time-domain integration or independent CI replay. Exact algebra pays the limit, not extrapolation of numerical slopes.

Exact replay (final code; symbolic bound assertion simplified to equivalent identity):
~~~python
import sympy as s, mpmath as mp, random
Q=s.Rational; mp.mp.dps=65
rng=random.Random(821205)
l,a,B,D=s.symbols('l a B D'); x=2-l; A=x-l*a; C=x+2*l*a-B*l*l-D*l**3
F=s.expand(C*(1-l*a*A)-2*A+x)
assert F.coeff(l,2)==-B-2*a*a+4*a
assert s.expand(F.coeff(l,3).subs(B,4*a-2*a*a))==-D-2*a**3+9*a*a-a
assert s.simplify((4*a-2*a*a)**2/(1-2*a)+2*a**3-9*a*a+a-a*(a+1)*(4*a+1)/(1-2*a))==0

def material(a,kind,detune=Q(1)):
 n=1 if kind=='single' else 3
 total=(1-2*a)*Q(3,4)
 w=[1] if n==1 else ([1,4,9] if kind=='power' else [rng.randint(1,9) for _ in range(n)])
 m=s.Matrix([total*Q(t,sum(w)) for t in w]);K=s.diag(*([1] if n==1 else ([1,2,3] if kind=='power' else [rng.randint(1,9) for _ in range(n)])))
 if kind=='random':
  for j in range(n-1):
   v=s.eye(n)[:,j]-s.eye(n)[:,j+1];K+=rng.randint(1,9)*v*v.T
 target=(4*a-2*a*a)*detune
 K=K*((m.T*K.inv()*m)[0]/target)
 return m,K

def num(v):return mp.mpf(str(v))
def calc(a,m,K,k):
 n=len(m); z=mp.exp(1j*k); l=4*mp.sin(k/2)**2; x=2-l
 am=num(a); mm=mp.matrix([num(i) for i in m]) if n else mp.matrix(0,1); kk=mp.matrix([[num(K[i,j]) for j in range(n)] for i in range(n)]) if n else mp.matrix(0,0); mt=sum(mm); masses=[1+am,1-2*am-mt,1+am]; assert min(masses)>0
 if n:
  dm=mp.diag(list(mm));w=mp.lu_solve(kk-l*dm,mm);d=-2*am+l*(mm.T*w)[0]
 else:d=-2*am
 v=z**2;vn=z**3
 for dj in [am,d,am]:v,vn=(x-l*dj)*v-vn,v
 A=(z*vn-v)/(z-1/z);B=(v-vn/z)/(z-1/z);r=B/A;t=1/A
 H=mp.matrix(3+n);src=mp.matrix(3+n,1)
 for j in range(3):H[j,j]=2-l*masses[j]
 for j in range(2):H[j,j+1]=H[j+1,j]=-1
 H[0,0]-=z;H[2,2]-=z;src[0]=-2j*mp.sin(k)
 if n:
  q=kk*mp.matrix([1]*n);H[1,1]+=sum(q)
  for i in range(n):
   H[1,3+i]=H[3+i,1]=-q[i]
   for j in range(n):H[3+i,3+j]=kk[i,j]-(l*mm[i] if i==j else 0)
 u=mp.lu_solve(H,src);rd=u[0]-1;td=u[2]/z**2
 return r,t,max(abs(r-rd),abs(t-td))

runs=0;flux=mp.mpf(0);match=mp.mpf(0);errmax=mp.mpf(0)
for a in [Q(1,20),Q(1,5),Q(2,5)]:
 for kind in ['single','power','random','detuned','rigid']:
  if kind=='rigid':m=s.zeros(0,1);K=s.zeros(0,0);b=c=Q(0)
  else:
   m,K=material(a,'single' if kind=='detuned' else kind,Q(11,10) if kind=='detuned' else Q(1));b=(m.T*K.inv()*m)[0];c=(m.T*K.inv()*s.diag(*list(m))*K.inv()*m)[0];assert c>=b*b/sum(m)
  exact=b==4*a-2*a*a
  if exact:
   order=5;coeff=(c+2*a**3-9*a*a+a)/2;lb=a*(a+1)*(4*a+1)/(2*(1-2*a));assert coeff>lb>0
  else:order=3;coeff=(b+2*a*a-4*a)/2;assert coeff!=0
  vals=[]
  for i in range(5):
   k=mp.mpf('.002')/2**i;r,t,delta=calc(a,m,K,k);match=max(match,delta);flux=max(flux,abs(abs(r)**2+abs(t)**2-1));vals.append(abs(r)**2);runs+=1
  err=abs(vals[-1]/(num(coeff)**2*k**(2*order))-1);errmax=max(errmax,err);slope=mp.log(vals[-2]/vals[-1],2)
  print(a,kind,'order',order,'coef',float(coeff),'slope',float(slope),'error',float(err));assert err<.001 and abs(slope-2*order)<.01
assert match<mp.mpf('1e-50') and flux<mp.mpf('1e-55')
print('pairs',runs,'match',float(match),'flux',float(flux),'error',float(errmax))
~~~

RESUME HERE / manager handoff: M82 accepted within assumptions; central-only passive internal networks cannot supply arbitrarily independent effective-mass Taylor coefficients, even after permitting nonzero M2. Next audit the proposed reciprocal spatially extended two-branch model rather than repeat static sweeps. In particular verify any acoustic/optical basis separates conserved flux and distinguish mode conversion from energy trapping. New result is not an autonomous arithmetic spectrum or decisive falsification of the broad RH physical hypothesis. No user notification. Previous research, shared board ownership, schedules, gates, workflows unchanged.
