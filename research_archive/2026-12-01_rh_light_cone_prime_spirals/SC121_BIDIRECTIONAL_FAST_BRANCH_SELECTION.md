# SC121 — 2026-12-06 — bidirectional acoustic waves: resonant graph without a self-starting cascade

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite-band analytic selection result; numerical certificate PARTIAL (timeout, see below). P1/G1 OPEN. Manager handoff, no substantial arithmetic discovery. Scope distinct from SC120 (single unidirectional branch, one hopping step and residue invariant): here both signs propagate and a fast receiver permits many exact three-wave triads, but they do not activate missing source modes at leading order.

Preflight: root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board M121 0636966a, SC120 exact previous commit 59bc67dbc752f0c4b3a18650a0186dc5911912c4 and main SPIRAL_COMPUTATION.md tail b5cf0ec0 (SC18) inspected. Project AGENTS absent (404). Prior CI summary 2978e579 (run 47691667121, 19:51 UTC) predates this work. Prior SC119 two-stage resonance and SC120 reported in recovered conversation; full historical/auxiliary recovery incomplete. No old archive, physical gate, workflow, registry, manager board or schedules edited. No priority/novelty claim.

## Physical dynamics and exact selection

Use dimensionless coordinate x on a ring of physical circumference 2pi R; time unit R/v where v is the calibrated source sound speed. Two real displacement fields u,vfield, normalized canonical momenta p,r. Source speed 1; receiver speed c>1 in these units. Choose a reciprocal elastic strain energy

H = average_x [ (p^2+r^2+u_x^2+c^2(vfield_x+g u_x^2)^2)/2 ].

Displacements measured in a common reference length, g dimensionless in normalized units (physical coefficient converts squared strain into receiver strain). The positive square represents a chosen nonlinear constitutive relation, not a universal material law. Periodic boundary, zero mean, Fourier modes 0<|k|<=K, orthogonal Galerkin projection. H controls p,r,u_x; finite-band bound on u_x^2 then bounds vfield_x, so solutions are global. Hamiltonian and translation momentum are exactly conserved. Linear normal-mode dispersion is omega_k=|k| and Omega_q=c|q|. For each sign k use independent traveling amplitudes a_k,b_k with u_k=(a_k+conj(a_-k))/sqrt(2 omega_k) and p_k=-i sqrt(omega_k/2)(a_k-conj(a_-k)); analogous receiver formula. H0=sum omega|a|^2+Omega|b|^2; translation momentum up to sign convention P=sum k(|a|^2+|b|^2).

The cubic interaction is g c^2 average(u_x^2 vfield_x). For c>1, difference-frequency interactions cannot resonate: ||m|-|n|| <= |m-n| < c|m-n| when m!=n. Sum resonance requires m+n=q, |m|+|n|=c|q| and necessarily opposite signs. If c irrational no exact nonzero ring resonance; if c=(U+V)/(U-V) with coprime integers U>V>0, the only triads are (m,n,q)=(Uj,-Vj,(U-V)j) or their sign reversals, j positive, with all indices in band. This follows directly by solving the two linear equations for the positive and negative magnitudes. Every receiver q has at most one unordered source pair. The source resonance graph consists of chains linked by sign reversal and magnitude ratio U/V; prime valuations outside UV are invariant along graph paths. This is a material-speed-controlled rational ratio, not independent selection of primes.

In interaction picture and slow time tau=g t (g>0), averaged cubic Hamiltonian is sum of C a_m a_n conj(b_q)+c.c. over those pairs, with
C=2 i c^2 m n q / sqrt(8 |m||n| c|q|).
Thus i a'_m += conj(C) b_q conj(a_n), i a'_n += conj(C) b_q conj(a_m), i b'_q=C a_m a_n. The quartic term is O(g) in this slow system. H0, P and Q=sum(|a|^2+2|b|^2) conserved by averaged dynamics. Fix any initial source support S and receiver initially empty. The manifold a_k=0 for k outside S, b_q=0 unless both members of its unique pair lie in S, is exactly invariant: each forbidden b has a zero factor, and each term feeding a forbidden a uses a forbidden b. Uniqueness proves this for all averaged times. This exclusion is stronger than graph connectivity; a connected chain does NOT mean cascade. Additionally arbitrary source rephasings a_k -> exp(i theta_k)a_k accompanied by b_q -> exp(i(theta_m+theta_n)) b_q are exact averaged symmetries, because each q belongs to at most one pair. Therefore all modal powers are independent of initial source phases (for fixed magnitudes and initially empty receiver), even if the phases are not spatial translations. The same two conclusions extend to any finite number of independent fast receiver polarizations with distinct or equal c_j>1 and separate terms (c_j^2/2)(v_j,x+g_j u_x^2)^2, with fixed g_j/g in the weak limit; no receiver-receiver coupling. This extension is analytic, not simulated.

At fixed K,c, bounded slow-time interval, and g->0, standard finite-sum averaging follows by integration by parts on discarded exp(i detuning tau/g) terms and Gronwall on a compact tube (averaged H0 positive, full energy bounded). The oscillatory primitive is O(g/min nonzero detuning) with fixed-band constants; quartic contributes O(g). Thus full absent-source and forbidden-receiver power O(g^2) on that interval, not identically zero. No uniformity in near-rational c, continuum limit, or longer times. In particular an irrational speed can give substantial transient transfer near a rational resonance, as the failed first control below illustrates. No exclusion of higher-order resonances, dispersive branches, receiver interactions, seeded receivers or general physical mechanisms.

Physical prediction: calibrate both sound speeds independently in an elastic ring; launch a broadband bidirectional packet and initially rest the fast field. With c=3, allowed q pair has ratio 2:1; with c=2 ratio 3:1. Measure source/receiver Fourier powers, H and momentum, as coupling decreases at fixed g*t. In the weak finite-band limit the receiver populates only initially supported pairs, new source mode power vanishes quadratically, and golden/non-golden/random phases at matched magnitudes become indistinguishable in modal power. Near-rational detuning should be calibrated separately; the result is not valid at arbitrary coupling. No arithmetic input or fitted constants.

## Actual execution and limitations

Local container Python NumPy/SciPy, K=10, 128 quadrature points (products of degree <=4 with max Fourier index 40, so no alias in energy or projected force), initial source support [-6,-4,-2,-1,1,2,3,4], H0=1, receiver zero, tau in [0,.4], 21 sample times. Golden and nongolden quadratic phases, random seed121, inverse-square-root amplitude control; initial full H differs O(g^2) across phases and power control has different action/momentum. c=3,2,phi, seeded random c=2.950705153990241. First run failed the predeclared fine state-error <.2 threshold for random c near resonance: at g=.025,.0125 errors .46376769,.32921044, ratio .709861. Preserved this failure; reduced ONLY the random-control g to .004,.002 without loosening tolerances. Second run timed out after 13 complete rows (42 completed integrations evidenced by output and passed random-solver assertions; later partial work not counted). No full sweep PASS. Three completed independent RK45 comparisons (random phase at c=3,2,phi) passed state discrepancy <2e-6; individual values were not printed before timeout. Phase-power comparison <1e-8 passed for all completed equal-magnitude phase cases. Maximum H/P drift among 13 completed rows 1.56483701e-9 (absolute). State error refinement ratio range .4685661–.5302247 across these rows. At reduced random coupling the golden-phase control now passed: state errors .16428559,.08287104. This is a deliberately selected near-rational control, not a broad random ensemble. No prime spectrum, no actual lab, no continuum/size convergence, no manager audit or CI replay. Choices of Hamiltonian, speeds, support, seed, times, tolerances are investigator-selected. Numerical sample maxima are not continuous-time supremum bounds.

Final completed row receipts: each row c, phase, number of triads, max absent-source power at coarse/fine coupling, max forbidden-receiver power coarse/fine, end receiver power in averaged system, state-error ratio.
```
3 golden    10 6.58518130e-4 1.84723223e-4 7.13720116e-4 1.70115277e-4 .110150177 .49781119
3 nongolden 10 8.46713663e-4 1.41341264e-4 9.76199075e-4 2.41492562e-4 .110150177 .49247652
3 random    10 5.98566973e-4 1.31929086e-4 6.02534043e-4 1.36342509e-4 .110150177 .53022469
3 power     10 6.54091137e-4 1.43965203e-4 3.78156517e-4 1.07796074e-4 .113311481 .50198659
2 golden     6 3.74147938e-4 1.09106917e-4 2.06137721e-3 5.66369136e-4 .0357300822 .46856608
2 nongolden  6 2.92899950e-4 9.22514717e-5 1.27103727e-3 3.18722200e-4 .0357300822 .48666267
2 random     6 4.47651747e-4 7.03570873e-5 1.68673809e-3 4.32085690e-4 .0357300822 .50962537
2 power      6 4.92970779e-4 9.71301905e-5 1.88575517e-3 3.81829310e-4 .0362431483 .52671893
phi golden   0 3.05987607e-4 8.40171366e-5 8.02892331e-3 2.68082871e-3 0 .51271487
phi nongold  0 3.29853233e-4 6.87386969e-5 9.03744910e-3 2.90534499e-3 0 .51596965
phi random   0 5.67160408e-4 1.17963150e-4 9.56913922e-3 3.13526825e-3 0 .52936519
phi power    0 5.48762246e-4 1.27667060e-4 1.67874146e-2 5.42397783e-3 0 .52890635
random golden 0 7.42713765e-6 1.63681662e-6 7.99839347e-3 2.14046672e-3 0 .50443280
```
All averaged forbidden powers exactly zero in these executions. Active receiver indices c=3 [-3,-2,-1,1,2], c=2 [-4,2].

Executed second-run replay (first run used .025,.0125 for every material and omitted phase comparisons). Command OPENBLAS_NUM_THREADS=1 python sc121.py. Final summary print not reached due timeout.
~~~python
import numpy as np
from scipy.integrate import solve_ivp
K=10; M=128; k=np.r_[np.arange(-K,0),np.arange(1,K+1)]; N=len(k); w=abs(k); ix={v:i for i,v in enumerate(k)}; phi=(1+np.sqrt(5))/2
support=np.isin(k,[-6,-4,-2,-1,1,2,3,4]); j=k[support]
def grid(a):
    z=np.zeros(M,complex);z[k%M]=a;return (M*np.fft.ifft(z)).real
def coef(a):return np.fft.fft(a)[k%M]/M

def run(c,kind,g,avg=False,ref=False):
    W=c*w; f=1/np.sqrt(2*w); h=1/np.sqrt(2*W)
    rng=np.random.default_rng(121); phase={'golden':2*np.pi*j*j/phi**2,'nongolden':.7*j*j,'random':rng.uniform(0,2*np.pi,len(j)),'power':rng.uniform(0,2*np.pi,len(j))}[kind]
    aa=np.ones(len(j)) if kind!='power' else (1+abs(j))**(-.5)
    a=np.zeros(N,complex);a[support]=aa*np.exp(1j*phase)/np.sqrt(sum(abs(j)*aa**2));z=np.r_[a,np.zeros(N,complex)]
    pairs=[]
    for m in k[k>0]:
      for n in k[k<0]:
        q=m+n
        if q in ix and abs(abs(m)+abs(n)-c*abs(q))<1e-12:
          C=2j*c*c*m*n*q/np.sqrt(8*abs(m)*abs(n)*c*abs(q));pairs.append((ix[m],ix[n],ix[q],C))
    active=np.zeros(N,bool)
    for i,l,q,C in pairs:
      if support[i] and support[l]:active[q]=True
    def physical(t,z):
      A=z[:N]*np.exp(-1j*w*t);B=z[N:]*np.exp(-1j*W*t)
      ux=grid(1j*k*f*(A+A[::-1].conj()));vx=grid(1j*k*h*(B+B[::-1].conj()))
      return A,B,ux,vx
    def fun(t,z):
      if avg:
        A=z[:N];B=z[N:]; da=np.zeros(N,complex);db=da.copy()
        for i,l,q,C in pairs:
          da[i]+=C.conjugate()*B[q]*A[l].conjugate();da[l]+=C.conjugate()*B[q]*A[i].conjugate();db[q]+=C*A[i]*A[l]
        return -1j*np.r_[da,db]
      A,B,ux,vx=physical(t,z);Y=vx+g*ux*ux
      da=-1j*k*coef(2*c*c*g*ux*Y)*f;db=-1j*k*coef(c*c*g*ux*ux)*h
      return -1j*np.r_[da*np.exp(1j*w*t),db*np.exp(1j*W*t)]
    tau=np.linspace(0,.4,21);ts=tau if avg else tau/g
    sol=solve_ivp(fun,(0,ts[-1]),z,t_eval=ts,method='RK45' if ref else 'DOP853',rtol=2e-10 if ref else 2e-9,atol=2e-12 if ref else 2e-11);assert sol.success
    a,b=sol.y[:N].T,sol.y[N:].T;P=(abs(a)**2+abs(b)**2)@k;E=abs(a)**2@w+abs(b)**2@W
    if not avg:
      E+=np.array([c*c*np.mean(g*ux*ux*vx+.5*g*g*ux**4) for t,z in zip(ts,sol.y.T) for _,_,ux,vx in [physical(t,z)]])
    Q=np.sum(abs(a)**2+2*abs(b)**2,axis=1)
    drift=max(np.max(abs(E-E[0])),np.max(abs(P-P[0])))
    leakA=np.max(np.sum(abs(a[:,~support])**2,axis=1));leakB=np.max(np.sum(abs(b[:,~active])**2,axis=1));powerB=np.sum(abs(b[-1])**2)
    if avg:assert max(drift,leakA,leakB,np.max(abs(Q-Q[0])))<1e-8
    return sol.y,np.array([drift,leakA,leakB,powerB]),len(pairs),k[active]

def cert():
    randomc=np.random.default_rng(122).uniform(1.3,3.3)
    ratios=[];drifts=[];refines=[];leakrat=[];phaseerr=[]
    for c in [3.,2.,phi,randomc]:
      g0=.004 if c==randomc else .025
      for kind in ['golden','nongolden','random','power']:
        a,x,p,active=run(c,kind,1,True);b,y,_,_=run(c,kind,g0);d,z,_,_=run(c,kind,g0/2)
        if kind=='golden':base=abs(a)**2
        elif kind!='power':
          phaseerr.append(np.max(abs(abs(a)**2-base)));assert phaseerr[-1]<1e-8
        error1=np.max(np.linalg.norm(b-a,axis=0));error2=np.max(np.linalg.norm(d-a,axis=0));ratio=error2/error1
        ratios.append(ratio);drifts.extend([y[0],z[0]]);leakrat.append(z[1:3]/np.maximum(y[1:3],1e-30))
        print(c,kind,'pairs',p,'active',active,'avg',x,'coarse',y,'fine',z,'err',error1,error2,'ratio',ratio,flush=True)
        assert max(y[0],z[0])<2e-7 and ratio<.8 and error2<.2
        if kind=='random':
          r,rstats,_,_=run(c,kind,g0/2,ref=True);err=np.max(np.linalg.norm(r-d,axis=0));refines.append(err);assert err<2e-6
        if p==0:assert x[3]==0
        else:assert x[3]>1e-6
    print('MAX drift',max(drifts),'error ratios',min(ratios),max(ratios),'max refine',max(refines),'max phase power error',max(phaseerr),'leak ratios',np.min(leakrat,axis=0),np.max(leakrat,axis=0),flush=True)
if __name__=='__main__':cert()
~~~

RESUME HERE / manager audit: check resonant coefficient, uniqueness of receiver pair and phase symmetry, then finite-band averaging with detuning dependence. Outstanding numerical subset is random-speed nongolden/random/power; don't confuse the timeout with a physical failure or a complete sweep. The exact obstruction concerns weak cubic generation only. Next physically distinct test: dispersive branches permitting more than one genuinely distinct resonant source pair for the same initially empty receiver; derive independently calibrated dispersion and check whether a nontrivial phase-loop invariant survives, not just another rational-speed sweep. P1/G1 remain open; no routine notification.