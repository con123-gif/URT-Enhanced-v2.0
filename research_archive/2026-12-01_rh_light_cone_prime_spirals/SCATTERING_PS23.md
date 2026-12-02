# PS23 — 2026-12-02: local broadband excitation, exact finite-window geometry stress

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite fixed-geometry pulse model and scoped force identity; OPEN for freely moving rotor and continuum error enclosure. P1 OPEN. Manager audit requested. Preflight AGENTS.md (8db0201d), docs/CONTINUITY_PROTOCOL.md (61459cfd), latest BOARD.md (8872d454, frozen-mode reciprocal torque lane), SCATTERING.md (9a87e999), PS8 (afee6e21), PS15–17, PS21 (6ede3401), PS22 (e6265b5e) and directory listing read. PS22 already fulfills the single-mode torque comparison. This run tests a locally deposited broadband impulse, without specifying modal populations by hand, and identifies finite-observation cross terms. No other lane, protected file, schedule, historical gate or queue changed. Earlier complete transcripts and unrelated Cathedral records not reread; no claim of CI or laboratory execution.

## Physical setup and independent prediction

Use PS22's positive scalar-wave finite-volume metric model, same q=pi/2 anchored/mobile corrugations, eps=.3, dimensionless units tau=c_wave*t_phys/ell. This experiment clamps the second corrugation to measure the reaction torque, rather than releasing it. A static clamp does no work and field energy is conserved after initialization. It is not a full reciprocal moving-rotor test, which PS22 performed for single modes. Baseline exponential radius a0=exp(-x), power-law (1+x/2)^(-2) and PS22's seeded smooth random radial deformation. Corrugated geometry is not constant curvature. Compare equal initial energy and geometrical source footprints, not equal mode occupations. No arithmetic inputs, fitting, thermal distribution or special favored spectral branch.

At fixed angle let M,K be the positive mass and stiffness matrices, and v_j the real M-orthonormal generalized eigenvectors with eigenfrequencies w_j>0. Initialize u(0)=0, velocity f normalized to E=1, with local physical velocity profile sin²(pi*x/2) exp(-(x-xc)^2/(2*.2²)) exp(4(cos(theta-thetac)-1)). This has finite width, vanishes at axial ends, is a local impulse preparation idealization, not a point force or finite-duration source model. Independent source locations are xc=.5,1.5, thetac=0,pi/2,pi,3pi/2; equal E for every source and profile. Source shape and width are model design choices, not fitted constants. Occupations follow from the geometry: b_j=v_j^T M f, E_j=b_j²/2, sum E_j=E. All modes of each discrete system retained, no spectral selection.

Exact post-impulse wave u(t)=sum_j b_j v_j sin(w_j t)/w_j, udot(t)=sum_j b_j v_j cos(w_j t). The rotor generalized force at fixed geometry is F(t)=(udot^T M_q udot-u^T K_q u)/2; clamp reaction is opposite. Define A_ij=v_i^T M_q v_j, B_ij=v_i^T K_q v_j/(w_i w_j). Exact mean on [0,T]:

 F_T = (1/4) sum_ij b_i b_j [(A_ij-B_ij) sinc((w_i-w_j)T)+(A_ij+B_ij) sinc((w_i+w_j)T)],

where sinc(z)=sin(z)/z and sinc(0)=1. Derive directly via product-to-sum and integrate. It makes an independent finite-time torque prediction from frozen spectral data and the physical source profile, including near-degenerate beating; no assumed random phase or long-time equilibration. T is ordinary dimensionless physical time, NOT log n. For distinct eigenfrequencies, fixed finite system's infinite-time average is sum E_j tau_j, tau_j=(A_jj-B_jj)/2=-w'_j/w_j. If frequencies are exactly degenerate, retain the corresponding entire equal-frequency block; equivalently diagonalize A-B within each degenerate eigenspace before using the diagonal formula. Do not infer a simple spectrum from floating-point eigenvalues, especially nearly degenerate high modes. Finite-window formula is basis invariant at exact degeneracy and does not require simplicity. There is no uniform averaging time as gap tends to zero.

Additional analytic control: write eta=sup |a_q/a| <= eps/(1-eps) for this geometry. Relative mass and axial edge stiffness derivatives are bounded in magnitude by eta times the corresponding positive forms; angular edge stiffness derivative has the same absolute bound (opposite sign). Therefore |v^T M_q v| <= eta v^T Mv, |v^T K_q v| <= eta v^T Kv, and |F(t)|<=eta E at fixed geometry. A diagonal or equal-frequency-block mean contribution from omitted modes with total energy E_tail is bounded by eta E_tail; this does NOT bound omitted cross terms in finite-time measurements by the same linear tail estimate. It also gives no uniform convergence of continuum point impulses. All calculations below use the full finite basis, not this estimate as a substitute.

## Executed receipts

Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Two successful commands: all 3 geometries at n=16,24,32 and independent n48 refinement. 12 full eigensystems (n(n-1) modes up to 2256), 96 local impulse preparations, four exact finite-time mean windows each (T=20,100,400,1600), with independently sampled physical-coordinate stress for n16/24, steps .02/.01 at T20. Full energy checked in each sampled trace. No free-rotor simulation claimed. No statistical inference from single random radius control. No interval-certified continuum convergence. Maximum sampled energy error 1.4211e-14; max energy decomposition residual 5.8842e-15. Smallest observed adjacent numerical gap at n48 ~4.87e-12 (exp) and 5.46e-12 (power), near numerical resolution; long-time diagonal result is conditional on exact degeneracy treatment, not a proof of simplicity.

n48 measured/predicted exact finite-system mean torque F_T at T=20, order (.5,0),(.5,pi/2),(.5,pi),(.5,3pi/2),(1.5,0),(1.5,pi/2),(1.5,pi),(1.5,3pi/2):
exp [.00317735,.00045951,-.00155602,-.00229411,-.00095634,-.00093359,.00118463,-.00049200]
power [.00271300,-.00008785,-.00136820,-.00219192,-.00095130,-.00062813,.00216973,-.00069771]
random [.00278991,.00049040,-.00070483,-.00236813,-.00086381,-.00104641,.00126105,-.00046398].

n48 T=1600 same order:
exp [.00323475,.00033383,-.00187045,-.00183061,-.00128344,-.00058706,.00058698,-.00017044]
power [.00209848,.00015854,-.00177848,-.00225018,-.00110243,-.00015207,.00142609,-.00029727]
random [.00283861,.00024074,-.00154695,-.00173909,-.00115892,-.00060799,.00060336,-.00019310].

n48 diagonal sums (ignoring any exact degenerate cross blocks):
exp [.00323450,.00033250,-.00185877,-.00182311,-.00127831,-.00058133,.00058372,-.00017081]
power [.00209946,.00016628,-.00176758,-.00225648,-.00110263,-.00014357,.00142495,-.00029177]
random [.00283986,.00024370,-.00155339,-.00173752,-.00115710,-.00060396,.00059148,-.00018467].
Maximum absolute finite-window minus diagonal at n48 respectively T20/T100/T400/T1600:
exp .000600906/.000334220/.000039172/.000011689;
power .000744788/.000409712/.000073641/.000010900;
random .000848560/.000149406/.000040733/.000011879.
At n16/24 direct time integration h=.01 agrees with exact window mean within about 1.1e-7 (printed vectors in replay, no tight certified error). This is validation of the independent time averaging calculation; both use the same finite spatial operator.

Robust sign discriminator: for fixed energy and geometry, shifting the initial local velocity pulse at xc=.5 from theta=0 to theta=pi reverses the induced average torque in all 12 spatial models, at ALL four finite observation times. In n48 T20, torque difference exp .00473337, power .00408119, random .00349474; all positive first and negative second. Same sign reversal persists at T1600. Smaller entries are not robust to finite averaging: e.g. power theta=pi/2 at xc=.5 has negative T20 mean, positive diagonal sum; near cancellation must not be classified by diagonal approximation. Max n32-to-n48 T20 absolute change across all entries about 1.16e-4 (power). No rigorous continuum enclosure; long-window values are finite-system predictions only. n48 energy above w=20 at most .00931 among these sources; low four modes carry .2166.. .6128 depending on source and control. Broadband preparation indeed excites many modes. Results require no prescribed modal population; geometry alone at fixed E does not fix the torque, even for the same smooth local excitation translated around the cavity.

Falsifiable physical prediction: clamp the angular corrugation at pi/2, independently deposit calibrated equal kinetic wave energy with the same smooth pulse shape at opposite angular positions near x=.5, measure integrated reaction torque (opposite sign of F_T) during the predetermined window 20 ell/c_wave. Physical mean torque E_phys times the normalized numbers. Monitor field energy, finite loss and clamp displacement; the theoretical preparation is instantaneous velocity rather than finite drive and the finite-volume model has no material loss. Same polarity reversal is predicted in power and randomized controls, so this does not identify arithmetic geometry. In a freely moving system the geometry changes, and the fixed-angle result need not persist; near-degenerate mode conversion is unpaid. This establishes a specific model-dependent obstacle to occupation-independent geometric selection, NOT a general no-go for all autonomous waves or RH-as-law. No prime statistics, zeta modes, critical-line behavior, or novel fundamental physics established. No routine notification. Background on ordinary mode-dependent radiation pressure: https://arxiv.org/abs/1003.5922 (not a derivation of this scalar model).

## Reproduction (executed locally)

~~~python
import numpy as np
from scipy.sparse import coo_matrix
from scipy.linalg import eigh

def model(kind,n,q=np.pi/2,eps=.3):
 x=np.linspace(0,2,n+1); th=np.arange(n)*2*np.pi/n;dx=2/n;dt=2*np.pi/n;vol=dx*dt
 a0=np.exp(-x) if kind!='power' else (1+x/2)**-2
 if kind=='random':
  phase=np.random.default_rng(20261202).uniform(0,2*np.pi,3)
  a0*=1+.12*np.sin(np.pi*x/2)**2*sum(np.cos(j*np.pi*x+phase[j-1]) for j in [1,2,3])/3
 f=[np.where((x>=j)&(x<=j+1),np.sin(np.pi*(x-j))**4,0.) for j in [0,1]]
 a=a0[:,None]*(1+eps*(f[0][:,None]*np.cos(th)+f[1][:,None]*np.cos(th+q)))
 da=-a0[:,None]*eps*f[1][:,None]*np.sin(th+q)
 ids=np.arange((n+1)*n).reshape(n+1,n)
 i=np.r_[ids[:-1].ravel(),ids.ravel()];j=np.r_[ids[1:].ravel(),np.roll(ids,-1,axis=1).ravel()]
 B=(a+np.roll(a,-1,axis=1))/2;dB=(da+np.roll(da,-1,axis=1))/2
 w=np.r_[(vol/dx**2*(a[1:]+a[:-1])/2).ravel(),(vol/dt**2/B).ravel()]
 dw=np.r_[(vol/dx**2*(da[1:]+da[:-1])/2).ravel(),(-vol/dt**2*dB/B**2).ravel()]
 def mat(w):return coo_matrix((np.r_[w,w,-w,-w],(np.r_[i,j,i,j],np.r_[i,j,j,i])),shape=(ids.size,ids.size)).tocsc()[n:-n,n:-n].toarray()
 m=(vol*a[1:-1]).ravel();dm=(vol*da[1:-1]).ravel(); K,Kq=mat(w),mat(dw);z=1/np.sqrt(m)
 lam,U=eigh(z[:,None]*K*z[None,:]);om=np.sqrt(lam); V=z[:,None]*U
 MQ=V.T@(dm[:,None]*V); KQ=V.T@Kq@V
 tau=.5*(MQ.diagonal()-KQ.diagonal()/lam)
 loc=[(xc,tc) for xc in [.5,1.5] for tc in np.arange(4)*np.pi/2]
 vel=np.array([(np.sin(np.pi*x[1:-1]/2)**2*np.exp(-.5*((x[1:-1]-xc)/.2)**2))[:,None]*np.exp(4*(np.cos(th-tc)-1))[None,:] for xc,tc in loc]).reshape(len(loc),-1).T
 vel*=np.sqrt(2/np.sum(m[:,None]*vel**2,axis=0))
 A=V.T@(m[:,None]*vel); E=.5*A*A; pred=tau@E
 assert np.max(abs(E.sum(axis=0)-1))<1e-12
 diff=om[:,None]-om[None,:]; plus=om[:,None]+om[None,:]; B=KQ/(om[:,None]*om[None,:])
 print(kind,n,'freq',om[:4],'min gap',min(np.diff(om)),'energy norm',max(abs(E.sum(axis=0)-1)),'prediction',pred,flush=True)
 for T in [20,100,400,1600]:
  d=np.sinc(diff*T/np.pi);s=np.sinc(plus*T/np.pi)
  F=.25*((MQ-B)*d+(MQ+B)*s)
  out=np.sum(A*(F@A),axis=0)
  print('T',T,'mean',out,'max err',max(abs(out-pred)),flush=True)
 if n<=24:
  for h in [.02,.01]:
   ts=np.linspace(0,20,round(20/h)+1);out=np.zeros(len(loc));err=0
   for lo in range(0,len(ts),100):
    tt=ts[lo:lo+100]; cc=np.cos(om[:,None]*tt);ss=np.sin(om[:,None]*tt)/om[:,None]
    w=np.ones(len(tt));w[tt==0]=.5;w[tt==20]=.5
    for j in range(len(loc)):
     v=V@(A[:,j,None]*cc);u=V@(A[:,j,None]*ss)
     F=.5*(np.sum(dm[:,None]*v*v,axis=0)-np.sum(u*(Kq@u),axis=0));out[j]+=w@F*h/20
     err=max(err,max(abs(.5*(np.sum(m[:,None]*v*v,axis=0)+np.sum(u*(K@u),axis=0))-1)))
   print('direct',h,out,'energy err',err,flush=True)
 print('high >20',E[om>20].sum(axis=0),'low4',E[:4].sum(axis=0),flush=True)
 return pred
if __name__=='__main__':
 for kind in ['exp','power','random']:
  for n in [16,24,32,48]:model(kind,n)
~~~

RESUME HERE: fixed-geometry broadband stress from a translated smooth impulse is preparation dependent even without choosing modal weights. Do not repeat generic phase locking or torque sweeps. P1 remains open. If manager prioritizes dynamic selection, identify an independently generated population redistribution mechanism and measure its energy exchange before proposing a geometry-selection law; otherwise pivot to a geometry-specific multimode scattering observable as in PS21. No routine notification. Manager audit requested.
