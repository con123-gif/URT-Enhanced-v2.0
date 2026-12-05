# P-U75 — chiral spin instability and nonlinear vortex suppression
2026-12-05. P1/G1 OPEN. Independent physical model; internal analytical result and executed simulation, not physical identification. Prior ledger: P-U73 eb6870d4e4d17850bb10ada87ec734ed093bbbe3 established two-component spin-selective screened dispersion; P-U74 fedd44d38b2b87547afabab24bdc62639bf38273 established radial phase-only frustration obstruction; manager M82 c4a73c09f8bd2e5d0e790640f75a721a88e310b3 assigns screened reciprocal nonlocal index and relative rotation. Read root AGENTS and these commits. Other native Cathedral queue/CI and historical records not fully retrieved; separate RH lane, no native Cathedral gate change, no general novelty claim.

Hypothesis: three-component reciprocal frustrated conversion, without externally imposed spatial phases, can alter the nonlinear production of vortices independently of the linear spatial instability growth rate. Does this supply an autonomous scale hierarchy? Use a 2D periodic conservative spinor Schrödinger system, dimensionless hbar=M=reference total density=1. H=integral [sum |grad psi_a|²/2 + u rho²/2 + sum s_a (G*s_a)/2 + j (|sum psi_a|²-rho)], rho=sum |psi|², s_a=|psi_a|²-rho/3. G is real and even. The derivative of the spin term is G*s_a because sum s_a=0. The conversion matrix is j times the off-diagonal all-ones matrix. Total norm and energy conserved, individual component norm exchanged; total local continuity rho_t+div Im(sum psi_a* grad psi_a)=0. Restore units by kinetic hbar² k²/(2M), u,G in energy per areal density, j in energy, time hbar/Eref. The screened convolution is instantaneous, not a causal propagating mediator. Parameters selected for distinguishable growth, not inferred from nature or arithmetic.

Exact linear prediction: j=J>0, uniform chiral ground spinor v=(1,w,w²)/sqrt(3), w=exp(2pi i/3). Degenerate with conjugate chirality; selecting this uniform internal state is an imposed preparation, not spontaneous chirality formation. Rotate components by v's phases and Fourier transform internal index q=0,1,2. Relative conversion gaps from base are (0,0,3J), whereas for compatible j=-J and equal-phase preparation they are (0,3J,3J). For q=1,2 conjugate-paired perturbations, the BdG matrix on (z_q(k), z_other*(-k)) has diagonal (epsilon+gap_q+G/3, -epsilon-gap_other-G/3) and off-diagonal (G/3,-G/3). Trace/2 d=(gap_q-gap_other)/2. Eigenvalues d±sqrt(A(A+2G/3)), A=epsilon+(gap_q+gap_other)/2. Density branch epsilon(epsilon+2u) for squared frequency. Frustrated q=1 has d=-3J/2 and A=epsilon+3J/2. Compatible j=-J/2 has identical A, d=0. Thus the entire linear growth spectrum is identical in the two preparations, while the complex internal spin-density Fourier component S1 rotates by exp(+i3Jt/2) relative to the compatible case, for identical gauge-rotated initial perturbations. This exact linear relation does not hold for full nonlinear evolution: the internal Fourier shift generator is not a continuous symmetry of the componentwise spin-density interaction. Physical test: calibrate J and kernel with small-amplitude spin response; prepare the two states, measure relative rotation and compare vortex density at equal linear growth time. No universal logarithmic spectrum or arithmetic parameters are implied. No external spiral winding imposed.

Executed Python NumPy sandbox 34 simulations (20 main +14 extra). Weak seed RMS=1e-4 before removing common component and normalization. L=32, u=1.5, J=.8. Screened G(k)=3[2.2/(1+4k²)-1.8/(1+.25k²)], k=0 response 1.2. Power and randomized controls as in code (random radial-bin permutation preserves real-even symbol and k=0 but changes spatial locality; only one kernel realization, not a physical disorder ensemble). Controls not energy-matched, but exact linear-growth match for frust vs half. Split-step exact kinetic and conversion plus exact diagonal phase kicks. Energy and norm tolerance assertions and sampled torus neutrality passed. On weak three seeds: frust and half fastest growth 0.7506176153 at k=.8781018414, full-J compatible and power stable, random growth .9444805703 at k=.4390509207. Frust vs half weak final spin Fourier relative errors after prescribed rotation .0164610,.0179400,.0183047 at amp 1e-4; at amp 1e-5 and 1e-6, seed17 errors .0016473094 and .0001647203. This amplitude scaling supports the independently derived linear mapping. Final weak frust spin RMS .00441479,.00493355,.00465041; half .00441901,.00494209,.00465433; full compatible .0000733935,.0000659229,.0000716032; power .0000673181,.0000642242,.0000619546; random .00646682,.00602300,.00576867. Weak frust band fraction >.99982. No sampled weak vortices.

Strong preparation amp .005, T=10, dt=.0125, N=64: table rows are seed/kind/final spin RMS/final total density RMS/final summed unsigned component vortex count/max sampled count/final unstable-band power fraction/max normalized energy error.
17 frust .22938326 .15166522 4 4 .69761719 9.67944e-6
23 frust .23432221 .15340009 4 4 .69006475 1.03766e-5
31 frust .23587614 .15203874 6 6 .68138143 1.11275e-5
17 half .55746539 .78494540 64 64 .74750270 3.36691e-5
23 half .57318757 .83254851 64 64 .73651917 3.28938e-5
31 half .57764216 .83847073 60 64 .74863851 3.32223e-5
17 unfrust .00405685 .000092189 0 0 0 1.19590e-8
23 unfrust .00354372 .000091439 0 0 0 1.40378e-8
31 unfrust .00372838 .000088722 0 0 0 1.20468e-8
Seed17 refinement dt=.00625: frust count4, density .15183035, energy 2.42447e-6; half count64, density .78496266, energy 8.41785e-6. N=128 dt=.0125: frust count6, density .15166570; half count68, density .78494609. Weak dt refinement energy 3.98116e-9 -> 9.97315e-10; N=128 weak spin RMS .004420967970415125 vs N=64 .004420967970414633 at dt=.0125. Max norm drift across all runs 6.04e-14; max normalized energy error 3.36702e-5. Energy denominator max(1,abs(E0)) (not raw relative when abs(E0)<1). Sampling every .5 units only. Strong frust vs half mean final total-density RMS ratio about .186 and unsigned vortex count ratio 14/188=.07447; counts per component summed, not distinct vortices or lifetimes. Spatial refinement changes small counts, not the direction of effect. This is a scoped numerical nonlinear suppression effect despite equal linear growth, not fundamental physical discovery. Strong controls begin in different internal uniform states and have different absolute conversion energies; density/phase nonlinear saturation and longer-time behavior not isolated. No direct spiral pitch, golden tunnel, log-time or prime/zeta spectral test. No laboratory evidence. Independent audit pending.

Reproduce: save the following as u75.py; run OPENBLAS_NUM_THREADS=1 python u75.py. Extra block below u75_extra.py. These are exact executed code; full frame receipts printed by scripts.
~~~python
import numpy as np, json
L=32.; u=1.5; J=.8

def run(N,dt,seed,kind,T,amp=1e-4):
 k=2*np.pi*np.fft.fftfreq(N,d=L/N); k2=k[:,None]**2+k[None,:]**2; e=k2/2
 G=3*(2.2/(1+4*k2)-1.8/(1+.25*k2))
 if kind=='power': G=1.2/(1+k2)-3*k2/(1+k2)**2
 if kind=='random':
  rng=np.random.default_rng(951); vals,idx=np.unique(np.round(k2,10),return_inverse=True); v=3*(2.2/(1+4*vals)-1.8/(1+.25*vals)); sel=(vals>0)&(vals<9); v[sel]=rng.permutation(v[sel]); G=v[idx].reshape(N,N)
 j=J if kind in ['frust','power','random'] else -J if kind=='unfrust' else -J/2
 chi=np.exp(2j*np.pi*np.arange(3)/3) if j>0 else np.ones(3,complex)
 rng=np.random.default_rng(seed); x=np.arange(N)*L/N; X,Y=np.meshgrid(x,x,indexing='ij'); z=np.zeros((3,N,N),complex)
 for a in range(3):
  for p in range(-5,6):
   for q in range(-5,6):
    if p*p+q*q<=25 and p*p+q*q>0: z[a]+=(rng.normal()+1j*rng.normal())*np.exp(2j*np.pi*(p*X+q*Y)/L)
 z*=amp/np.sqrt(np.mean(abs(z)**2)); z-=z.mean(axis=0); psi=chi[:,None,None]*(1/np.sqrt(3)+z); psi/=np.sqrt(np.mean(np.sum(abs(psi)**2,axis=0)))
 def fields(p):
  n=abs(p)**2; rho=n.sum(axis=0); s=n-rho/3; V=np.fft.ifft2(G*np.fft.fft2(s)).real; return n,rho,s,V
 def obs(p):
  n,rho,s,V=fields(p); F=np.fft.fft2(p); H=np.sum(e*abs(F)**2)/N**4+np.mean(u*rho**2/2+np.sum(s*V,axis=0)/2+j*(abs(p.sum(axis=0))**2-rho)); return H,rho.mean(),np.sqrt(np.mean(s*s)),rho.std()
 def spin(p): return np.fft.fft(abs(p)**2,axis=0)[1]/3
 def vort(p):
  a=np.angle(np.roll(p,-1,axis=1)*p.conj()); b=np.angle(np.roll(p,-1,axis=2)*p.conj()); w=np.rint((a+np.roll(b,-1,axis=1)-np.roll(a,-1,axis=2)-b)/(2*np.pi)).astype(int); assert np.all(w.sum(axis=(1,2))==0); return int(np.abs(w).sum())
 # exact kinetic + internal conversion, commute. diagonal phase kick keeps densities fixed.
 h=np.exp(-1j*e*dt); a=np.exp(1j*j*dt); b=(np.exp(-2j*j*dt)-a)/3
 def kick(p):
  n,rho,s,V=fields(p); return p*np.exp(-.5j*dt*(u*rho+V))
 E0,M0,_,_=obs(psi); maxE=maxM=0.; frames=[]; S0=spin(psi).copy(); A=e+(1.5*J if j>0 or kind=='half' else 3*J); pred=np.sqrt(np.maximum(0,-A*(A+2*G/3))); band=pred>0
 for it in range(round(T/dt)):
  psi=kick(psi); psi=np.fft.ifft2(h*np.fft.fft2(psi)); psi=a*psi+b*psi.sum(axis=0); psi=kick(psi)
  if (it+1)%round(.5/dt)==0 or it+1==round(T/dt):
   E,M,sp,de=obs(psi); maxE=max(maxE,abs(E-E0)/max(1,abs(E0))); maxM=max(maxM,abs(M-M0)); S=spin(psi); pow=abs(np.fft.fft2(S))**2; frames.append([round((it+1)*dt,8),sp,de,vort(psi),float(pow[band].sum()/pow.sum())])
 assert maxM<1e-9 and maxE<.002,(kind,N,dt,maxE,maxM)
 return dict(kind=kind,N=N,dt=dt,seed=seed,T=T,amp=amp,lam=float(pred.max()),kfast=float(np.sqrt(k2.flat[pred.argmax()])),maxE=maxE,maxM=maxM,last=frames[-1],maxv=max(f[3] for f in frames),frames=frames),S

if __name__=='__main__':
 rows=[]; pairs=[]
 for seed in [17,23,31]:
  for kind in ['frust','half','unfrust','power','random']:
   r,s=run(64,.025,seed,kind,6); rows.append(r)
   if kind=='frust': sf=s
   if kind=='half':
    err=np.linalg.norm(sf-np.exp(1.5j*J*6)*s)/np.linalg.norm(s); pairs.append([seed,float(err)]); assert err<.02
 for N,dt in [(64,.0125),(128,.0125)]:
  r,s=run(N,dt,17,'frust',6); rows.append(r)
 for kind in ['frust','half','unfrust']:
  r,s=run(64,.0125,17,kind,10,amp=.005); rows.append(r)
 print(json.dumps(dict(rows=rows,pairs=pairs),indent=2))
~~~
~~~python
from u75 import *
rows=[]; pairs=[]
for seed in [23,31]:
 for kind in ['frust','half','unfrust']:
  r,s=run(64,.0125,seed,kind,10,.005); rows.append(r)
for N,dt in [(64,.00625),(128,.0125)]:
 for kind in ['frust','half']:
  r,s=run(N,dt,17,kind,10,.005); rows.append(r)
for amp in [1e-5,1e-6]:
 r,sf=run(64,.0125,17,'frust',6,amp); rows.append(r)
 r,s=run(64,.0125,17,'half',6,amp); rows.append(r)
 err=np.linalg.norm(sf-np.exp(1.5j*J*6)*s)/np.linalg.norm(s); pairs.append([amp,float(err)])
print(json.dumps(dict(rows=rows,pairs=pairs),indent=2))
~~~

Manager handoff: relative rotation is analytically separable from linear growth in this model, yet the nonlinear chiral preparation shows strong suppression of density contrast and vortices compared with a growth-matched compatible preparation across three seeds and refinements. The same model does not generate arithmetic frequencies or pitch on current evidence. Next investigate the mechanism via internal Fourier nonlinear mixing and growth-matched late-time state comparison, measure transfer into common density and actual phase winding. Avoid treating imposed internal chirality as autonomous golden geometry; test wider J/kernel and time windows before making a general claim. No substantial fundamental discovery or decisive general falsification, no notification. Existing evidence and schedules preserved.