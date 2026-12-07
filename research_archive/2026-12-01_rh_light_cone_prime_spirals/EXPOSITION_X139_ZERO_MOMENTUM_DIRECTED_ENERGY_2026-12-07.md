# X139 — Zero total mechanical momentum does not exclude directed energy flow
2026-12-07 | Research Synthesis/Exposition | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact Taylor law and executed numerical certificate. P1/G1 OPEN.

Preflight: root AGENTS, leading state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; latest unrelated CI PASS 12:44 UTC 5078277 (not X139). Board current blob 8509b52a, M138 0aec06613b70d31e947c0a689301fb3a49bdbdf7 full diff: editor assignment emphasize equal H,P and pointwise energy yet distinct signed velocities. M138 derives second moment and simulates long bulk pulses; do not duplicate. X138 f7175263 derives nominal cone and atom-free fixed port for linear chain. AS103 091ae22a already addresses receiver-created persistent bound modes; avoid repeating. Searched commit titles for centroid, directional transport, energy center, FPUT, M97, localized, defect, soliton; historical archive coverage incomplete; no literature priority claim. No native gates or shared board changed. Latest user physics-discovery directive controls.

Hypothesis: even with zero total mechanical momentum and reflection-symmetric initial energy density, the calibrated nonlinear medium can develop directed energy transport solely from relative velocity signs; a spectral or energy density measurement cannot establish universal direction without phase/velocity information. Test on M138's autonomous equal-mass FPUT chain, not a new trajectory sweep.

Model and units: q'_j=p_j, r_j=q_(j+1)-q_j, p'_j=U'(r_j)-U'(r_(j-1)), U(r)=r²/2+b r⁴/4, b>=0. Time tau=t_phys sqrt(K/m), q_phys=ell q, energy unit K ell², pitch a; H=sum(p²/2+U), P=sum p conserved exactly. Prepare q=0 and finite-support p=A_j. Define signed energy centroid C=[sum j p_j²/2+(j+.5)U(r_j)]/H0, physical centroid a C. Differentiating and shifting the bond contribution gives H0 C'=-sum (p_j+p_(j+1)) U'(r_j)/2. Physical integrated energy current is a K ell² sqrt(K/m) times the dimensionless sum; physical centroid velocity a sqrt(K/m) C'. Exact on infinite chain when moments converge; ring coordinate cut requires a boundary term, which vanishes to the Taylor orders here because compact launch far from cut.

Derivation: p=A+O(tau²), q=A tau+O(tau³), r=d tau+O(tau³), d_j=A_(j+1)-A_j. For b=0, linear total energy current -sum(p_j q_(j+1)-p_(j+1) q_j)/2 is conserved by the symmetric translation-invariant discrete Laplacian and starts at zero. For b>0 the differences from the linear solution start at order tau⁵ in q and tau⁴ in p, so the linear-current part is O(tau⁵). Cubic-force part gives
C(tau)-C(0) = -b tau⁴/(8H0) sum_j (A_j+A_(j+1)) (A_(j+1)-A_j)^3 + O(tau⁶).
Odd/even time parity follows from q=0 initially and the odd force. This is a signed centroid, not M138's unsigned second moment. The coefficient is not a speed limit, an asymptotic drift, or an arithmetic selection rule.

Matched controls: choose A_0=A, A_(+j)=s_j B_j and A_(-j)=-s_j B_j, for j>=1; positive magnitudes, s_j=±1. All sign preparations have same H0, P=A, and pointwise kinetic energy. Contributions outside the two central bonds cancel in the sum by antisymmetric reflection. With B=A_1 (signed), coefficient at b=1 reduces to -A B(A²-B²)/(2H0). Mirror reversal changes B sign without changing P or H. Higher-order terms need not depend only on B. Compare power profiles B_j proportional to (1+j)^(-h), h=.5,1,2, coherent orientation, reflected orientation and seeded randomized signs, matched within each exponent.

Stronger exact counterexample at P=0: A at j=-2,-1,0,1,2 equals sqrt(8/7)*(1,-2,-2,2,1), zero elsewhere; H0=8, P=0, C(0)=0, reflection-symmetric energy density. Unscaled cubic sum is 24, and scaling gives coefficient -24/49 at b=1. Spatial reflection changes it to +24/49 while preserving zero P and every initial site energy. Linear control b=0 gives zero centroid drift (in infinite chain). Thus mechanical momentum is not energy current even in an unforced conservative symmetric lattice. Does not violate momentum conservation; no relativistic identification of energy current with momentum density is assumed.

Physical measurement: calibrate material force curve K, b, mass m and pitch a; launch equal-energy, signed velocities from rest strain. Measure kinetic and bond strain energies spatially and simultaneously infer flux from force times mean adjacent velocity. At small calibrated time, reversing only sign orientation reverses centroid quartic onset; linear spring control gives no directed centroid motion. Both net mechanical momentum and total energy must be monitored independently. The zero-P preparation is especially discriminating against interpreting directed energy flow as net material motion. No persistent resonance or zeta line inferred, and no claim of physical novelty.

Executed local container Python /tmp/x139.py twice, exit 0, stdout byte-identical. 132 Taylor-state configurations (11 preparations x 3 force coefficients x 4 times), each at order 11 and order 9; not new independent trajectory integrations. All assertions passed. Maximum relative sampled energy discrepancy 7.950307079340746e-12; max absolute momentum discrepancy 1.7763568394002505e-15; max absolute order-11 vs order-9 centroid/current difference 1.82053518094083e-10; at tau=.01 max relative leading centroid coefficient error 0.00010225292368370997 and current coefficient error 0.00015334601909522405. At b=1, coherent theoretical coefficients for h=.5,1,2: -.1968802085670197,-1.3079720152392682,-2.765951711699202; reflected and seeded random (first sign negative) reverse them. At tau=.08 zero-P example centroid -1.9930278683664504e-5, normalized integrated current -0.0009932074865847268; reflection produces exact opposite at displayed precision. P sampled 0 and 4.44e-16 respectively. Linear control centroid/current below 1e-12. These are dimensionless values. Numerical Taylor truncation comparison is not a certified remainder bound or independent trajectory validation. Chosen force coefficients, initial conditions, one shared random sign seed across power exponents, finite Taylor order and ring; no laboratory or CI validation of X139. No claim of generic long-time directed transport. 

Replay (exact executed script):
~~~python
import numpy as np
N=129;x=np.arange(N)-N//2;j=np.arange(1,13);E0=8.

def diff(q):return np.roll(q,-1)-q
def div(r):return r-np.roll(r,1)
def moment(q,p,b):
 r=diff(q);ek=p*p/2;ep=r*r/2+b*r**4/4
 return ek.sum()+ep.sum(),(x@ek+(x+.5)@ep)/E0,-np.sum((p+np.roll(p,-1))*(r+b*r**3))/2/E0

def profile(power,s):
 a=np.zeros(N);a[N//2]=1;amp=(1+j)**(-power);a[N//2+j]=s*amp;a[N//2-j]=-s*amp
 return a*np.sqrt(2*E0)/np.linalg.norm(a)

def series(a,b,order=11):
 q=np.zeros((order+1,N));q[1]=a
 for n in range(1,order-1):
  rr=np.array([diff(v) for v in q[:n+1]])
  cube=np.zeros(N)
  for i in range(1,n):
   for k in range(1,n-i):
    l=n-i-k
    if l>=1:cube+=rr[i]*rr[k]*rr[l]
  q[n+2]=div(rr[n]+b*cube)/((n+1)*(n+2))
 return q

def state(q,t):
 return np.polynomial.polynomial.polyval(t,q),np.polynomial.polynomial.polyval(t,np.arange(1,len(q))[:,None]*q[1:])

maxH=maxP=maxref=maxflux=maxcoef=0.;count=0
for power in (.5,1.,2.):
 signs=np.random.default_rng(139).choice([-1,1],len(j)); a=profile(power,np.ones(len(j))); refl=a[::-1].copy();rand=profile(power,signs)
 assert np.array_equal(a*a,refl*refl) and np.array_equal(a*a,rand*rand)
 assert max(abs(a.sum()-refl.sum()),abs(a.sum()-rand.sum()))<1e-14
 for name,p0 in [('coherent',a),('mirror',refl),('random',rand)]:
  d=diff(p0);coef=-np.sum((p0+np.roll(p0,-1))*d**3)/(8*E0)
  A=p0[N//2];B=p0[N//2+1];closed=-A*B*(A*A-B*B)/(2*E0)
  assert abs(coef-closed)<1e-13
  vals=[]
  for b in (0.,.5,1.):
   q11=series(p0,b,11);q9=series(p0,b,9)
   for t in (.01,.02,.04,.08):
    q,p=state(q11,t);u,v=state(q9,t);H,M,F=moment(q,p,b);H9,M9,F9=moment(u,v,b)
    errH=abs(H/E0-1);errP=abs(p.sum()-p0.sum());ref=max(abs(M-M9),abs(F-F9));maxH=max(maxH,errH);maxP=max(maxP,errP);maxref=max(maxref,ref)
    assert errH<1e-10 and errP<1e-12 and ref<1e-8
    if b==0:assert abs(M)<1e-12 and abs(F)<1e-12
    else:
     rel=abs(M/(b*coef*t**4)-1);fl=abs(F/(4*b*coef*t**3)-1)
     if t==.01:maxcoef=max(maxcoef,rel);maxflux=max(maxflux,fl);assert rel<.002 and fl<.002
     if b==1:vals.append((t,M/(t**4),F/(4*t**3)))
    count+=1
  print(power,name,'P',p0.sum(),'coefficient',coef,'measured',vals)
print('count',count,'maxH',maxH,'maxP',maxP,'maxref',maxref,'max small-time rel centroid',maxcoef,'max small-time rel current',maxflux)
a=np.zeros(N);a[N//2-2:N//2+3]=[1,-2,-2,2,1];a*=np.sqrt(2*E0)/np.linalg.norm(a)
assert abs(a.sum())<1e-14 and np.array_equal(a*a,a[::-1]**2)
for name,p0 in [('zeroP',a),('zeroP_mirror',a[::-1])]:
 d=diff(p0);coef=-np.sum((p0+np.roll(p0,-1))*d**3)/(8*E0)
 assert abs(coef-(-24/49 if name=='zeroP' else 24/49))<1e-14
 for b in (0.,.5,1.):
  q11=series(p0,b,11);q9=series(p0,b,9)
  for t in (.01,.02,.04,.08):
   q,p=state(q11,t);u,v=state(q9,t);H,M,F=moment(q,p,b);H9,M9,F9=moment(u,v,b)
   errH=abs(H/E0-1);errP=abs(p.sum()-p0.sum());ref=max(abs(M-M9),abs(F-F9));maxH=max(maxH,errH);maxP=max(maxP,errP);maxref=max(maxref,ref)
   assert errH<1e-10 and errP<1e-12 and ref<1e-8
   if b==0:assert abs(M)<1e-12 and abs(F)<1e-12
   else:
    rel=abs(M/(b*coef*t**4)-1);fl=abs(F/(4*b*coef*t**3)-1)
    if t==.01:maxcoef=max(maxcoef,rel);maxflux=max(maxflux,fl);assert rel<.002 and fl<.002
    if b==1 and t==.08:print(name,'coef',coef,'P',p.sum(),'t',t,'M',M,'F',F)
   count+=1
print('final count',count,'maxH',maxH,'maxP',maxP,'maxref',maxref,'max small-time rel centroid',maxcoef,'max small-time rel current',maxflux)
~~~

RESUME HERE / manager handoff: pair M138's unsigned second-moment transport with this signed first-moment observable and zero-P reflection control. Do not infer universal phase selection from matched H,P or pointwise energies; a nonzero directed current does not establish a coherent carrier. Next follow manager's co-moving carrier/interaction results and derive an independent measurement of carrier energy fraction without duplicating trajectory work. No substantial fundamental discovery or decisive falsification of broad RH-as-physics; no notification. Prior evidence and schedules untouched.
