# P-Z60 — 2026-12-04 — neutral two-component wave self-resonance and charge separation
Manager audit requested. Preflight: AGENTS, RESEARCH_STATE cb6b54a1 (opening), RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cf, BOARD M61 blob 4aa689d6, ZERO_EXCLUSION 9dcabf1b and exact P-Z59 commit 1e1c7ecb82ae83671997e63213fadadb82574ccd read. Board string search found no charge separation/segregation, transverse Floquet, linearly polarized or parametric resonance. Full prior transcripts and auxiliary records not exhaustively recovered. This follows P-Z59 and manager's localized reciprocal nonlinear energy-exchange assignment. Prior art directly anticipates this mechanism: Hertzberg et al., Phys Rev D 90 123528/123529 (2014), https://arxiv.org/abs/1408.1396 and https://arxiv.org/abs/1408.1398 (abstracts checked; latter explicitly reports particle/antiparticle separation). Independent reproduction, not novelty.

## Model and analytic discriminator
Use dimensionless relativistic wave speed and mass 1, complex field u, radial potential V(r)=r²/2+g r⁴/4+O(r⁶), smooth even analytic near zero. Equation u_tt-u_xx+(V'(r)/r)u=0, with radial coefficient extended smoothly at zero. On a periodic ring energy E=integral [(|u_t|²+|u_x|²)/2+V] and Q=integral Im(conj(u)u_t) are conserved. Local charge continuity j_t=partial_x Im(conj(u)u_x), exact. For initially real homogeneous u=q(t), q(0)=A,q'(0)=0, q obeys the autonomous oscillator. No external periodic drive. The frequency squared is 1+3g A²/4+O(A⁴), obtained by eliminating the resonant cos(t) term in q''+q+g q³=O(q⁵) via cos³=(3cos+cos3)/4. Smooth period and profile expansion also follow from energy quadrature and regular ODE dependence after rescaling time. At fixed rescaled time tau=Omega*t, q=A cos(tau)+O(A³). The exact linear equations for spatial Fourier mode k are y_tt+[k²+V'(|q|)/|q|]y=0 (transverse imaginary part), x_tt+[k²+V''(|q|)]x=0 (longitudinal real part).
For k=A*K, bounded K, in tau these are Hill equations z''+[1+d-2b cos(2tau)+O(A⁴)]z=0 with
 transverse d=k²-g A²/4, b=-g A²/4;
 longitudinal d=k²+3g A²/4, b=-3g A²/4.
First-order variation of constants with z=C cos(tau)+S sin(tau), and C'cos+S'sin=0, averages the perturbation over 2pi to C'=(d+b)S/2, S'=(b-d)C/2 with the off-diagonal signs reversed if choosing alternate sine convention (direct derivation: C'= (d-2b cos2tau) z sin tau, S'=-(d-2b cos2tau)z cos tau; hence C'=(d+b)S/2, S'=(b-d)C/2). Eigenvalues ±sqrt(b²-d²)/2. The monodromy expansion is I+2pi times this averaged matrix+O(A⁴), by the integral equation over a fixed period. On compact K ranges strictly inside a positive leading band the real growth exponent in physical dimensionless time is mu=sqrt(b²-d²)/2+O(A⁴), since the leading eigenvalues are distinct and nonzero after dividing by A²; outside the band and away from degeneracy the real symplectic monodromy has conjugate unit-modulus eigenvalues for sufficiently small A. No claim about band boundaries or all higher-frequency resonance bands.
Thus for g>0, the primary transverse instability is 0<k²<g A²/2 at leading order, center k²=g A²/4, maximum mu=g A²/8+O(A⁴); longitudinal is stable at this order for k>0. For g<0 the primary longitudinal instability is 0<k²<3|g| A²/2, center k²=3|g| A²/4 and maximum mu=3|g| A²/8+O(A⁴); transverse is stable at this order. For g=0 the leading band disappears at this scaling, not necessarily all other bands. This explains why the hardening law disallowed by the P-Z59 binding inequality can amplify local charge, while the soft binding-capable law need not amplify charge from a linearly polarized background. Charge separation and protection of charged localization are different mechanisms.

Exact neutrality: initial u=A real, p=i eps cos(kx), ring L=2pi/k. The half-period translation followed by conjugation is a symmetry of the PDE and initial data, so u(x+L/2,t)=conj(u(x,t)), hence j(x+L/2,t)=-j(x,t), Q=0. For transverse perturbation y, local charge to first order is q*y_t-q_t*y; its time derivative for a Fourier mode is -k² q*y. At full background periods q=A,q_t=0, j=A*y_t. Exponential growth is possible with opposite local signs and no net charge generation; for exactly real initial data real subspace invariant, no spontaneous departure without a seed. This experiment supplies a tiny neutral seed, not prescribed localized charged pulses. Hardening has V>=r²/2 and cannot attain P-Z59's E<|Q| binding threshold even for a globally charged state. A finite homogeneous ring is not a finite-energy packet on R; no conclusion about asymptotic localized objects or generic noise.

## Executed measurements
Local Python/NumPy/SciPy: 4 amplitudes x 4 potentials x 5 k values x 2 polarizations = 160 Floquet matrices, plus 8 full nonlinear Fourier PDE evolutions (4 potentials x 2 resolutions), with 4 extra individual-k Floquet calculations per resolution (8 calls, 16 matrices). Exact monodromy determinant and period closure checked to 1e-8. First attempt at A=.075 failed the small-amplitude normalized error tolerance .003 for soft longitudinal; added A=.0375 and used the same asymptotic tolerance there, no claim .075 meets it. Final run all programmed assertions passed. At A=.0375,k=.01875 hard transverse mu=.000175688629 (leading .00017578125), ratio .999473; at A=.3,k=.15 hard mu=.010889117947270354. Soft longitudinal peak among sampled k=.195 at A=.3: .02803622; soft transverse stable at sampled points. Random higher-power control has zero quartic and nonnegative random sextic/octic coefficients; no growth at sampled k (not all k).
At A=.3,k=.15, eps=1e-5, 70 full background periods:
|law|fine measured mode slope|mode amplification|integral abs(j) amplification|fine relative energy drift|
|---|---:|---:|---:|---:|
|hard|.010885671196673332|71.74273647981211|51.556383582453584|4.8799853047398756e-12|
|soft|-.0010927118346308316|1.3065514542452632|.7894347855867193|4.529709940470639e-14|
|random|.00018516415074973445|.9272367394537505|.11352066749899596|9.803269307440132e-13|
|linear|-3.2185917644570075e-06|.9894111027120186|.2065970418638972|1.0111911308285926e-12|
Hard slope agrees with Floquet to .032%; no instability inference from stable-control fitted slopes. Max across all nonlinear runs energy drift 3.651e-10, absolute net Q 6.919e-19, half-shift conjugacy residual 2.169e-18, final mode amplitude coarse/fine relative discrepancy .00088. Fit measures stroboscopic small-signal growth, not saturated formation. All coefficients and box size selected; choosing k within predicted band tests prediction but does not prove autonomous wavelength selection from broadband noise. Initial E differs between potentials while linear mass, shape, amplitude and velocity seed matched. Physical prediction: conservative approximately O(2)-symmetric two-component wave analog with independently measured quartic sign, linear gap omega0, speed c and dimensionless amplitude A; scan spatial wave number physical k=(omega0/c)*k_dimensionless, growth in s^-1 = omega0*mu. Measure transverse and longitudinal sidebands and signed local charge independently, use matched linear dispersion and positive higher-power control; check net charge and energy flux, measure damping, anisotropy and finite pump extent. No lab data. No prime frequencies, logarithmic spectrum, echo estimate or RH mechanism established. Retire self-resonance alone as arithmetic selector because band changes continuously with A and g. Scope CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for perturbative analytic interior-band result and exact symmetry; no rigorous numerical error enclosure; no general falsification. P1/G1 OPEN.

## Executed reproduction
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
rng=np.random.default_rng(601204)
w=rng.uniform(.1,1,2); w/=w.sum()
laws={'hard':np.array([1.,0.,0.]),'soft':np.array([-1.,1.,0.]),'random':np.r_[0.,w],'linear':np.zeros(3)}
def floq(A,cs,ks):
 def V(x):return x*x/2+sum(c*x**(2*j)/(2*j) for j,c in enumerate(cs,2))
 P=4*quad(lambda t:A*np.cos(t)/np.sqrt(2*(V(A)-V(A*np.sin(t)))),0,np.pi/2,epsabs=1e-11)[0]
 ks=np.asarray(ks);n=len(ks)
 def fun(t,z):
  u,p=z[:2];M=z[2:].reshape(2,n,2,2);D=np.empty_like(M);D[:,:,0]=M[:,:,1]
  c0=1+sum(c*u**(2*j-2) for j,c in enumerate(cs,2));c1=1+sum((2*j-1)*c*u**(2*j-2) for j,c in enumerate(cs,2))
  D[:,:,1]=- (np.array([c0,c1])[:,None]+ks[None,:]**2)[:,:,None]*M[:,:,0]
  return np.r_[p,-u*c0,D.ravel()]
 z=np.r_[A,0,np.broadcast_to(np.eye(2),(2,n,2,2)).ravel()]
 s=solve_ivp(fun,[0,P],z,rtol=2e-11,atol=2e-13,method='DOP853');M=s.y[2:,-1].reshape(2,n,2,2)
 assert np.max(abs(np.linalg.det(M)-1))<1e-8
 assert np.max(abs(s.y[:2,-1]-[A,0]))<1e-8
 rates=np.log(np.maximum(1,np.max(abs(np.linalg.eigvals(M)),axis=-1)))/P
 return P,rates,M
for A in [.3,.15,.075,.0375]:
 ks=A*np.array([.2,.5,.65,1.,1.4])
 for name,cs in laws.items():
  P,r,M=floq(A,cs,ks);print('floq',A,name,'period',P,'trans',r[0],'long',r[1],flush=True)
  if A==.0375 and name in ['hard','soft']:
   g=cs[0];q=np.array([g/4,3*g/4])[:,None]*A*A;delta=ks**2+np.array([-g/4,3*g/4])[:,None]*A*A
   approx=.5*np.sqrt(np.maximum(0,q*q-delta*delta));assert np.max(abs(r-approx))/A**2<.003
def evolve(name,N,dt):
 A=.3;k=.15;L=2*np.pi/k;dx=L/N;x=np.arange(N)*dx;K=2*np.pi*np.fft.fftfreq(N,dx);om=np.sqrt(1+K*K);cs=laws[name]
 P,rate,M=floq(A,cs,[k]);pred=rate[0,0];eps=1e-5;u=np.full(N,A,dtype=complex);p=1j*eps*np.cos(k*x)
 def force():return -u*sum(c*abs(u)**(2*j-2) for j,c in enumerate(cs,2))
 def obs():
  r2=abs(u)**2;ux=np.fft.ifft(1j*K*np.fft.fft(u));V=r2/2+sum(c*r2**j/(2*j) for j,c in enumerate(cs,2));j=np.imag(np.conj(u)*p);E=dx*np.sum((abs(p)**2+abs(ux)**2)/2+V)
  amp=lambda a:2*np.mean(a*np.cos(k*x));return E,dx*j.sum(),np.sqrt(amp(u.imag)**2+amp(p.imag)**2),dx*np.sum(abs(j)),np.max(abs(u)),np.max(abs(u-np.conj(np.roll(u,N//2))))
 z=2**(1/3);n=round(P/dt);dt=P/n;rot=[(h,np.cos(h*om),np.sin(h*om)) for h in dt*np.array([1/(2-z),-z/(2-z),1/(2-z)])]
 d=[obs()]
 for i in range(70*n):
  for h,c,s in rot:
   p+=h/2*force();U=np.fft.fft(u);F=np.fft.fft(p);u=np.fft.ifft(c*U+s/om*F);p=np.fft.ifft(c*F-s*om*U);p+=h/2*force()
  if (i+1)%n==0:d.append(obs())
 d=np.array(d);t=np.arange(len(d))*P;growth=np.polyfit(t[30:61],np.log(d[30:61,2]),1)[0];err=np.max(abs(d[:,0]/d[0,0]-1));q=np.max(abs(d[:,1]));print('PDE',name,N,'pred',pred,'fit',growth,'amp ratio',d[-1,2]/d[0,2],'absQ ratio',d[-1,3]/d[0,3],'energy err',err,'netQ',q,'conjshift',d[:,5].max(),flush=True)
 assert err<1e-4 and q<1e-9 and d[:,5].max()<1e-8
 if name=='hard':assert abs(growth/pred-1)<.03 and d[-1,3]/d[0,3]>25
 if name in ('linear','soft'):assert d[-1,3]/d[0,3]<10
 return d[-1,2],growth
for name in laws:
 a=evolve(name,128,.2);b=evolve(name,256,.1);print('refinement',name,abs(a[0]/b[0]-1),flush=True);assert abs(a[0]/b[0]-1)<.025
~~~

RESUME HERE: established primary charge separation is known self-resonance, not a unique arithmetic mechanism. Distinct next test only: finite neutral broadband packet with a competing higher-power softening term and local flux accounting; determine whether charge separation and binding conditions can coexist without chosen narrowband seed, compare all same-mass controls. Do not infer permanent localization from finite evolution. No old gates, research files, schedules or workflows altered; CI not yet checked; no notification requested.
