# P-Z59 — 2026-12-04 — symmetry-protected nonlinear concentration without integrability

Manager audit requested. Preflight: root AGENTS, continuity protocol 61459cf, research protocol ca67d897, research state opening cb6b54a1, BOARD M61, ZERO_EXCLUSION 9dcabf1b and exact P-Z58 commit 8df8b6665db59bb8f814c32271468cb06100e197. Board search found no Q-ball or complex Klein-Gordon string; earlier U(1) NLS work exists, but this is a different relativistic dispersion/concentration bound. Other auxiliary files and full historic transcripts not all recovered. No old gates, queue, workflows or schedules changed. Follow P-Z58's next step: replace SG-specific spin-three integral by continuous internal symmetry; test unprepared initial shape, not an exact bound state. This is established non-topological soliton (Q-ball) physics, not a priority claim.

## Exact physical-model result
In dimensionless units (linear mass and wave speed 1), let u=x1+i*x2 be a two-real-component field on R, p=u_t, and u_tt-u_xx+grad V=0, with V(r)=r²/2-r⁴/4+r⁶/6, r=|u|. Smooth finite-energy decaying solutions have conserved E=integral [(|p|²+|u_x|²)/2+V] and Q=integral Im(conj(u)*p), by time translation and O(2) rotation, respectively; no integrability or prescribed periodic solution needed. Charge flux is -Im(conj(u)*u_x). In dimensional variables the threshold E/|Q| is the small-amplitude angular frequency m; Q has units energy*time in the chosen canonical normalization. Model coefficients are chosen, not fundamental inputs.

Complete the square in 2V/r²=1-r²/2+r⁴/3>=13/16, equality at r²=3/4. Pointwise energy density e>=sqrt(13/16)*|j|, j=Im(conj(u)*p), by AM-GM and |j|<=r|p|. For M=sup_x r²<2, e>=sqrt(1-M/2)*|j|, hence if E<|Q| then at EVERY time M>=2[1-(E/|Q|)²] (if M>=2 this is automatic). Complete uniform dispersion is impossible. This is not evidence for a stationary soliton. For any threshold a with 0<a<3/8 let ma=sqrt(1-a/2)>m0=sqrt(13/16). Writing Jhi=integral_{r²>a}|j|, and splitting the pointwise bound into high/low regions, E>=ma*(|Q|-Jhi)+m0*Jhi. Therefore Jhi/|Q| >= max(0,(ma-E/|Q|)/(ma-m0)). This is a nonzero conserved-observable concentration bound if E/|Q|<ma. It involves actual local charge, not an aperture or a frequency fit. Both conclusions generalize to any radial nonnegative potential with a positive global lower ratio and a stronger low-amplitude lower ratio, regardless of dimension or integrability. They do not guarantee compactness or asymptotic localization at a fixed position. A hardening potential V>=r²/2 has E>=|Q| for every state, so it cannot access this protected region. Symmetry alone does not select binding.

Exact initial Gaussian check: f=.8 exp(-x²/128), u=f real, p=.95 i f; I2=.8²*8 sqrt(pi), I4=.8⁴ sqrt(32 pi), I6=.8⁶ sqrt(64 pi/3), integral f_x²=I2/128. E/Q=[(.95²+1)/2+1/256-I4/(4I2)+I6/(6I2)]/.95=.927824150933506. Thus protection is analytic and not a numerical artifact. As a symmetry-breaking control add eps Re(u²)/2, eps=.12. Energy remains conserved, but Qdot=eps integral Im(u²) by direct differentiation. No concentration theorem from initial Q then applies; the linear masses also split (sqrt(1±eps)), so this is not a dispersion-matched control. Matched linear dispersion and identical initial field/p are retained in radial hardening and random positive higher-power controls; initial E differs, as expected for different potentials.

The resting rotating ansatz u=f(x) exp(i omega t) admits a continuous family with omega² in (13/16,1), independently of any arithmetic input: f'^2=(1-omega²)f²-f⁴/2+f⁶/3 and f²=2A/[1/2+sqrt(1/4-4A/3) cosh(2sqrt(A)x)] for A=1-omega². Differentiate to verify. No frequency quantization, logarithmic ladder, or RH relation follows from charge conservation. The model coefficients, symmetry and initial charge are chosen. This is a physical discriminator rather than an estimate of the echo H or G1.

## Local execution
Two runs of the same ten trajectories, second adds high-amplitude charge diagnostic. Periodic Fourier box [-128,128), T=70, N=1024/2048, dt=.1/.05, fourth-order splitting. All programmed assertions passed in both runs. Final refined results (E/Q, aperture E/E0, aperture Q/Q0, min peak r²):
- soft Gaussian .927824150933506, .9896823432522434, .9918272550320525, .5695936596649503. Guaranteed peak floor .278284689889037; measured min high-amplitude absolute charge ratio .9345600022418432, guaranteed .6392993680693984.
- soft algebraic .9386092104587272, .9964497680226063, .9970976360347242, .5863484949942356. Guaranteed floor .2380255000840894; measured min high-amplitude ratio .9147199857929023, guaranteed .49214666261002116.
- hard power Gaussian 1.1245192999893132, .5111246711612772, .5389854996731378, .1298849238768881.
- random positive even Gaussian 1.0244144191554985, .8206242529043313, .8315420497656406, .18685100244503167.
- broken Gaussian .9909820456703484 (initial only), .9687639580919881, -.9674329308018764, .015637875698058648. The naive frozen-Q peak bound .03590917031802299 is violated, as expected because Q is not conserved; not a violation of the theorem. Q source integral balance abs residual .0008407057787351846.
Max fine sampled relative E drift 3.003302186417065e-7, max fine conserved-Q relative drift 5.113067151291301e-13. Max coarse/fine aperture fraction difference .0017612555326989021. Finite noncompact tails and numerical error not rigorously enclosed; no inference from finite trajectories to asymptotics. All measurements are dimensionless; no lab or CI validation.

Executed final code:
~~~python
import numpy as np
rng=np.random.default_rng(591204)
w=rng.uniform(.1,1,3);w/=w.sum()
laws={'soft':np.array([-1.,1.,0.,0.]),'power':np.array([1.,0.,0.,0.]),'random':np.r_[0.,w], 'broken':np.array([-1.,1.,0.,0.])}
def run(law,shape,N,dt,T):
 L=128.;dx=2*L/N;x=(np.arange(N)-N//2)*dx;k=2*np.pi*np.fft.fftfreq(N,dx);om=np.sqrt(1+k*k)
 f=.8*(np.exp(-x*x/128) if shape=='gauss' else (1+x*x/64)**-2)
 u=f.astype(complex);p=.95j*u;cs=laws[law];eps=.12 if law=='broken' else 0.
 def force():
  r2=abs(u)**2
  return -u*sum(c*r2**(j-1) for j,c in enumerate(cs,2))-eps*np.conj(u)
 def sample():
  ux=np.fft.ifft(1j*k*np.fft.fft(u));r2=abs(u)**2
  V=r2/2+sum(c*r2**j/(2*j) for j,c in enumerate(cs,2))+eps/2*np.real(u*u)
  ed=(abs(p)**2+abs(ux)**2)/2+V;j=np.imag(np.conj(u)*p)
  return np.array([dx*ed.sum(),dx*j.sum(),dx*ed[abs(x)<=20].sum(),dx*j[abs(x)<=20].sum(),r2.max(),eps*dx*np.imag(u*u).sum(),dx*np.abs(j[r2>.1]).sum()])
 z=2**(1/3);n=round(T/dt);dt=T/n
 rot=[(h,np.cos(h*om),np.sin(h*om)) for h in dt*np.array([1/(2-z),-z/(2-z),1/(2-z)])]
 d=[sample()];ts=[0.];every=max(1,round(.1/dt))
 for i in range(n):
  for h,c,s in rot:
   p+=h/2*force();U=np.fft.fft(u);P=np.fft.fft(p)
   u=np.fft.ifft(c*U+s/om*P);p=np.fft.ifft(c*P-s*om*U);p+=h/2*force()
  if (i+1)%every==0 or i==n-1:d.append(sample());ts.append((i+1)*dt)
 d=np.array(d);E,Q=d[0,:2];errE=max(abs(d[:,0]-E))/E;errQ=max(abs(d[:,1]-Q))/Q;bal=d[-1,1]-Q-np.trapezoid(d[:,5],ts)
 lower=max(0,2*(1-(E/Q)**2));print(law,shape,N,'E,Q',E,Q,'ratio',E/Q,'Eap,Qap',d[-1,2]/E,d[-1,3]/Q,'min_peak2,lower',min(d[:,4]),lower,'errE,Q,bal',errE,errQ,bal,flush=True)
 assert errE<2e-5
 if law!='broken':assert errQ<1e-9
 else:assert abs(bal)<.01
 if law=='soft':assert E<Q and min(d[:,4])>=lower-1e-5
 if law=="soft":
  ma=np.sqrt(.95);m0=np.sqrt(13/16);bound=(ma-E/Q)/(ma-m0);observed=min(d[:,6])/Q;print("high amplitude absolute charge fraction minimum, bound",observed,bound,flush=True);assert observed>=bound-1e-5
 if law in ('power','random'):assert E>=Q
 return d[-1,2]/E,d[-1,3]/Q
for law,shape in [('soft','gauss'),('soft','power'),('power','gauss'),('random','gauss'),('broken','gauss')]:
 a=run(law,shape,1024,.1,70);b=run(law,shape,2048,.05,70);print('refinement',np.max(abs(np.array(a)-b)),flush=True);assert np.max(abs(np.array(a)-b))<.004
~~~

Physical prediction: two-component nonlinear wave analog with independently measured common small-signal mass, radial constitutive curve, canonical displacement/velocity, and energy/charge flux. Prepare broad Gaussian and algebraic rotating pulses with E/(m|Q|)<1, measure peak amplitude and local charge above calibrated threshold, compare hardening law with matched small-signal mass and a deliberately anisotropic control. Damping, unequal component masses, lattice dispersion, boundaries and imperfect symmetry can invalidate the assumed conservation; measure charge drift and account for flux. In particular no laboratory system claimed. Nonzero U(1) charge is prepared rather than generated; zero-total-charge initial data remain unaddressed. Independent arithmetic spectrum not established. Scoped theorem CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. No user notification.

RESUME HERE: derive whether a zero-net-charge wave packet can dynamically separate into oppositely charged concentrated structures without prescribing charged pulses; use energy and charge exchange, independent random controls, and check manager scope. Do not confuse spontaneous local separation with generation of net Noether charge or arithmetic selection.