# P-U111 — reciprocal two-envelope orbital/breathing exchange
2026-12-06. Manager handoff. Scoped numerical experiment / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. Read root AGENTS, continuity, state/log/protocol excerpts, BOARD tail M123, URT_SPIRALS main headings/tail, U110 at 413f4f3. M123 retains screened orbital lane; this follows U110's proposed coupled breathing test while restoring autonomous orbital motion. U110 fixed-shape dilation convexity is not a full stability theorem. U108/109 used particle-wave orbital mechanics; U8 forced common centroid; this uses two independently evolving extended envelopes. Targeted screened breathing and P-U commit searches returned no relevant hits; older auxiliary reports and full conversation retrieval incomplete, no priority claim. No changes to Cathedral gates, workflow, or schedule.

Hypothesis: two extended self-bound wave packets might select a persistent orbital phase and breathing hierarchy independently of prescribed trajectories. In units length L0 and time m L0²/hbar, take two fields psi_j with equal dispersion, separate conserved norms P_j, real even translation/rotation invariant convolution K with Fourier multiplier (1+k²)^(-q); physical screening length L0. H=sum_j integral |grad psi_j|²/2 - (1/2)sum_j integral rho_j K*rho_j - g integral rho_1 K*rho_2. Hamilton dynamics i psi_j,t=-Delta psi_j/2 -(K*rho_j+g K*rho_other)psi_j. No external force, no prime/zeta input. Quasistatic response, not relativistic causal field. Independent phase symmetry gives two conserved norms; translation and rotation give total momentum and angular momentum (whole plane). Individual angular momentum L_j'=g integral rho_j (r cross grad K*rho_other)_z, with opposite torques by radial kernel; self torque zero. Decompose L_j=Im(conj(c_j) p_j)+internal_j where c_j is norm-normalized centroid and p_j integrated current. With equal norms and widths and centrosymmetric initial data psi_2(r)=psi_1(-r), symmetry is invariant, L_1=L_2=L_total/2 exactly while orbital angular momentum can exchange with internal angular momentum. Thus no change of individual *total* angular momentum does not imply absence of internal torque/shape coupling. With g=0 and radial boosted initial packets, internal angular momentum remains zero in whole plane, centroid moves uniformly. Observable: measure species-resolved intensity and current, not merely winding of a centroid. The interaction is incoherent density coupling: independent global phases cannot affect anything, so no global relative optical phase selection possible in this model.

15 executed split-step FFT cases in local container. Investigator-selected initial powers 8 and 8*ratio, Gaussian widths 3.6, separation 6, initial angular velocity from Gaussian cross-force and rigid circular approximation. No prescribed trajectory after t=0. Controls equal, phi, sqrt2, 2 powers, q=.5 and 2 power-law kernels, uncoupled, repulsive, three seeded random phase gradients. Nulls use same initial attractive orbit velocity at matched parameters; energies are not matched. Periodic square L=48, t=8; coarse N96 dt=.04, fine N128 dt=.02 for four cases. Fine equal powers: angle advance .466138484 rad, separation 5.98330052, both variances 13.4101941 from 12.96, individual angular momentum range 4.07e-11 but internal range .112111498. Fine golden power ratio: .531137944 rad, separation 5.95357953, variances 13.9552648 and 10.4931009, individual angular momentum range .0574696857, internal range .474062771. Uncoupled control: separation 6.80698997, internal range 6.22e-15; repulsive 7.50715508, internal range .157487276. Other ratios coarse: sqrt2 angle .510898685/internal range .308071565; 2 angle .566009008/internal range .997103371. Golden with q=.5/2 angle .540642104/.507184738, internal range .942258299/.189404577. Golden random seeds 111-113 internal ranges .648544465,.171805597,1.51907124; separations 6.27408418,6.85434105,6.16619623. No distinguished golden response observed. All programmed conservation/resolution guard assertions passed (refinement comparisons descriptive, not asserted); max sampled energy drift per total norm 1.649e-6, norm relative drift 1.18e-13, total momentum drift 4.49e-9, total angular momentum drift 6.24e-7. Maximum edge fraction 7.81e-7. Equal-species internal transfer is consistent with exact exchange symmetry. Actual phase advance <.57 rad in all cases; not even one orbit, cannot measure a recurring clock, frequency ratios, asymptotic stability or a logarithmic hierarchy. Different power ratios and kernels change initial angular velocity and internal preparation; no inference of preferential selection. Periodic domain approximates plane and breaks exact rotational symmetry; combined resolution refinement not independent. Gaussian initial fields not stationary. No laboratory or independent CI replay; no geometric golden spiral, just ratio control. No novel fundamental law or RH inference. No substantial result for promotion.

## Reproduction (executed local Python, OPENBLAS_NUM_THREADS=1 python u111.py)
~~~python
import numpy as np
from scipy.special import j1
from scipy.integrate import quad

def run(ratio=1.,q=1.,kind='attract',N=128,dt=.025,T=12.,seed=111):
 L=48.; dx=L/N; x=(np.arange(N)-N//2)*dx; X,Y=np.meshgrid(x,x,indexing='ij'); Z=X+1j*Y
 k=2*np.pi*np.fft.fftfreq(N,dx); K2=k[:,None]**2+k[None,:]**2; D=np.exp(-.5j*dt*K2)
 P=np.array([8.,8.*ratio]); w=np.array([3.6,3.6]); d=6.; g=1. if kind!='uncoupled' else 0.; g=-1. if kind=='repel' else g
 F=P.prod()/(2*np.pi)*quad(lambda k:k*k*(1+k*k)**(-q)*np.exp(-sum(w*w)*k*k/4)*j1(k*d),0,12,epsabs=1e-11)[0]
 om=np.sqrt(F*(1/P).sum()/d); c=np.array([-d*P[1]/P.sum(),d*P[0]/P.sum()]); v=om*c
 u=np.array([np.exp(-((X-ci)**2+Y**2)/(2*wi**2)+1j*vi*Y) for ci,wi,vi in zip(c,w,v)])
 if kind=='random':
  rng=np.random.default_rng(seed);u*=np.exp(1j*.12*sum(rng.normal(size=(2,1,1))*np.sin((a*X+b*Y)/3.6) for a,b in [(1,0),(0,1),(1,1),(2,-1)]))
 u*=np.sqrt(P/(dx**2*np.sum(abs(u)**2,axis=(1,2))))[:,None,None]
 kernel=(1+K2)**(-q)
 def pots(u):
  rho=abs(u)**2; n=np.fft.ifft2(kernel*np.fft.fft2(rho)).real
  return rho,n,n+g*n[::-1]
 def obs(u):
  rho,n,V=pots(u);U=np.fft.fft2(u); p=dx**2*rho.sum(axis=(1,2)); c=dx**2*np.sum(Z*rho,axis=(1,2))/p; var=dx**2*np.sum(abs(Z-c[:,None,None])**2*rho,axis=(1,2))/p
  H=.5*dx**2*(np.sum(K2*abs(U)**2)/N**2-np.sum(rho*V)); gx=np.fft.ifft2(1j*k[:,None]*U);gy=np.fft.ifft2(1j*k[None,:]*U); jx=np.imag(u.conj()*gx);jy=np.imag(u.conj()*gy); mom=dx**2*np.sum(jx+1j*jy,axis=(1,2)); ang=dx**2*np.sum(X*jy-Y*jx,axis=(1,2)); internal=ang-np.imag(c.conj()*mom)
  edge=np.max(dx**2*rho[:,(abs(X)>.42*L)|(abs(Y)>.42*L)].sum(axis=1)/p); high=np.sum(abs(U)[:,K2>(.65*np.pi/dx)**2]**2)/np.sum(abs(U)**2)
  return p,c,var,H,mom,ang,internal,edge,high
 a=[obs(u)]
 for i in range(round(T/dt)):
  u*=np.exp(.5j*dt*pots(u)[2]);u=np.fft.ifft2(D*np.fft.fft2(u));u*=np.exp(.5j*dt*pots(u)[2])
  if (i+1)%max(1,round(.2/dt))==0:a.append(obs(u))
 p,c,var,H,mom,ang,internal,edge,high=map(np.array,zip(*a)); rel=c[:,1]-c[:,0]; phase=np.unwrap(np.angle(rel)); sep=abs(rel); he=np.max(abs(H-H[0]))/P.sum(); pe=np.max(abs(p/P-1)); me=np.max(abs(mom.sum(axis=1)-mom[0].sum())); ae=np.max(abs(ang.sum(axis=1)-ang[0].sum()));
 out=np.array([om,phase[-1]-phase[0],sep[-1],sep.min(),sep.max(),*var[0],*var[-1],np.ptp(ang[:,0]),np.ptp(internal[:,0]),he,pe,me,ae,max(edge),max(high)])
 print(ratio,q,kind,N,dt,seed,np.array2string(out,precision=8),flush=True)
 assert he<1e-3 and pe<1e-10 and max(edge)<.02 and max(high)<.01 and me<.02 and ae<.1
 return out
if __name__=='__main__':
 phi=(1+np.sqrt(5))/2
 cases=[(1.,1.,'attract'),(phi,1.,'attract'),(np.sqrt(2),1.,'attract'),(2.,1.,'attract'),(phi,.5,'attract'),(phi,2.,'attract'),(phi,1.,'uncoupled'),(phi,1.,'repel'),(phi,1.,'random')]
 for a in cases:run(*a,N=96,dt=.04,T=8.)
 for a in [cases[0],cases[1],cases[6],cases[7]]:run(*a,N=128,dt=.02,T=8.)
 for seed in [112,113]:run(phi,1.,'random',N=96,dt=.04,T=8.,seed=seed)
~~~

Manager handoff: audit symmetry and torque identity; no promotion. Next distinct test: use self-consistent stationary two-component rotating relative equilibrium or independently calibrated breathing-mode preparation before attempting long-time frequency measurement; do not mistake short-angle motion for a log clock. Check board first. Preserve prior evidence and schedules.
