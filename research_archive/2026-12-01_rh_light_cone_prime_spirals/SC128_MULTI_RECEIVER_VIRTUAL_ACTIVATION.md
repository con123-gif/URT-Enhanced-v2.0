# SC128 — 2026-12-07 — Autonomous virtual receivers activate empty source modes

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite model and sandbox certificate. P1/G1 OPEN. Manager handoff: SC127 virtual transfer between already occupied degenerate pairs extends to true spatial-mode activation with multiple receivers and distinct source frequencies. No notification: conventional finite four-wave mixing, no independently generated arithmetic spectrum.

## Continuity
Read root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (opening portions), CI summary b67beaf6 (run 47736404575 before this experiment), BOARD 84860041 (M128 tail), SPIRAL_COMPUTATION b5cf0ec0, exact prior commit 38a5e3bdffed45e9b591a7837ca872e74abdc71d and its SC127 file. SC127 proves sparse virtual redistribution but no support expansion; SC124 reported structural resonant access, not actual virtual transfer. New task tests actual support activation in full detuned dynamics. Original November records recovered only through supplied context and project ledger; not full transcripts. No external novelty claim. User's dedicated project supersedes native queue/registry; no previous files, gates, schedules or protected workflows changed.

## Derivation and physical prediction
Select finite source momenta k in {-1,0,1}², source angular frequencies w_k=|k|², receiver momenta q=i+j for distinct source endpoints and independent receiver dispersion O_q=|q|²/2+6, with dimensionless time t. This is SC127-style even-momentum geometry rescaled to integer k; gap 6 chosen to keep all finite detunings positive, not derived from nature or fitted to arithmetic. Canonical Hamiltonian H=sum w|a|²+sum O|b|²+2g Re sum_{i<j} conj(b_{i+j}) a_i a_j. Exactly conserves H, Q=sum |a|²+2sum |b|² and vector momentum P=sum k|a|²+sum q|b|² by time independence, weighted phase symmetry, translation symmetry. 9 sources, 36 distinct pairs, 21 receivers, 26 (q,w_i+w_j) groups. D_p=O_q-w_i-w_j=6-|i-j|²/2 in {2,3.5,4,5,5.5}. No zeta input. Frequencies in physical units divided by a chosen t0; canonical amplitudes normalized to Q=1, g dimensionless (physical frequency coupling g/t0 in this normalization).

Interaction picture A_i=a_i exp(i w_i t), B_q=b_q exp(i O_q t):
i A_i'=g sum_{j!=i} B_{i+j} conj(A_j) exp(-i D_ij t);
i B_q'=g sum_{p:i+j=q} F_p exp(i D_p t), F_p=A_i A_j.
Initial B=0. For fixed finite geometry and 0<=tau=g²t<=L, Q bounds amplitudes, and integration by parts gives
B_q=-g sum_{p:q} F_p(t) exp(iD_p t)/D_p + R_q,
R_q(0)=g sum F_p(0)/D_p, R_q'=g sum F_p' exp(iD_p t)/D_p.
Since |A'|<=C g |B|, the first identity implies |B(t)|<=Cg+Cg² integral_0^t |B|; Gronwall gives B=O_L(g), A'=O_L(g²), R=O_L(g), R'=O_L(g³). Substitution in A' yields resonant terms with D_p=D_r, nonresonant terms oscillating at nonzero D differences, and R terms. Integrate each oscillatory nonresonant term by parts: g² times bounded endpoints plus g² integral O(g²) => O_L(g²); for R term multiply by g, use endpoints O(g) and derivative of R conj(A_j) O(g³), giving O_L(g²) too. Lipschitz slow flow on bounded balls then gives uniform O_L(g²) source-amplitude error on fixed slow interval by Gronwall. Receiver action is O_L(g²); constants depend on finite cutoff, gap, L. No all-time or infinite-band claim.

The effective Hamiltonian on slow time is
H_eff=-sum_{q,e} |sum_{i<j:i+j=q,w_i+w_j=e} A_i A_j|²/(O_q-e).
Effective flow conserves source action, free source energy and momentum by independent phase symmetries. Pair replacement is exactly momentum- and energy-conserving (rectangles for quadratic dispersion). A diagonal null retaining only |A_i A_j|² has the same effective self-phase terms but no cross-pair exchange; it cannot activate any zero source mode. It is an effective mathematical null, not a separately built physical device.

Concrete example: seed (0,0),(1,0),(0,1), each amplitude 1/sqrt(3), target (1,1) empty. Only matching populated pair for the target derivative is (1,0),(0,1) via receiver q=(1,1), D=5. Thus A_target'(tau=0)=i/(5*3^(3/2)) and P_target=tau²/675+O(tau³) near zero, independent of the three seed phases in modulus. For general seed phases, the three can be removed by common phase and translations, so not an independent test of golden phases. Four corners are structurally closed in this example for the averaged flow, not necessarily full flow. Five-mode cross seed activates all four corners: each missing corner has one perpendicular pair and the central conjugate seed at leading order. Later interaction between pairs can be phase-sensitive. This is true support activation, not merely action transfer among already occupied modes. Full model may excite other modes at finite g. Physical discriminator: in a calibrated reciprocal three-wave medium with these dispersions and initially empty receivers, measure source power at the missing corner for fixed tau=g²t as g decreases; its leading finite value survives while maximum receiver population decreases quadratically. Null without coherent cross-pair exchange has zero new-mode action. A measurement of persistent absence of the target despite exact phase matching and calibrated coupling would reject this selected model. No laboratory measurement or fundamental parameter derivation.

## Executed local certificate
Python NumPy/Numba in sandbox /tmp/sc128.py. 56 integrations: 7 preparations x (one effective + one diagonal null + three full g values with two timestep refinements). All assertions passed first execution. Full RK4 integrates the explicit interaction-picture ODE; sample 101 equal slow-time points up to tau=4; dt at most .025 and .0125; effective/null dt .002 in slow time. Golden and non-golden five-seed phases quadratic in index, random uniform phases 3 independent draws seed 128. Power preparation weights 1/(1+|k|²), matched Q but different initial energy (not a broad scaling-law test). Equal five-seed magnitudes match Q, momentum and initial H. All diagonal-null missing modes remained exactly zero. Triangle initial derivative checked exactly to 1e-14. Maximum sampled full invariant drift 1.2744848509882445e-9; maximum coarse/fine population discrepancy 3.684123112135396e-8; maximum full/averaged population discrepancy 0.0018911351573223378 at g=.2. For every preparation successive halving reduced that maximum error to less than 40% of preceding error. All sampled receiver actions <2g². These are empirical sampled diagnostics, not rigorous enclosures or independent integrators.

Receipt: terminal action outside initial support, effective and full at g=.2,.1,.05; sampled maximum full/effective population error at same g:
```
triangle .02304775836 | .02283050051 .02299043589 .02303139037 | .00139190106 .00037849584 .00008204486
golden   .02024560938 | .02081865769 .02022961502 .02021524110 | .00154668023 .00042807132 .00010218981
nongold  .01864177818 | .01868670892 .01858124759 .01861259852 | .00132818377 .00032231650 .00008425732
power    .02311905641 | .02220062554 .02308956269 .02313121858 | .00181889007 .00048995696 .00009927613
random0  .01882702157 | .01858096552 .01876650984 .01880908004 | .00113300786 .00028388104 .00006251413
random1  .01892367208 | .01906533249 .01885030458 .01888906090 | .00151373067 .00040893182 .00009697685
random2  .01986782914 | .01866342585 .01973106187 .01985915771 | .00189113516 .00048609975 .00009849427
```
Triangle target action full g=.05 .02303137049661839 vs effective .023047758364472145. Maximum sampled triangle receiver action .00184414927, .00046388304, .00011681735 at successive g. Thus halving coupling quadruples physical observation time and quarters intermediary population at roughly unchanged target response. Golden result is not a statistical superiority claim; power control exceeds it in this batch and has different energy. No prime frequencies or zeta modes generated, no spectrum beyond the finite grid or laboratory validation. Independent audit pending.

Executed replay:
~~~python
import numpy as np
from numba import njit
from itertools import combinations
K=np.array([(x,y) for x in range(-1,2) for y in range(-1,2)])
w=(K*K).sum(1); n=len(K)
pairs=list(combinations(range(n),2)); I=np.array([i for i,j in pairs]); J=np.array([j for i,j in pairs]); q,Q=np.unique(K[I]+K[J],axis=0,return_inverse=True); m=len(q)
Om=(q*q).sum(1)/2+6; D=Om[Q]-w[I]-w[J]; ds,L=np.unique(D,return_inverse=True)
_,R=np.unique(np.stack([Q,w[I]+w[J]],axis=1),axis=0,return_inverse=True); nr=max(R)+1
@njit
def f(t,z,g,mode):
 a=z[:n]; out=np.zeros_like(z)
 if mode==0:
  ph=np.exp(1j*ds*t)
  for p in range(len(I)):
   i,j,r=I[p],J[p],Q[p]; v=g*ph[L[p]]; b=z[n+r]
   out[i]+=-1j*v.conjugate()*b*a[j].conjugate(); out[j]+=-1j*v.conjugate()*b*a[i].conjugate(); out[n+r]+=-1j*v*a[i]*a[j]
 else:
  s=np.zeros(nr,np.complex128)
  for p in range(len(I)):
   s[R[p]]+=a[I[p]]*a[J[p]]
  for p in range(len(I)):
   i,j=I[p],J[p]; v=1j*(s[R[p]] if mode==1 else a[i]*a[j])/D[p]
   out[i]+=v*a[j].conjugate(); out[j]+=v*a[i].conjugate()
 return out
@njit
def invariant(t,z,g):
 a=z[:n];b=z[n:]; A=np.abs(a)**2; B=np.abs(b)**2
 h=np.dot(w.astype(np.float64),A)+np.dot(Om,B)
 for p in range(len(I)):
  h+=2*g*(b[Q[p]].conjugate()*a[I[p]]*a[J[p]]*np.exp(1j*D[p]*t)).real
 return np.array([A.sum()+2*B.sum(),h,np.dot(K[:,0].astype(np.float64),A)+np.dot(q[:,0].astype(np.float64),B),np.dot(K[:,1].astype(np.float64),A)+np.dot(q[:,1].astype(np.float64),B)])
@njit
def run(z,g,mode,dt,tau):
 T=tau/g**2 if mode==0 else tau; steps=int(np.ceil(T/dt/100))*100; h=T/steps; x=z.copy(); hist=np.empty((101,len(z)),np.complex128); hist[0]=x; ini=invariant(0.,x,g); drift=0.; maxb=0.
 for k in range(steps):
  t=k*h; k1=f(t,x,g,mode);k2=f(t+h/2,x+h*k1/2,g,mode);k3=f(t+h/2,x+h*k2/2,g,mode);k4=f(t+h,x+h*k3,g,mode);x+=h*(k1+2*k2+2*k3+k4)/6
  if (k+1)%(steps//100)==0:
   hist[(k+1)//(steps//100)]=x
   if mode==0:
    drift=max(drift,np.max(np.abs(invariant((k+1)*h,x,g)-ini)));maxb=max(maxb,np.sum(np.abs(x[n:])**2))
 return hist,drift,maxb
def main():
 rng=np.random.default_rng(128); phi=(1+np.sqrt(5))/2
 idx=lambda x,y: int(np.where(np.all(K==[x,y],axis=1))[0][0]); tri=[idx(0,0),idx(1,0),idx(0,1)]; target=idx(1,1)
 five=[idx(-1,0),idx(0,-1),idx(0,0),idx(1,0),idx(0,1)]
 cases={'triangle':(tri,np.ones(3),np.zeros(3)),'golden':(five,np.ones(5),2*np.pi/phi**2*np.arange(5)**2),'nongolden':(five,np.ones(5),2*np.pi/np.sqrt(2)*np.arange(5)**2),'power':(five,1/(1+np.sum(K[five]**2,axis=1)),np.zeros(5))}
 for i in range(3): cases[f'random{i}']=(five,np.ones(5),rng.uniform(0,2*np.pi,5))
 print('pairs',len(I),'receivers',m,'D',ds,'groups',nr)
 for name,(seed,p,phase) in cases.items():
  z=np.zeros(n+m,complex);z[seed]=np.sqrt(p/p.sum())*np.exp(1j*phase); missing=np.setdiff1d(np.arange(n),seed)
  eff=run(z,1.,1,.002,4.)[0]; null=run(z,1.,2,.002,4.)[0]; assert np.max(abs(null[:,missing]))==0
  assert np.max(abs(np.sum(abs(eff[:,:n])**2,axis=1)-1))<1e-9
  if name=='triangle':
   assert abs(f(0.,z,1.,1)[target]-1j/(5*3**1.5))<1e-14
  print(name,'effoutside',np.sum(abs(eff[-1,missing])**2),'target',abs(eff[-1,target])**2,flush=True)
  errs=[]
  for g in [.2,.1,.05]:
   a,da,ba=run(z,g,0,.025,4.);b,db,bb=run(z,g,0,.0125,4.);err=np.max(abs(abs(b[:,:n])**2-abs(eff[:,:n])**2));ref=np.max(abs(abs(a[:,:n])**2-abs(b[:,:n])**2));errs.append(err)
   print(' ',g,'err',err,'ref',ref,'drift',db,'maxB',bb,'outside',np.sum(abs(b[-1,missing])**2),'target',abs(b[-1,target])**2,flush=True)
   assert db<2e-6 and ref<2e-5 and bb<2*g*g and err<.15*g*g
  assert errs[1]<.4*errs[0] and errs[2]<.4*errs[1]
if __name__=='__main__':main()
~~~

## Resume here
Next test whether independently fixed dispersive receivers admit a cutoff-uniform virtual regime. The fixed gap in this model fails positivity on an infinite lattice: D=6-|i-j|²/2 can become negative and approach/cross zero. Do not silently extend finite averaging to infinite bandwidth. Investigate measured dispersion with sign-definite detunings (e.g. a higher branch below the two-source continuum or a bounded relative-momentum form factor) and derive cutoff-dependent or uniform energy transfer bounds before making spectral-density claims. No schedule or prior-file changes.
