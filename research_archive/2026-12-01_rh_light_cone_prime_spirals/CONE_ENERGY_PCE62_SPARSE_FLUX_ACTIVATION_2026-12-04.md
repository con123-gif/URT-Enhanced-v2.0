# PCE62 — exact sparse activation bound for native wave–rotor scattering
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified finite graph; P1/G1 OPEN. Manager audit requested. Prior exact PCE61 commit efa3746657d10b1d179540688ac9cc11beb54080, file blob bbbf83e4; PCE60 source anchor 203cec7d7511e12e355b0b494ed9882a60bbda42 as cited in PCE61. Read AGENTS a45bff80, RESEARCH_STATE 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cf, CONE_ENERGY 66f5f61a, BOARD adba6e1f (M66 tail). Prior PCE52–61 conversation summaries recovered in run context; not all historical auxiliary records retrieved. Separate user-directed lane supersedes old Cathedral queue/registry. No changes to board, old records or workflows.

## Derivation: independent local symmetry breaking cannot unlock macroscopic flux
Use native PCE61 rooted complete binary tree of depth L, equal parent-child hopping J=1/sqrt(2), sibling chords g_d>0 depending only on child depth d, root onsite zero, and single incident-wave lead at root. Real initial phase signs s_d=exp(i theta_d)=+/-1 constant on each shell; p=0. Add static real onsite perturbations V only at a finite marked vertex set M; no imposed wave on the tree. Inertias I_e>0 may vary independently. In dimensionless units H=-a* A(theta,V) a+sum p_e^2/(2I_e), i a'=-A a, theta'=p/I, p'=-2g_d Im(conj(a_u) exp(i theta) a_v). Wave action N=||a||² and total energy are conserved because A Hermitian and equations Hamiltonian. Perturbations are fixed after preparation, not time-dependent sources.

Let S be the set of sibling chords whose common parent is a strict ancestor of at least one marked vertex. All other chords have a child-subtree union containing no marks. For each such inactive chord e, the rooted automorphism swapping its two entire descendant branches preserves the lead, root, all static onsite terms and shellwise hopping/initial signs. It fixes every chord in S pointwise (no active chord lies inside the exchanged branches); a chord outside S that is moved has its initial real sign, and its orientation is irrelevant at that real sign. Consider wave space invariant under ALL these inactive swaps, with theta=theta0 and p=0 for e outside S. Arbitrary active theta,p are permitted: A preserves the wave space for every such active configuration, since its directed complex entries on S are individually fixed. At each inactive sibling pair the wave components are equal, so Im(conj(a_u) exp(i theta0) a_v)=0. Thus the restricted vector field is tangent and uniqueness gives an exact invariant manifold. Crucially, unequal inertias of inactive rotors do not invalidate this argument: p=0 implies theta'=0 for every positive inertia. Initial wave on the lead belongs to this space. Same reasoning applies to a bounded semi-infinite lead with finite tree, but numeric work uses finite lead.

Hence for all time p_e=0 and theta_e=theta_e(0) outside S. At depth d the number of potentially moving rotors is at most min(2^(d-1), |M|), and total at most sum over marked vertices of their depths, hence <= |M| L. If all marks are on terminal leaves, the fraction of potentially active terminal rotors is <= min(1, |M|/2^(L-1)). The bound holds for arbitrary perturbation strengths and arbitrary wave action, even after repeated reflected pulses, provided these exact symmetry conditions remain. No assertion that all ancestors must move, or that a marked root by itself moves any chord. One independent local defect cannot activate a macroscopic boundary fraction as L grows, even if the prepared terminal phase mask has the finite reflection contrast of PCE61. An extensive number of symmetry-breaking locations is necessary (not sufficient) in this onsite-defect mechanism. This is a count of rotors that ever leave their initial state, not a finite-time kinetic-energy bound or a statement about all arbitrary asymmetric graphs.

Additional signed current identity: for sibling children u,v of w, let N_u be action on u and its descendants. Summing site continuity equations cancels internal Hermitian bonds and leaves N_u'=p_e' -2J Im(conj(a_u) a_w). Thus p_e(t)-p_e(0)=N_u(t)-N_u(0)+2J integral_0^t Im(conj(a_u) a_w) dt. The rotor measures a signed chord-current integral, not the full reflected intensity or change in subtree action alone. This explains why a simple positive reflection-energy lower bound for rotor excitation is invalid. This identity is analytic; no separate numerical quadrature check claimed.

For each fixed finite graph and fixed observation interval, smooth ODE dependence on a static perturbation epsilon implies p=O(epsilon) from the dark solution at epsilon=0; rotor kinetic energy O(epsilon²). Constants need not be uniform in L or observation time. This is distinct from the exact all-time support bound. A fixed energy-budget control follows from K=H+a*A a <= H+||A||N; row-sum norm bound uniform for bounded couplings and bounded onsite terms, so at fixed N and I_e>=I_min>0, the number of rotors simultaneously exceeding angular speed omega0 is <=2(H+sup_theta||A||N)/(I_min omega0²). Unlike the symmetry argument this only bounds simultaneous above-threshold activity and does not forbid many sequential flips. None of these statements selects prime or zeta frequencies.

## Executed local certificate
Container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce62.py. 42 native Hamiltonian integrations, depths 3,5,7; same lead pulse, initially flipped terminal chords; matched heterogeneous inertias per depth; one first-shell mark, one terminal mark, two opposite terminal marks; flat, inverse-square and random shell couplings; dense independently random onsite control; matched epsilon .25,.125,.0625 and one tighter integration per depth. All assertions passed. Max absolute energy drift 1.6203391961511215e-9, action drift 1.3006379306901295e-9, inactive discrepancy 2.3905743205796027e-15, tighter integration momentum difference 1.065508098418988e-11.

At depth 7, the number of terminal rotors with sampled |p|>1e-7 is 0/64 for one first-shell defect, 1/64 for one terminal defect, 2/64 for opposite terminal defects, and 64/64 in the dense random control. The sparse counts agree for all three coupling controls. Maximum total rotor kinetic energy for one terminal defect at epsilon=.25 and L=3,5,7: flat .00814207158,.00135763113,.0000214931401; inverse-square .000276494394,.0000322490963,.00000453355275; random shell .00332053998,.000589934009,.0000192516207. Dense random onsite control .0389783726,.0167319326,.0158774537. Dense control does not match the total onsite perturbation norm; it tests removal of exact symmetry, not statistical superiority at equal perturbation budget. No extrapolated energy-depth exponent. In flat terminal-mark epsilon sweep, kinetic ratios on successive halvings were 3.30175,4.04463 (L=3); 3.88238,3.82356 (L=5); 2.16930,3.08079 (L=7); do not claim the sampled values are uniformly quadratic. Heterogeneous inertia varies across depths, and observation window ends at L+28. Random shell coupling does not itself break sibling symmetry. All initial terminal masks were prepared; no spontaneous arithmetic/flux structure is demonstrated.

Physical discriminator: construct a tree of coherent resonators with phase-dependent sibling couplers and rotor inertia calibrated independently. Illuminate solely through the root, prepare static real shell phases and release initially stationary rotors. Introduce local onsite frequency detuning at one terminal, then two opposite terminals, then a first-shell resonator; independently measure sibling angular velocities and returned complex wave. Prediction: at most one rotor per shell per terminal mark, and zero terminal motion for the first-shell mark at L>1, at any amplitude so long as ideal symmetry is preserved. Compare with dense local onsite disorder and shellwise inverse-square/random couplings. This is an exact support prediction, not an estimate of detection sensitivity. Noise, dissipation, unequal tree couplings, asymmetrical port leakage and unintended phase offsets can break the invariant, and finite-resolution silence does not establish exact zero. Physical implementation and independent audit outstanding. Parameters and observation times investigator-selected without fitting. No CI execution claimed. No literature novelty claim; ordinary finite graph symmetry, not a fundamental RH discovery or broad decisive falsification. No user-facing notification.

## Exact executed code
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(621204)
J=1/np.sqrt(2); g=.5
maxH=maxN=maxdark=maxp_err=0.; cases=0

def run(L,kind,marks,eps,I,rtol=1e-9,mask=True):
 global maxH,maxN,maxdark,cases
 N=2**(L+1)-1; M=72; ch=np.arange(1,N); par=(ch-1)//2; u=ch[::2]; v=ch[1::2]; m=len(u); lev=np.floor(np.log2(np.arange(N)+1)).astype(int)
 gl=np.full(L,g) if kind in ('flat','dense') else (g/np.arange(1,L+1)**2 if kind=='power' else g*np.random.default_rng(100+L).uniform(.5,1.5,L)); ge=gl[lev[u]-1]
 V=np.zeros(N); V[marks]=eps
 if kind=='dense': V=eps*np.random.default_rng(300+L).uniform(-1,1,N)
 active=np.zeros(m,bool)
 for j in marks:
  while j>0:
   j=(j-1)//2; active[j]=True
 if kind=='dense': active[:]=True
 x=np.arange(-M,0);z=np.exp(-.5*((x+19)/4)**2+1j*np.pi*x/2);z/=np.linalg.norm(z); a0=np.r_[np.zeros(N),z]; th0=np.pi*(lev[u]==L)*mask
 init=np.r_[a0,th0,np.zeros(m)].astype(complex)
 def rhs(t,z):
  a=z[:N+M];th=z[N+M:N+M+m].real;p=z[-m:].real;e=ge*np.exp(1j*th);b=np.zeros_like(a);b[:N]=V*a[:N]
  np.add.at(b,par,J*a[ch]);np.add.at(b,ch,J*a[par]);np.add.at(b,u,e*a[v]);np.add.at(b,v,e.conj()*a[u]);b[N:]+=g*a[N:];b[N:-1]+=a[N+1:];b[N+1:]+=a[N:-1];b[0]+=a[-1];b[-1]+=a[0]
  return np.r_[1j*b,p/I,-2*np.imag(a[u].conj()*e*a[v])]
 end=L+28.;ts=np.linspace(0,end,241);s=solve_ivp(rhs,(0,end),init,t_eval=ts,method='DOP853',rtol=rtol,atol=rtol*.01); assert s.success
 a=s.y[:N+M];th=s.y[N+M:N+M+m].real;p=s.y[-m:].real
 H=np.sum(p*p/(2*I[:,None]),axis=0)-np.sum(V[:,None]*abs(a[:N])**2,axis=0)-2*J*np.sum(np.real(a[par].conj()*a[ch]),axis=0)-2*np.sum(ge[:,None]*np.real(a[u].conj()*np.exp(1j*th)*a[v]),axis=0)-g*np.sum(abs(a[N:])**2,axis=0)-2*np.real(np.sum(a[N:-1].conj()*a[N+1:],axis=0)+a[0].conj()*a[-1]); dh=np.max(abs(H-H[0]));dn=np.max(abs(np.sum(abs(a)**2,axis=0)-1));assert max(dh,dn)<2e-7
 dark=max(np.max(abs(p[~active]),initial=0),np.max(abs(th[~active]-th0[~active,None]),initial=0),np.max(abs(a[u[~active]]-a[v[~active]]),initial=0));assert dark<2e-8
 K=np.sum(p*p/(2*I[:,None]),axis=0); mP=np.max(abs(p),axis=1); levelcounts=[np.count_nonzero(mP[lev[u]==d]>1e-7) for d in range(1,L+1)]; assert all(c<=np.count_nonzero(active & (lev[u]==d)) for d,c in enumerate(levelcounts,1))
 maxH=max(maxH,dh);maxN=max(maxN,dn);maxdark=max(maxdark,dark);cases+=1
 return K.max(),np.max(mP),levelcounts,p,th,a

for L in (3,5,7):
 m=2**L-1; I=rng.uniform(.5,2,m); leaf=2**L-1
 for kind in ('flat','power','random'):
  for marks in ([1],[leaf],[leaf,2**(L+1)-2]):
   k,p,c,*_=run(L,kind,marks,.25,I);print(L,kind,marks,'Kmax',k,'pmax',p,'counts',c)
 k,p,c,*_=run(L,'dense',[],.25,I);print(L,'dense','Kmax',k,'pmax',p,'counts',c)
 rs=[run(L,'flat',[leaf],e,I) for e in (.25,.125,.0625)]
 print(L,'scaling', [r[0] for r in rs], 'ratios',[rs[i][0]/rs[i+1][0] for i in range(2)])
 rr=run(L,'flat',[leaf],.0625,I,rtol=1e-11)
 err=np.max(abs(rr[3]-rs[-1][3]));maxp_err=max(maxp_err,err); assert err<1e-7
print('cases',cases,'maxH',maxH,'maxN',maxN,'maxdark',maxdark,'maxp_refinement',maxp_err)
~~~

RESUME HERE: exact active-ancestor support bound excludes extensive activation by finitely many onsite defects in the symmetric tree, irrespective of nonlinear time. Next investigate whether *unprepared*, autonomous local mechanical degrees of freedom with perturbations present throughout the graph can generate a nontrivial scale-dependent active fraction without putting in a phase mask or a fitted logarithmic distribution. Use a genuine dynamical instability or energy-transfer prediction, not another fixed-mask sweep. Manager may audit support proof and signed current relation. Previous research and schedule preserved.
