# PSI40 — 2026-12-03 — coherent many-port threshold with signed quadrature and local transport

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped scattering identity; P1/G1 OPEN. No notification: ordinary band-edge physics, not an arithmetic discovery.

Preflight: root AGENTS 8db0201d, continuity 61459cfd, BOARD M46 (658432106d71ba5f5d25c678ebd32267133d892e), owned SPIRAL_INTERACTIONS.md tail, directory listing, PSI23/24/27 and latest PSI39 (06974cce8a05ffe397ee3aa37f6e524d82e56bd9), supplied conversation. PSI39 has reciprocal oscillator sidebands and exact energy-current ledger. This distinct experiment isolates stationary threshold scattering with propagating and evanescent channels, many-port complex interference, and independent finite-time packet transport. M46 requests many-channel escape/return local flux, not rotor holonomy. Full historical transcripts and unrelated Cathedral/peer archives not exhausted; dedicated AGENTS absent. Standard surface Green function and Caroli transmission are established (https://cpoli.github.io/tbkit/api/gallery/tight_binding/plot_surface_greens_function.html and https://cpoli.github.io/tbkit/tbkit.html, inspected). No claim of priority.

## Physical model and exact prediction

One hub h, onsite e0, coupled with real positive v_j to the first site of semi-infinite leads. Lead j has onsite eps_j and nearest-neighbor hopping -J_j, J_j>0. The autonomous Hamiltonian is H=e0|h|²+sum_j,n eps_j |u_jn|²-2 Re sum_j [v_j conj(h)u_j0+J_j sum_n conj(u_jn)u_j,n+1]. Equations i udot=partial H/partial conj(u). Total action A and energy H conserved; physical units action A0, time t0, energy A0/t0; frequency parameters in t0^-1. Relative frequencies can be shifted by a common carrier, adding carrier*A to H, without changing scattering probabilities. No primes, zeta, logarithmic frequencies or golden ratio in native equation. Static, independently calibrated couplers, not a model of their own formation.

At frequency E, let z_j=e^(ik_j) with E=eps_j-J_j(z_j+z_j^-1), positive velocity 2J_j sin k_j for open channels. Outside band take real root |z_j|<1. Boundary solution u_jn=a_j z_j^-n+b_j z_j^n with a_j=0 in closed channels; threshold root ±1 is understood by one-sided limits. Boundary equation gives b_j=z_j v_j h/J_j-z_j² a_j. Hence G=(E-e0+sum v_j² z_j/J_j)^-1 and h=iG sum_open sqrt(Gamma_j) z_j A_j with incoming flux amplitude A_j=sqrt(2J_j Im z_j)*a_j and Gamma_j=2v_j² Im z_j/J_j. Outgoing flux amplitudes obey S_phys=Z S Z, Z=diag(z_j) on open ports, S=-I+iG w w^T, w_j=sqrt(Gamma_j). These reference phases can be removed by independent propagation calibration. Im(G^-1)=sum Gamma_j/2 gives exact S†S=I. Closed channels carry no net stationary outward action but shift the hub denominator. For stationary E, energy flux equals E times action flux.

Consider several newly opening leads sharing lower edge E*=0 (choice of frequency origin), eps_j=2J_j. Existing leads have E*=0 strictly inside bands, at least one with positive coupling, so G0 finite. With delta>0,
G(-delta)^-1=G0^-1-c sqrt(delta)+O(delta);
G(+delta)^-1=G0^-1+i c sqrt(delta)+O(delta);
c=sum_new v_j²/J_j^(3/2)>0.
This follows directly from the two roots of the recurrence: z(-delta)=1-sqrt(delta/J_j)+O(delta), z(+delta)=1+i sqrt(delta/J_j)+O(delta). Existing lead parameters and w vary analytically by O(delta). Write S0 for old-port S at threshold. The rank-one old-port complex cusp obeys
C_- = lim [S_old(-delta)-S0]/sqrt(delta) = i c G0² w0 w0^T;
C_+ = lim [S_old(+delta)-S0]/sqrt(delta) = -i C_-.
The two-sided response differs by a quarter turn in complex amplitude, not merely an unsigned exponent. For a fixed calibrated unit incident old-port vector a, the total action escaping to the new channels satisfies
lim P_new(+delta)/sqrt(delta) = 2c |G0|² |w0^T a|².
For a single input i this is 2c Gamma_i |G0|². For a coherent dark input w0^T a=0 both leading cusp and leading newly opened flux vanish; since w(E)^T a=O(delta), new flux is O(delta^(5/2)) in this deembedded convention. This is preparation-dependent, not spontaneous dark-state selection. Number of opening channels is not by itself identifiable from the leading cusp: only c enters. Multiplicity, golden ratios, or integer counts are not inferred; higher-order terms can distinguish different materials. Old channel amplitude can exhibit a cusp even when the new channel is energetically closed. The exact relation is a consequence of ordinary analytic continuation at a band edge, not RH or a logarithmic prime spectrum. It does not apply at a simultaneous singular old-port denominator, band overlap endpoints, arbitrary dispersion or nonlinear feedback.

Time-domain check: at a cut m-1 to m in a uniform lead, define region action and energy with the cross-cut bond excluded. PSI39 gives exact local currents j_A=2J Im(conj(u_(m-1))*u_m), j_E=eps*j_A-2J² Im(conj(u_(m-1))*u_(m+1)). Independently integrate them and compare to changes in corresponding region observables. Incident localized packet has finite width in frequency; use its negative-momentum Fourier weights times |S_ji(E)|² and E|S_ji(E)|² to predict outgoing action and relative energy in the infinite-lead asymptotic limit (finite initial preparation is far from boundary and has negligible positive-momentum weight; this approximation is tested, not an exact finite-time identity). Reflection is included in input port. Energy weights and action weights need not have same normalized distributions.

## Executed receipt

Local NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/psi40.py, exit 0. 12 material configurations (1,3,8 new channels; uniform, generic power-law, seeded random, and golden-based control), 3 distances on each side of threshold and one threshold evaluation per configuration = 84 stationary frequency cases for all open input ports, direct complex boundary matching independently solved against closed form. Maximum matching/unitarity residual 6.74775905e-15 (nonthreshold cases included in aggregate). Max relative errors in C_-, C_+, new flux coefficient respectively at delta=1e-4: .00827941615,.00820349106,.0161818980; delta=1e-6: .000827111435,.000826345301,.00163545327; delta=1e-8: .0000827028685,.0000826942004,.000163719006. Dark-input prediction analytic only, not separately executed. Three finite packet propagations with 480 sites/lead, 601 time samples, T=150, no drive, independently integrated local action and energy flux. Max total action/energy drift 1.06581410e-14; local integrated action discrepancy 2.05929582e-8 and energy discrepancy 1.17049860e-9. Terminal last-ten-site population per site <7e-38 in all three. Max difference of full outgoing port action vs weighted scattering prediction 3.65333912e-5; max far-region energy vs predicted whole outgoing energy 9.61195573e-5. Near-hub remnant and slowly moving edge modes account for finite time caveat, not proven error decomposition. Packet central frequencies -.25,.25,.65, measured new-channel action .00116463,.36854705,.45140406; predicted .00119056,.36858358,.45140406. Below-edge packet has a nonzero above-edge Fourier tail, not subthreshold stationary transport. Original script used deprecated trapz, replaced with trapezoid and reran with added energy ledger; no assertion failed. No grid refinement for packet; finite sample errors are not certified continuum bounds. No CI or independent replay asserted.

## Reproduction (equivalent transcription of executed script)

~~~python
import numpy as np
from scipy.linalg import solve
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(401203)
def roots(E,eps,J):
 x=(eps-E)/(2*J);z=np.empty(len(x),complex);op=abs(x)<1
 z[op]=x[op]+1j*np.sqrt(1-x[op]**2)
 z[~op]=1/(x[~op]+np.sign(x[~op])*np.sqrt(x[~op]**2-1))
 return z,op
def calc(E,eps,J,v,e0):
 z,op=roots(E,eps,J);gamma=2*v*v*z.imag/J
 G=1/(E-e0+np.sum(v*v*z/J));inds=np.flatnonzero(op);w=np.sqrt(gamma[op])
 S=-np.eye(len(w))+1j*G*np.outer(w,w)
 n=len(J);A=np.zeros((n+1,n+1),complex);A[0,0]=E-e0;A[0,1:]=v;A[1:,0]=v;A[1:,1:]=np.diag(E-eps+J*z)
 vel=2*J*z.imag;a=np.zeros((n,len(w)),complex);a[inds,np.arange(len(w))]=1/np.sqrt(vel[op])
 rhs=np.vstack((-v@a,-(E-eps+J/z)[:,None]*a));y=solve(A,rhs)
 Sdirect=np.sqrt(vel[op])[:,None]*y[1:][op];Sdirect=Sdirect/z[op,None]/z[None,op]
 return G,S,gamma,np.max(abs(Sdirect-S)),np.max(abs(S.conj().T@S-np.eye(len(w))))
def cusp(J,v,e0):
 eps=np.r_[[-.2,.1,.25],2*J[3:]];G,S,gam,_,_=calc(0.,eps,J,v,e0)
 c=sum(v[3:]**2/J[3:]**1.5);w=np.sqrt(gam[:3]);C=1j*c*G**2*np.outer(w,w)
 err=[];flux=[]
 for d in [1e-4,1e-6,1e-8]:
  gp,sp,ga,ep,up=calc(d,eps,J,v,e0);gm,sm,_,em,um=calc(-d,eps,J,v,e0)
  below=np.linalg.norm((sm-S)/np.sqrt(d)-C)/np.linalg.norm(C)
  above=np.linalg.norm((sp[:3,:3]-S)/np.sqrt(d)+1j*C)/np.linalg.norm(C)
  pred=2*c*gam[0]*abs(G)**2;meas=np.sum(abs(sp[3:,0])**2)/np.sqrt(d)
  err.append((below,above,abs(meas/pred-1)));flux.append((ep,up,em,um))
 assert max(err[-1])<.005 and np.max(flux)<2e-12
 return np.array(err),np.max(flux),pred,meas
cases=[]
for count in [1,3,8]:
 for kind in ['uniform','power','random','golden']:
  J=np.r_[[1.,.8,1.2],np.ones(count)]
  if kind=='power':J[3:]=(1+np.arange(count))**(-.6)
  if kind=='random':J[3:]=rng.uniform(.5,1.5,count)
  if kind=='golden':J[3:]=((1+np.sqrt(5))/2)**(-np.arange(count)/max(1,count))
  v=np.r_[[.7,.6,.5],.65*np.ones(count)/np.sqrt(count)]
  cases.append(cusp(J,v,rng.uniform(-.8,.8)))
print('cusp cases',len(cases),'relative errors by delta',np.max([x[0] for x in cases],axis=0),'matching/unitarity',max(x[1] for x in cases))
def packet(eps,J,v,e0,k0,N=480,T=150,width=14,n0=115):
 n=len(J);idx=lambda j,k:1+j*N+k
 row=[0];col=[0];data=[e0]
 for j in range(n):
  for k in range(N):
   a=idx(j,k);row.append(a);col.append(a);data.append(eps[j])
   if k<N-1:
    b=a+1;row.extend([a,b]);col.extend([b,a]);data.extend([-J[j],-J[j]])
  a=idx(j,0);row.extend([0,a]);col.extend([a,0]);data.extend([-v[j],-v[j]])
 H=coo_matrix((data,(row,col)),shape=(1+n*N,1+n*N)).tocsr()
 psi=np.zeros(1+n*N,complex);q=np.arange(N);a=np.exp(-.5*((q-n0)/width)**2-1j*k0*q);a/=np.linalg.norm(a);psi[1:1+N]=a
 ts=np.linspace(0,T,601);Y=expm_multiply(-1j*H,psi,start=0,stop=T,num=len(ts),endpoint=True)
 P=abs(Y)**2;act=P.sum(1);en=np.real(np.einsum('ij,ij->i',Y.conj(),(H@Y.T).T));err=max(np.max(abs(act-1)),np.max(abs(en-en[0])))
 m=25;pp=P[-1,1:].reshape(n,N);cut=P[:,1:].reshape(len(ts),n,N)[:,:,m:].sum(2);Z=Y[:,1:].reshape(len(ts),n,N)
 jA=2*J[None,:]*np.imag(Z[:,:,m-1].conj()*Z[:,:,m]);flux=np.trapezoid(jA,ts,axis=0);ferr=np.max(abs(flux-(cut[-1]-cut[0])))
 er=(eps[None,:]*cut-2*J[None,:]*np.real(Z[:,:,m:-1].conj()*Z[:,:,m+1:]).sum(2))
 jE=eps[None,:]*jA-2*J[None,:]**2*np.imag(Z[:,:,m-1].conj()*Z[:,:,m+1]);eferr=np.max(abs(np.trapezoid(jE,ts,axis=0)-(er[-1]-er[0])));assert eferr<2e-5
 x,w=leggauss(512);k=np.pi*(x+1)/2;w=w*np.pi/2
 weights=w*abs(np.exp(1j*k[:,None]*q)@a)**2/(2*np.pi);pred=np.zeros(n);predE=np.zeros(n)
 for kk,ww in zip(k,weights):
  E=eps[0]-2*J[0]*np.cos(kk);_,s,ga,_,_=calc(E,eps,J,v,e0);pred[ga>0]+=ww*abs(s[:,0])**2;predE[ga>0]+=E*ww*abs(s[:,0])**2
 measured=pp.sum(1);edge=np.max(pp[:,-10:]);assert err<2e-10 and ferr<2e-5 and edge<1e-12
 return measured,pred,err,ferr,eferr,edge,float(P[-1,0]),float(np.max(abs(er[-1]-predE))),float(np.max(abs(measured-pred)))
for E0 in [-.25,.25,.65]:
 J=np.array([1.,.8,.55]);eps=np.array([0.,.1,1.1]);v=np.array([.7,.6,.55]);k=np.arccos(-E0/2)
 r=packet(eps,J,v,.2,k);print('packet',E0,r);assert r[-1]<.005
~~~

## Manager handoff and resume

Experimentally, independently calibrate lead dispersions, common threshold, hopping and hub coupling in a coupled resonator array; sweep narrowband input across opening, measure complex deembedded old-port amplitude on both sides and new-port flux. Use multi-input phase-controlled dark preparation as a further falsifier. Finite loss and unequal threshold frequencies round/split the cusp; finite observation times exclude slow escaping packets. The exact half exponent and quarter turn can arise from ordinary dispersion with no arithmetic. No emergent prime spectrum, no universality claim, no fundamental-law evidence. No laboratory or independent audit. Retire additional simple uniform-band cusp sweeps unless a new discriminator appears. Next distinct direction subject to board: reciprocal dynamical geometry altering actual continuum band thresholds, with independently measured feedback, rather than imposed logarithmic ladder or another static threshold calculation. Preserve previous research, protected workflows, gates and schedules.