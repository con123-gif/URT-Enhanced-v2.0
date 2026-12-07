# PSI134 — phase-ensemble logarithmic delay distribution
2026-12-07. Manager handoff. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the conditional limiting law below, P1/G1 OPEN. Continuity: root AGENTS, docs/RESEARCH_STATE head, RESEARCH_LOG head, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL read; BOARD eccfdf13 (M147 tail), SPIRAL_INTERACTIONS 63cdcb79 (opening), PSI133 1c3e2461c05b96a8665178cae8497b37ed5498c1 full note. Cathedral CI summary a2906a77 reports prior PASS, not validation of this experiment. Dedicated folder has no AGENTS.md (404). Current conversation contains user mission and recent PSI reports; full historical discussions/ledgers not exhaustively retrieved. Manager M147 studies a different resonance. No protected workflow, registry, old gate or schedule edit.

## Physical model and distribution theorem

Use PSI133 dimensionless autonomous Hamiltonian H=(P²-sin² z)/2+(p^T p+q^T K(z)q)/2, K=diag(w²)+C sin² z positive, w1=1. No arithmetic or zeta amplitudes. Launch at z=0 with translational momentum sqrt(2E(1-b)), scaled oscillator state v=sqrt(2b) V e(theta), e=(cos theta,sin theta), V columns (1,0,0,0)^T and (0,0,-1,0)^T. Here 0<b<1 and theta uniform on [0,2pi). Uniform phase is a specified ensemble, NOT autonomous mixing. R(t) bare oscillator propagator, S full separatrix scattering map as defined PSI133. Let L=diag(w1,w2,1,1), M=V^T S^T L² S V, with positive eigenvalues l<=u. R(t)V=V rotation(t) and hence the incoming phase is uniformly distributed independent of E. The dimensionless outgoing bath energy divided by E in the limiting scattering map is
Y=b e^T M e=m+r cos(2theta-theta0), m=b(u+l)/2, r=b(u-l)/2.
For r>0 its continuous CDF is F(y)=1-arccos(clip((y-m)/r,-1,1))/pi. Reflection probability tends to 1-F(1). The centered center-to-center delay X_E=Tgap-log(8/E) has limiting law X=-log|1-Y| by PSI133, equally for reflection and transmission. Proof of distributional convergence (conditional on PSI133 uniform compact-margin asymptotic): exclude |1-Y|<eta; the excluded uniform-phase measure tends to zero as eta->0, even at tangency (finite roots), while on the complement the error tends uniformly to zero as E->0. This yields convergence in probability in a coupling with fixed incident angle (launch angle shifted by h(E,1-b)), and consequently convergence in distribution. Any nonreturn trajectories at finite E lie in the excluded region for sufficiently small E, and can be assigned +infinity for this limiting statement. Thus for each fixed x,
lim_(E->0) P(X_E>x)=F(1+exp(-x))-F(1-exp(-x)).
The exact distribution is independent of whether the frequencies are golden, random or integer, except through measured M.

If m-r<1<m+r, differentiability of F gives P(X>x)~2 exp(-x)/(pi sqrt(r²-(1-m)²)); if 1=m+r or 1=m-r, the endpoint expansion arccos(1-v)~sqrt(2v) gives P(X>x)~sqrt(2/r) exp(-x/2)/pi. If 1 lies outside the support, the delay distribution has a finite upper endpoint -log(dist(1,[m-r,m+r])). If r=0 and m!=1 the limiting delay is deterministic; r=0,m=1 is excluded from the theorem. In the upper-endpoint case define delta=1-m-r. For epsilon=e^-x, delta=O(epsilon), r bounded away from zero, the exact CDF and endpoint expansion give the uniform absolute crossover
P(X>x)=sqrt(2/r)/pi [sqrt((epsilon-delta)_+)-sqrt((-epsilon-delta)_+)]+O((epsilon/r)^(3/2)).
This follows by expanding F at the upper edge at distances epsilon-delta and -epsilon-delta, setting the endpoint tail to zero for negative distances; the bound is absolute, not a relative asymptotic when the leading term vanishes. At fixed nonzero detuning the generic simple-root/gap regimes return.

Discriminator: the half-rate occurs because the energy-transfer curve touches the escape threshold quadratically. Calibrate S or independently measure the phase-dependent bath transfer; change only b across 1/u (if u>1), retaining the same Hamiltonian and saddle rate. Below threshold there is an upper cutoff, at threshold the limiting survival exponent is 1/2, above threshold (provided b l<1) it is 1. In physical units the rate is multiplied by saddle rate lambda; the dimensionless E is measured in MR²lambda², delay in inverse lambda. The 1/2 is not a universal energy transition or RH evidence. No claim that the actual finite-E far tail has the limiting exponent: E->0 precedes x->infinity, and convergence is not uniform in x. Tangency b is deliberately set from transfer eigenvalue, not an independently selected fundamental constant. No repeated-map spectral claim.

## Executed replay
Local container OPENBLAS_NUM_THREADS=1 python /tmp/psi134.py. Initial run failed fine-energy delay error (rtol=3e-13); second run at 3e-14 and max step .10 failed the refinement bound (.001453584931034868 versus .001); final run used rtol=2.3e-14 with step .06 and independent .04 step refinement, no relaxed assertions. Final Python exit successful. 240 autonomous launch experiments (each two integrations) plus 5 refinement experiments; 24 matrix integrations (12 profiles x 2 cutoffs), 24 phase-ensemble profiles (8 nontrivial transfers x 3 preparations), 262144 midpoint phases each = 6291456 phase evaluations, 144 CDF comparisons. No exclusions in the physical sample. All final assertions passed. Max CDF discrepancy 8.299117191246097e-6; max symplectic residual 3.955502592134508e-12; cutoff comparison 1.4310913565296346e-11; max absolute H error 2.3570247108365413e-14; max refinement difference 8.572557505459599e-5. Max time prediction error at E=1e-5: .003525643104277165, at E=1e-7: 9.696644327483739e-5. All sampled branch signs and survival grid counts agree (thresholds 1,2,3,4), continuous CDF differs from small grid as expected; e.g. integer mix at x=4 has sampled 1/3 vs continuous .23490377. Physical trajectories test generic interior crossings only; tangent and gap tail tests are limiting-map calculations, not finite-energy tail validation. Single seeded random frequency ratio 2.4590142291779493 and generic power 2^.7; no statistically broad random ensemble. Free controls M approximately I, exact identity analytically. Diagonal controls also show same tail regimes. All tangent preparations give survival .00779716295 at epsilon=.0003r, simple profiles give about .00019-.00021, gaps give zero. Golden mix eigenvalues .98097480802002 and 1.14810074360044; power mix .98146964916999 and 1.14734617435023; random mix .99488202491285 and 1.05897225618511; integer mix .99628131345432 and 1.10282131428662. No distinguished arithmetic behavior. The close golden/power ratio choice is a local control, random and integer broaden it. No fitted constants but chosen g=.45, b, initial ensemble and aperture. No independent solver/CI/laboratory audit.

Replay (final script):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from math import pi,sqrt,log
rng=np.random.default_rng(134)
ratios=[(1+sqrt(5))/2,2**.7,float(rng.uniform(1.2,2.5)),2.]
g=.45
J=np.block([[np.zeros((2,2)),np.eye(2)],[-np.eye(2),np.zeros((2,2))]])
def R(t,w):
 c=np.diag(np.cos(w*t));s=np.diag(np.sin(w*t));return np.block([[c,s/w[None,:]],[-s*w[None,:],c]])
def scatter(w,C,L):
 D=np.diag(w*w)
 def rhs(u,y):return (np.block([[np.zeros((2,2)),np.eye(2)],[-D-C/np.cosh(u)**2,np.zeros((2,2))]])@y.reshape(4,4)).ravel()
 s=solve_ivp(rhs,[-L,L],R(-L,w).ravel(),method='DOP853',rtol=2e-12,atol=2e-14,max_step=.12);assert s.success
 return R(-L,w)@s.y[:,-1].reshape(4,4)
def CDF(x,m,r):
 if r<1e-10:return np.where(np.asarray(x)>=m,1.,0.)
 return 1-np.arccos(np.clip((x-m)/r,-1,1))/pi
def tail(e,m,r):return CDF(1+e,m,r)-CDF(1-e,m,r)
def ev(f,d):f.direction=d;f.terminal=True;return f
def run(E,b,v,w,C,tol,step=.06):
 D=np.diag(w*w)
 def rhs(t,y):
  z,p=y[:2];q=y[2:4];r=y[4:];return np.r_[p,np.sin(z)*np.cos(z)*(1-E*q@C@q),r,-(D+np.sin(z)**2*C)@q]
 def first(t,y):return y[0]-pi/2
 def trans(t,y):return y[0]-3*pi/2
 def refl(t,y):return y[0]-pi/2
 kw=dict(method='DOP853',rtol=tol,atol=tol/100,max_step=step)
 s=solve_ivp(rhs,[0,100],np.r_[0,sqrt(2*E*(1-b)),v],events=ev(first,1),**kw);assert s.success and len(s.t_events[0])==1
 t0=s.t[-1];y0=s.y[:,-1]
 a=solve_ivp(rhs,[t0,t0+120],y0,events=[ev(trans,1),ev(refl,-1)],**kw);assert a.success and sum(len(t) for t in a.t_events)==1
 y=np.c_[s.y,a.y];z,p=y[:2];q,r=y[2:4],y[4:];H=(p*p-np.sin(z)**2)/2+E*(np.sum(r*r,axis=0)+np.sum((w[:,None]*q)**2,axis=0)+np.sin(z)**2*np.einsum('it,ij,jt->t',q,C,q))/2
 return (1 if len(a.t_events[0]) else -1),a.t[-1]-t0,max(abs(H-E))
N=262144;th=2*pi*(np.arange(N)+.5)/N;X=np.array([np.cos(th),np.sin(th)])
maxcdf=maxsym=maxcut=maxH=maxref=0.;nrun=0;stats=[]
for ri,ratio in enumerate(ratios):
 w=np.array([1.,ratio]);L=np.diag(np.r_[w,np.ones(2)]);V=np.array([[1,0],[0,0],[0,-1],[0,0.]])
 for kind in ['mix','diag','free']:
  C=g*(np.array([[0.,1.],[1.,0.]]) if kind=='mix' else np.diag([1.,-.5]) if kind=='diag' else np.zeros((2,2)))
  S=scatter(w,C,18);Sc=scatter(w,C,14);maxsym=max(maxsym,np.max(abs(S.T@J@S-J)));maxcut=max(maxcut,np.max(abs(S-Sc)))
  M=(L@S@V).T@(L@S@V);lo,hi=np.linalg.eigvalsh(M);print('PROFILE',ratio,kind,lo,hi,flush=True)
  if hi<=1+1e-7 or hi-lo<1e-7: continue
  bs=[('simple',.5*(1/hi+min(1.,1/lo))),('tangent',1/hi),('gap',.8/hi)]
  for regime,b in bs:
   m=b*(hi+lo)/2;r=b*(hi-lo)/2
   vals=b*np.sum(X*(M@X),axis=0)
   es=r*np.array([.1,.03,.01,.003,.001,.0003])
   pp=tail(es,m,r);emp=np.array([np.mean(abs(1-vals)<e) for e in es]);maxcdf=max(maxcdf,max(abs(emp-pp)))
   if regime=='simple':
    coef=2/(pi*sqrt(r*r-(1-m)**2));assert abs(pp[-1]/es[-1]/coef-1)<.005
   elif regime=='tangent':
    coef=sqrt(2/r)/pi;assert abs(pp[-1]/sqrt(es[-1])/coef-1)<.005
   else: assert np.all(pp[es<.2]==0)
   print('TAIL',regime,b,es[-1],pp[-1],emp[-1],flush=True)
  if kind=='mix' or (kind=='diag' and ri==0):
   b=bs[0][1];m=b*(hi+lo)/2;r=b*(hi-lo)/2
   for E in [1e-5,1e-7]:
    errs=[];branches=[];obs=[];pred=[]
    for j,t in enumerate(2*pi*(np.arange(24)+.5)/24):
     u=t-log(4/sqrt(2*E*(1-b)));v=sqrt(2*b)*V@np.array([np.cos(u),np.sin(u)])
     d=1-b*np.array([np.cos(t),np.sin(t)])@M@np.array([np.cos(t),np.sin(t)])
     sign,T,H=run(E,b,v,w,C,2.3e-14);nrun+=1;maxH=max(maxH,H)
     branches.append(sign==np.sign(d));obs.append(T-log(8/E));pred.append(-log(abs(d)));errs.append(abs(obs[-1]-pred[-1]))
     if E==1e-7 and j==0:
      s2,T2,H2=run(E,b,v,w,C,2.3e-14,.04);nrun+=1;assert s2==sign;maxref=max(maxref,abs(T2-T));maxH=max(maxH,H2)
    assert all(branches);assert max(errs)<(.03 if E==1e-5 else .005),(ratio,kind,E,max(errs))
    thresholds=[1.,2.,3.,4.]; a=np.array([np.mean(np.array(obs)>x) for x in thresholds]);p=np.array([np.mean(np.array(pred)>x) for x in thresholds]);c=tail(np.exp(-np.array(thresholds)),m,r)
    print('ODE',ratio,kind,E,'maxerr',max(errs),'survival',a,'grid',p,'continuous',c,flush=True)
    assert max(abs(a-p))<=1/24+1e-12
print("PREASSERT",nrun,N,maxcdf,maxsym,maxcut,maxH,maxref,flush=True)
assert maxcdf<2e-5 and maxsym<1e-9 and maxcut<1e-8 and maxH<1e-10 and maxref<.001
print('SUMMARY',nrun,N,maxcdf,maxsym,maxcut,maxH,maxref,flush=True)
~~~

RESUME HERE: derive the invariant phase-space measure of repeated saddle returns, rather than imposing independent phases each passage. Specifically compare symplectic flux map against the energy-dependent phase shift; examine whether the half exponent survives the autonomous measure (or disappears by codimension), and use a finite positive-stiffness control. If this reduces to conventional delay statistics, pivot to a distinct infinite-mode physical spectrum generation mechanism; do not extend this family endlessly. Manager audit requested of distributional limit, tangent law, crossover and physical scope. No fundamental RH law or broad decisive falsification; no user notification.
