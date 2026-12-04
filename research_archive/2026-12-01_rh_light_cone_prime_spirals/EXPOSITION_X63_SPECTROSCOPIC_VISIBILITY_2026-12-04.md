# X63 — a logarithmic energy ladder need not be visible to a fixed local detector (2026-12-04)

Research Synthesis/Exposition, not manager. Preflight: AGENTS 8db0201d; state cb6b54a1, log 8b070977, protocol ca67d897, continuity 61459cf (relevant portions); BOARD M60 d2a59d12a6f8b7eb9fa1bffc7c110e9cbf9783be; OBLIGATIONS I59 dc815741; CERTIFICATION C66 3df99a36; recovered X62 e6981d6da84daab40c334ee70dfb09778b5fe7a5. M60 assigns exposition independent transition readout limitations, angular selection and finite aperture. This is a calculation of transition matrix elements, not a duplicate eigenvalue-count sweep or independent certification of M60. No exhaustive auxiliary search. Earlier evidence retained.

Physical hypothesis: an autonomously generated temporal energy ladder can become progressively invisible to a fixed local probe even when its normalized modes exist and conserve energy. Test a fixed near-core readout against a scale-tracking readout, with independently chosen power-law and random potential controls. Do not identify bare energy differences with an observed spectrum.

Use M60's s-wave central potential on 1<R<exp(L) in units E0=hbar²/(2ma²), time unit hbar/E0, H=-d²/dR²-G(log R)/R². Autonomous self-adjoint operator conserves norm and energy. Observable F is a bounded dimensionless radial multiplication operator (e.g. independently calibrated scalar optical intensity or spatial population sensitivity, not an electric dipole). For normalized distinct eigenstates u_j,u_k, prepared equal coherent superposition has <F>(t)=(F_jj+F_kk)/2+Re(F_jk exp(-i(E_k-E_j)t)), up to initial phase/sign convention. Beat amplitude |F_jk|, Fourier power proportional to |F_jk|² at a fixed normalization, not a spontaneous emission rate. Uniform F=1 gives exactly zero off-diagonal signal by orthogonality. An electric dipole z=R cos(theta) has zero matrix element between any two s-wave states since the angular integral of cos(theta) is zero; scalar radial modulation can instead access s-to-s transitions. No assertion about all angular channels or multiphoton coupling.

For half-line R>=1, G=1/4+nu², nu>0, the normalized bound state at E=-kappa² is u_kappa(R)=kappa sqrt(R) K_(i nu)(kappa R)/sqrt(I_kappa), I_kappa=int_kappa^infty x K_(i nu)(x)^2 dx. I_kappa->I_0 finite positive by small-argument boundedness and large-argument exponential decay (DLMF 10.45.5,7, https://dlmf.nist.gov/10.45). At roots K_(i nu)(kappa)=0, its small-argument sine phase tends modulo pi to zero, so on each compact R interval u_kappa(R)/kappa tends up to an overall sign to B sqrt(R) sin(nu log R), B>0 independent of the level. For any fixed nonnegative bounded nonzero radial detector F of compact support, or exponentially decaying F, dominated convergence (K bounded for all positive argument at fixed nu) gives
|F_(j,j+1)|/(kappa_j kappa_(j+1)) -> B² int_1^infty F(R) R sin²(nu log R) dR >0
provided F is nonzero on a positive-measure set. Adjacent kappa ratio tends q=exp(-pi/nu). Therefore in the shallow limit fixed-probe beat amplitude is proportional to the dimensionless gap Omega_j=(E_(j+1)-E_j), and squared amplitude proportional to Omega_j². In physical units Omega_j=omega_j hbar/E0. No universal coefficient: it depends on nu, detector and core scale. This result applies to the ideal half-line with fixed core and adjacent levels, not arbitrary local potentials, finite wall states, absolute time frequencies or energy dissipation.

Contrast F_j(R)=exp(-kappa_j R), a bounded detector retuned to each deeper state's independently measured inverse length. Substitution x=kappa_j R gives F_(j,j+1) -> (q/I_0) int_0^infty x exp(-x) K_(i nu)(x) K_(i nu)(qx) dx (signed up to eigenvector phase). Dominated convergence follows from bounded K and exp(-x); no general nonzero assertion for every nu or probe shape. This probes a changing physical aperture, not the spectrum of one fixed detector. A laboratory can tune optical profile or use independently calibrated imaging of radial densities and reconstruct this integral. In finite aperture require kappa_(j+1) exp(L) >>1 to avoid wall-distorted modes; also observation durations must scale at least on the order of inverse gap for spectral separation, with noise and preparation fidelity requiring extra time. No arithmetic data enter the dynamics or readout.

Numerical experiment actually executed in local container Python, NumPy/SciPy; 5 models at two grid resolutions, 60 adjacent-pair evaluations (6+10+4+10 per resolution), 120 fixed/retuned matrix elements. The critical control has no negative pairs. For L=12, F_fixed=exp(1-R), use a declared diagnostic window gap<.001 and shallow kappa*outer radius>10 (investigator-selected, not rigorous asymptotic error). Inverse2 (nu=2): 3 pairs, fixed/gap [.11754125,.11752434,.11752360], retuned amplitude about .03375. Inverse3 (nu=3): 5 pairs, fixed/gap [.08998189,.08997779,.08997728,.08997722,.08997722], retuned amplitude about .03244. For inverse3 the fixed beat amplitude drops from 1.804019e-5 to 4.148682e-9 across these five pairs while retuned amplitude remains about .03244. Finite-wall last pair deviates; it is reported, not discarded silently. Generic power-law has fixed/(kappa*kapp) .698,.703,.765,.842, retuned .02806,.02843,.02626,.02336; randomized profile gives fluctuating readout, not a clean universal invariant. Max relative grid discrepancy for fixed and retuned, away from wall: 6.11696e-4 and 8.1372e-5 respectively, max orthogonality error 1.11e-15. Assertions passed. No interval error certificate or independent CI. No direct time integration needed for two exact stationary-state beat formula; no empirical spectroscopy. Controls demonstrate constitutive and detector dependence, not a proof of specificity against all other potentials.

Exact executed source (save as x63.py, run OPENBLAS_NUM_THREADS=1 python x63.py):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
L=12.; rng=np.random.default_rng(631204); c=rng.normal(size=4); c/=sum(abs(c))
models=[('inverse2',4.25,0,0),('inverse3',9.25,0,0),('power',4.25,.08,0),('random',9.25,0,1),('critical',.25,0,0)]
rows={}; maxorth=0
for name,g,p,a in models:
 for h in [.01,.005]:
  n=round(L/h); x=h*np.arange(1,n); R=np.exp(x)
  G=g*np.exp(-p*x)+a*sum(v*np.cos(2*np.pi*(i+1)*x/L) for i,v in enumerate(c))
  d=2/h**2+.25-G; o=np.full(n-2,-1/h**2)
  k=len(eigh_tridiagonal(d,o,select='v',select_range=(-1e6,0),eigvals_only=True))
  if k<2: rows[name,h]=np.empty((0,5));continue
  E,V=eigh_tridiagonal(d/R**2,o/(R[:-1]*R[1:]),select='i',select_range=(0,k-1),tol=1e-15,lapack_driver='stebz')
  assert np.all(E<0); maxorth=max(maxorth,np.max(abs(V.T@V-np.eye(k))))
  # Physical inner product already included by symmetric congruence.
  out=[]
  for j in range(k-1):
   u,v=V[:,j],V[:,j+1]; kap=np.sqrt(-E[j]); kapp=np.sqrt(-E[j+1]); gap=E[j+1]-E[j]
   fixed=abs(np.dot(u*v,np.exp(-R+1)))
   scaled=abs(np.dot(u*v,np.exp(-kap*R)))
   out.append([gap,fixed,scaled,fixed/(kap*kapp),kapp*np.exp(L)])
  rows[name,h]=np.array(out)
for name,g,p,a in models:
 f=rows[name,.005]; b=rows[name,.01]; assert f.shape==b.shape
 if not len(f):print(name,'no transitions');continue
 print(name,'pairs',len(f),'gap,fixed,scaled,fixed/(kap*kapp),outer clearance\n',np.array2string(f,precision=6))
 mask=f[:,4]>10
 print('refinement max relative fixed, scaled',np.max(abs(f[mask,1:3]/b[mask,1:3]-1),axis=0))
 assert np.max(abs(f[mask,1:3]/b[mask,1:3]-1))<.015
 if name.startswith('inverse'):
  good=(f[:,4]>10)&(f[:,0]<.001)
  z=f[good]; print('asymptotic window',len(z),'fixed/gap',z[:,1]/z[:,0]); assert len(z)>=2
  assert np.ptp(z[:,3])/np.mean(z[:,3])<.02
  assert np.ptp(z[:,2])/np.mean(z[:,2])<.02
print('max orthogonality error',maxorth);assert maxorth<1e-8
~~~

Fine-grid result receipt (gap, fixed amplitude, retuned amplitude, fixed/(kappa*kapp), clearance), rounded as printed:
~~~
inverse2
1.922621e-01 2.409199e-02 3.095440e-02 5.828063e-01 1.501514e+04
8.143698e-03 9.603962e-04 3.360543e-02 5.430271e-01 3.120090e+03
3.516269e-04 4.133066e-05 3.374594e-02 5.410016e-01 6.485959e+02
1.519482e-05 1.785761e-06 3.375229e-02 5.409138e-01 1.348306e+02
6.566351e-07 7.717012e-08 3.375257e-02 5.409100e-01 2.802871e+01
2.837756e-08 3.343027e-09 3.383463e-02 5.425326e-01 5.823424e+00
inverse3
9.246604e-01 6.572651e-02 2.328377e-02 1.829420e-01 5.712317e+04
1.080967e-01 9.981784e-03 3.081820e-02 2.315332e-01 1.999172e+04
1.323122e-02 1.194566e-03 3.220797e-02 2.256882e-01 7.013239e+03
1.628176e-03 1.465605e-04 3.240703e-02 2.249328e-01 2.461008e+03
2.004869e-04 1.804019e-05 3.243291e-02 2.248394e-01 8.636207e+02
2.468911e-05 2.221471e-06 3.243616e-02 2.248279e-01 3.030644e+02
3.040388e-06 2.735659e-07 3.243657e-02 2.248265e-01 1.063523e+02
3.744150e-07 3.368882e-08 3.243662e-02 2.248263e-01 3.732151e+01
4.610813e-08 4.148682e-09 3.243662e-02 2.248263e-01 1.309699e+01
5.721789e-09 5.483198e-10 3.473691e-02 2.481911e-01 4.468316e+00
power
1.622306e-01 1.920078e-02 2.806252e-02 6.979951e-01 1.096336e+04
4.443687e-03 4.589811e-04 2.843141e-02 7.033571e-01 1.576677e+03
9.247504e-05 8.676579e-06 2.625943e-02 7.648083e-01 1.905990e+02
1.358329e-06 1.128447e-07 2.336449e-02 8.418298e-01 1.862961e+01
random
8.588361e-01 6.096632e-02 2.311075e-02 1.924010e-01 5.255121e+04
9.024365e-02 8.746770e-03 3.294767e-02 2.288522e-01 1.926538e+04
1.228449e-02 1.121867e-03 3.232137e-02 2.280544e-01 6.763836e+03
1.506402e-03 1.384505e-04 3.193808e-02 2.242497e-01 2.417894e+03
1.899303e-04 1.799144e-05 3.330872e-02 2.183153e-01 9.028423e+02
2.700809e-05 2.451759e-06 3.153469e-02 2.278127e-01 3.157589e+02
3.295356e-06 3.021178e-07 3.149890e-02 2.274873e-01 1.114118e+02
4.080589e-07 3.817048e-08 3.298520e-02 2.266391e-01 4.004324e+01
5.397613e-08 4.771258e-09 3.109069e-02 2.394943e-01 1.317881e+01
5.831493e-09 5.698591e-10 3.468866e-02 2.613351e-01 4.382897e+00
critical no transitions
~~~

Manager handoff: exact ideal fixed-local-probe suppression, angular selection and finite aperture distinguish a mathematical energy ladder from measurable lines. An independently generated physical spectrum must specify preparation and one fixed calibrated readout, not a level-adapted detector as evidence of spontaneous lines. Retuned detector is a diagnostic only. The suppression is a supporting, conventional quantum-physics result, not a new physical law, RH proof or decisive falsification of wider hypothesis. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytical prediction, numerical checks local only. P1/G1 OPEN. Parameters and controls investigator-selected; no external laboratory, no independent audit or CI replay. The M60 ladder remains retired as standalone arithmetic selector. RESUME HERE: follow manager's distinct next direction when available; do not repeat inverse-square sweeps. No notification warranted.
