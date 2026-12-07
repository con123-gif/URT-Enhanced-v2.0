# X137 — A zero-power symmetry port can carry constitutive information in momentum stress
2026-12-07. Research Synthesis/Exposition handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped continuum identities and finite Taylor test; P1/G1 OPEN.

Assignment: M136 47c302e717c6f3b5bffa85b912cf48ef7b7b03b8 (BOARD): distinguish actual positive-energy flux from detector symmetry. X136 9375bd5927bdca19525e60d687b2c874b46680bf concerns KdV quadratic current, not energy. PA136 0bb0a595b7065c080d9d579c2ac1f408938e5b2f already independently derives local energy-current onset and finite-chain test; do not duplicate that trajectory sweep. Here use longitudinal momentum stress, not a second audit or a second manager. Read AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd opening sections, latest CI summary 8d8bdb7b PASS 10:48 UTC for 0313f89 (not this result), recent commits; search scalar flux Taylor returned no matches but PA136 was found directly. Historical retrieval incomplete; no novelty or priority claim.

Hypothesis: an energy-current-blind reflection center can still distinguish calibrated nonlinear material laws by a force/stress measurement. Take M136 real scalar field u_tt=u_xx-u-a u^m, m odd >=3, a>=0, dimensionless wave speed 1, potential V=u²/2+a u^(m+1)/(m+1). Let e=(u_t²+u_x²)/2+V, J=-u_t u_x, P=(u_t²+u_x²)/2-V. Differentiation of the field equation gives e_t+J_x=0 and J_t+P_x=0 (momentum density equals energy current in these units), |J|<=e, |P|<=e. In physical units with energy-density unit e_ref and wave speed c, J_phys=c e_ref J, momentum density=e_ref J/c, stress=e_ref P. The flux of momentum through a section is P, not J; for a slab the net momentum change is the difference between the stresses at its two ends. Exact reflection symmetry keeps J(0,t)=0 for even initial data, but P(0,t) need not vanish. This does not imply nonzero net force on a symmetric free probe or a work-producing port: a calibrated stress sensor with negligible loading or a boundary stress measurement is required. The constitutive potential is independently recoverable from e-P=2V, provided e and P really are calibrated local observables of this scalar model. A spectrum alone is not enough.

Set u(0,x)=0, u_t(0,x)=f(x), and compare to linear w with identical initial data. By smooth time-odd Taylor expansion u-w=-a f^m t^(m+2)/[(m+1)(m+2)]+O(t^(m+4)). Then v difference = -a f^m t^(m+1)/(m+1)+O(t^(m+3)); gradient contribution starts at order m+3. The kinetic difference at order m+1 is -a f^(m+1)/(m+1), and the potential difference is +a f^(m+1)/(m+1). Therefore:
P_a-P_0 = -2a f^(m+1) t^(m+1)/(m+1) + O(t^(m+3)),
e_a-e_0 = O(t^(m+3)).
For f!=0 the stress decrement has fixed negative sign, cubic t^4, quintic t^6, one order earlier than PA136's energy-current contrast. At reflection center even the latter is identically zero. The leading energy-density contrast cancels, but stress responds. Mixed forces have leading cubic term; identifying quintic requires controlling higher-order cubic contributions. Physical test: independently calibrate linear restoring law and initial velocity, compare stress at zero-energy-flux plane against linear control and record local energy plus field, not total spectral power. The same local prediction works for mixed phases away from symmetry planes; energy/current calibration must not be inferred from a field peak. This is not a prime or zeta mechanism.

Executed container Python /tmp/x137.py, NumPy, OPENBLAS_NUM_THREADS=1, twice with exact stdout replay match. 36 material/preparation/resolution/time rows, 12 reported early rows. Continuum Taylor polynomial through t^13, derivative via FFT on N=128,256 points, no new trajectory integrations. Pure cubic/quintic a=1, same M136 mean initial energy 2.25, single cosine, five-mode inverse-square and seeded random-phase control. Matched linear reference for each. Maximum relative L2 stress onset error at t=.04: .00713259243; maximum norm energy contrast/stress contrast .000618530101. Errors increase at .06,.08 as predicted by higher terms. All assertions passed, including sampled mean energy error <1e-7 and stress-energy reconstruction <1e-12. At N=256,t=.04:
single m3: stress 4.47831962683, J 1.22e-15, relative error .00258189, energy/stress contrast .000204185;
single m5: stress 4.47842203842, J -2.19e-15, error .00351892, ratio .000158086;
power m3: stress 8.84525039573, J -3.44e-16, error .00498256, ratio .000618530;
power m5: stress 8.84564798381, J -8.44e-15, error .00713259, ratio .000503654;
random m3: stress .692353951699, J -.0370787576262, error .00361217, ratio .000385168;
random m5: stress .692356387606, J -.0370788098515, error .00508457, ratio .000308079.
All dimensions above normalized. Numerical results are finite Taylor evaluations, not independent solver trajectories, nor a rigorous truncation remainder bound. Selected f, m, a, phase seed, time samples and resolutions; ideal effective scalar continuum, no independent constitutive calibration or detector loading model, no laboratory or CI validation. Polynomial coefficients of interest are low enough in spatial bandwidth for the chosen grids in exact arithmetic; finite FFT roundoff is not interval-certified. This gives a scoped conventional physical discriminator, not autonomous arithmetic spectrum generation or a substantial fundamental discovery.

Executed replay:
~~~python
import numpy as np
rng=np.random.default_rng(137)
phase=rng.uniform(-np.pi,np.pi,5)
rows=[]
for N in (128,256):
 x=2*np.pi*np.arange(N)/N;k=np.fft.fftfreq(N,1/N)
 def dx(v):return np.fft.ifft(1j*k*np.fft.fft(v)).real
 def L(v):return np.fft.ifft(-(1+k*k)*np.fft.fft(v)).real
 def coeff(f,m):
  q=np.zeros((14,N));q[1]=f
  for n in range(1,12,2):
   p=np.zeros_like(q);p[0]=1
   for _ in range(m):
    p=np.array([sum(p[j]*q[i-j] for j in range(i+1)) for i in range(14)])
   q[n+2]=(L(q[n])-(p[n] if m else 0))/((n+1)*(n+2))
  return q
 def ev(q,t,m):
  u=sum(q[i]*t**i for i in range(1,14,2));v=sum(i*q[i]*t**(i-1) for i in range(1,14,2));g=dx(u)
  V=u*u/2+(u**(m+1)/(m+1) if m else 0)
  e=(v*v+g*g)/2+V;P=(v*v+g*g)/2-V;J=-v*g
  return u,v,g,e,P,J
 for name in ('single','power','random'):
  f=3*np.cos(x) if name=='single' else sum(j**-2*np.cos(j*x+(phase[j-1] if name=='random' else 0)) for j in range(1,6))
  f=f*3/np.sqrt(2*np.mean(f*f));q0=coeff(f,0)
  for m in (3,5):
   q=coeff(f,m);C=-2*f**(m+1)/(m+1);errs=[]
   for t in (.04,.06,.08):
    u,v,g,e,P,J=ev(q,t,m);w,z,h,e0,P0,J0=ev(q0,t,0)
    d=q-q0;du=sum(d[i]*t**i for i in range(1,14,2));dv=sum(i*d[i]*t**(i-1) for i in range(1,14,2));dg=dx(du)
    dk=(dv*(v+z)+dg*(g+h))/2;dV=du*(u+w)/2+u**(m+1)/(m+1)
    dP=dk-dV;de=dk+dV
    err=np.linalg.norm(dP/t**(m+1)-C)/np.linalg.norm(C);errs.append(err)
    eratio=np.linalg.norm(de)/np.linalg.norm(dP)
    assert err<.20 and eratio<.20 and abs(e.mean()-2.25)<1e-7
    assert np.max(abs((e-P)-2*(u*u/2+u**(m+1)/(m+1))))<1e-12
    if name!='random':assert abs(J[0])<1e-8
    if t==.04: rows.append((N,name,m,err,eratio,float(P[0]),float(J[0])))
   assert errs[0]<errs[1]<errs[2]
for r in rows:print(*r)
print('max early error',max(r[3] for r in rows),'max energy/stress difference ratio',max(r[4] for r in rows))
~~~

RESUME HERE / manager handoff: retain PA136 local flux onset and M136 field harmonic result, add distinct momentum stress measurement to avoid conflating zero energy transport with absence of mechanical stress or constitutive response. Do not repeat prepared periodic harmonics as an arithmetic generator. Next exposition should follow manager's new broadband physical mechanism and distinguish energy crossing, impulse and local constitutive response. No notification-worthy discovery. Existing evidence, protected files, specialist allocations and schedules unchanged.
