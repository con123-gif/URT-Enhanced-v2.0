# PCE87 — outgoing resonance rigidity and radiation-loading counterexample
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic model; P1/G1 OPEN. Manager audit requested via this owned record. PCE86 bc763cc55a2ab0131e89fc529d75404ac0ec307f read in full: positive Stieltjes contrast applies to isolated gap modes, not automatically to outgoing sheet. Board M91 tail read (Cone Energy inertia ratios). AGENTS, state, log, protocol, continuity excerpts inspected. CI summary at 13:44:58Z PASS only for b368819. Historical transcripts and all auxiliary records not exhaustively reconciled; no literature-priority claim. No old gates, protected workflows or schedules changed.

## Model and signed conservation
A taut string on [0,L], fixed at x=0, connected at L to a semi-infinite lossless string with impedance Z_R. Interior fixed point inertias allowed; independent variable endpoint mass M. Positive tension, mass density, masses; no prescribed arithmetic frequencies. At a fixed parameter setting total energy = half integral (rho u_t^2 + tension u_x^2) over both strings plus half sum M_j u_t(x_j)^2. Flux J=-tension u_t u_x. On the cavity plus endpoint mass, dE/dt=-J(L+); incoming radiation can reverse its sign, and pure outgoing real wave exports nonnegative energy. Full system conservative for finite-energy wave packets, not for non-square-integrable complex outgoing eigenfunctions. Use dimensionless time L/c_left, position x/L, mass rho_left L, beta=Z_R/Z_left>0. Harmonic convention exp(-i w t), w dimensionless angular frequency. Let (u,v) denote cavity shape and u_x/w, normalized at 0 to (0,1). Free propagation over distance d uses rotation matrix [[cos(wd),sin(wd)],[-sin(wd),cos(wd)]]. Across a point inertia m_j, v jumps by -m_j w u. Each transfer matrix is entire in w with determinant 1. Let U,V be final components just before endpoint. Pure outgoing right string imposes F(w,m)=V-(m w+i beta)U=0. For w != 0, U cannot vanish at a pole because then V=0, contradicting determinant 1. For real incident waves from right reflection R=(i beta U+V-m w U)/(i beta U-V+m w U), modulus 1 identically; this is a phase/pole measurement, not absorptive power loss in steady state. Ringdown is cavity energy export into the lead.

## Exact complex pole ratio obstruction
This compact-scatterer model has a single globally meromorphic continuation in frequency w, not a general multichannel threshold sheet. Define H(w)=w U/(V-i beta U). Any nonzero outgoing resonance of the variable-mass system at m !=0 satisfies m H(w)=1. At w=0, U=w+O(w^3), V=1+O(w^2) by the transfer products (cavity length normalized to one). Hence H(w)=w^2+i beta w^3+O(w^4). Suppose on an open mass interval there exist two distinct continuous simple outgoing pole branches w_a,w_b, w_b=c w_a with fixed nonzero complex c. Neither branch can be constant: F affine in m and U nonzero at nonzero roots. Therefore H(w)=H(cw) along a nonconstant curve avoiding poles; meromorphic identity theorem forces equality globally. Comparing the quadratic and cubic coefficients at zero forces c^2=c^3=1, thus c=1, contradicting distinctness. No exact invariant complex frequency ratio under independent point-inertia loading in this model, even with no positivity of outgoing-sheet pole residues. Implicit derivative dw/dm=w U/F_w for simple roots. Assumptions: nondispersive semi-infinite lead, fixed finite cavity scatterers, fixed positive beta, linear reciprocal dynamics, variable local mass only. Not a universal outgoing resonance result (branch points, non-meromorphic continuations, zero static compliance, moving geometry, multiple ports not covered). No claim about approximate plateaus or ratios of real parts.

## A concrete counterexample to inference from real frequencies
With no internal or endpoint masses, uniform cavity, beta>1, cot(w)=i beta, so outgoing poles w_n=n pi-i atanh(1/beta). Every positive-real-part branch has the same radiative decay rate, and Re(w_n)/Re(w_j)=n/j independent of the continuum impedance. Yet the complex ratio depends on beta. Reflection is exactly unitary and poles are visible because U!=0 and numerator is nonzero at each pole. Thus real-frequency ratio invariance under a physical variation can be a trivial result of travel time and frequency-independent reflection phase; it need not identify an arithmetic mechanism. Unlike the mass perturbation, beta changes the radiation bath itself. For beta=1 no finite poles in this uniform massless cavity; for beta<1 half-integer real spacing rather than the integer branch. Neither energy conservation nor pole visibility alone can select prime ratios. No arithmetic input, but this is ordinary wave physics. The contrast between complex poles and real-part ratios must be preserved in all claims.

## Executed local certificate
OPENBLAS_NUM_THREADS=1 python /tmp/pce87.py, exit 0. Six profiles (uniform, power-law mass profile, four seeded random profiles), three impedance ratios, thirteen endpoint-mass settings, four tracked positive-real-part poles per setting; continuation from analytic massless roots. Total 1944 root calls including profile continuation and finite differences, 144 complex pole derivative comparisons, 1170 real-frequency scattering checks. Max F residual 8.38548970e-13, normalized slope error 4.08491719e-9, reflection/boundary residual 1.06858966e-15, uniform massless real-ratio error 0 in double arithmetic. All assertions passed. Uniform beta=2 real fourth/first ratio changes from 4 to 3.7930749336818157 when endpoint mass changes 0 to .24; complex ratio changes from 3.911003705+0.508987764i to 3.730316793+0.463385218i. Uniform beta=4 real ratio changes from 4 to 3.975664784588856, a small but nonzero change. Every profile had endpoint complex ratio change >1e-4 at all three beta. No exhaustive pole count or interval-certified numerics. No native time integration, no laboratory measurement, no new CI replay. Investigator selected dimensionless geometry, masses and control seed, no fitting.

Exact local replay:
~~~python
import numpy as np
from scipy.optimize import root
rng=np.random.default_rng(871205)
profiles=[('uniform',np.array([]),np.array([])),('power',np.array([.23,.51,.79]),.06/np.arange(1.,4.)**.7)]
for i in range(4): profiles.append(('random'+str(i),np.sort(rng.uniform(.12,.88,3)),rng.uniform(.015,.06,3)))
err=np.zeros(4); counts=np.zeros(3,dtype=int); rows=[]
def state(w,x,ms):
 u,v=0j,1+0j; prev=0.
 for xx,m in zip(np.r_[x,1.],np.r_[ms,0.]):
  c,s=np.cos(w*(xx-prev)),np.sin(w*(xx-prev));u,v=c*u+s*v,-s*u+c*v
  v-=m*w*u;prev=xx
 return u,v
for name,x,ms in profiles:
 for beta in [1.3,2.,4.]:
  def F(w,m,scale=1.):
   u,v=state(w,x,scale*ms);return v-(m*w+1j*beta)*u
  def solve(z,m,scale=1.):
   def f(a):
    v=F(complex(*a),m,scale);return [v.real,v.imag]
   a=root(f,[z.real,z.imag],tol=1e-11);w=complex(*a.x);counts[0]+=1
   assert abs(F(w,m,scale))<1e-9 and w.real>0 and w.imag<0
   err[0]=max(err[0],abs(F(w,m,scale)));return w
  poles=np.arange(1,5)*np.pi-1j*np.arctanh(1/beta)
  for sc in np.linspace(0,1,11)[1:]:poles=np.array([solve(z,0.,sc) for z in poles])
  ratios=[]
  for m in np.linspace(0,.24,13):
   poles=np.array([solve(z,m) for z in poles]);assert min(abs(poles[1:]-poles[:-1]))>1.
   if m in [0.,.12,.24]:ratios.append((float(m),complex(poles[-1]/poles[0]),float(poles[-1].real/poles[0].real)))
   if m in [.12,.24]:
    for z in poles:
     d=1e-5;zp=solve(z,m+d);zm=solve(z,m-d);u,v=state(z,x,ms)
     Fw=(F(z+1e-5,m)-F(z-1e-5,m))/2e-5
     pred=z*u/Fw;err[1]=max(err[1],abs((zp-zm)/2/d-pred)/max(1,abs(pred)))
     assert abs(u)>1e-6
     counts[1]+=1
   for w in [.27,1.7,3.1,6.8,13.1]:
    u,v=state(w,x,ms);a=v-m*w*u
    R=(1j*beta*u+a)/(1j*beta*u-a)
    C=2j*beta/(1j*beta*u-a)
    err[2]=max(err[2],abs(abs(R)**2-1),abs(C*u-(1+R)),abs(C*a-1j*beta*(R-1)))
    counts[2]+=1
  assert abs(ratios[-1][1]-ratios[0][1])>1e-4
  if name=='uniform':
   err[3]=max(err[3],abs(ratios[0][2]-4))
   assert abs(ratios[-1][2]-4)>1e-3
  rows.append((name,beta,ratios))
print('counts root calls, slopes, scattering',counts,'errors residual slope flux massless real ratio',err)
for row in rows:print(row)
assert max(err)<1e-6
~~~

Physical discriminator: independently measure cavity wave speed and lead impedance, vary terminal mass at fixed tension and geometry; extract both oscillation and exponential decay from complex ringdown or phase response, compare complex derivative, repeat with changed lead impedance at zero terminal mass. End reflections, dispersive transducers, stiffness changes, multiple polarizations and finite observation time are limitations. Do not infer complex pole positions solely from intensity peaks. No fundamental RH-specific law or decisive broad falsification; no notification warranted.

RESUME HERE: manager may audit analytic continuation and flux conventions. PCE85–87 rule out exact complex ratios under the stated independent one-port mass loading mechanisms. Stop extending rank-one cases without a new physical mechanism. Next test: autonomous geometry or nonlinear mode conversion where the effective stiffness and inertia co-vary dynamically, comparing frequency ratios under independent physical perturbations and phase-randomized controls. Preserve all previous research.
