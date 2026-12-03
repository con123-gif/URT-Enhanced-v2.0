# PCE29 — inertia-protected response zeros, not resonance poles (2026-12-03)

Preflight: root AGENTS 8db0201d, continuity 61459cfd, current BOARD tail P-M30, CONE_ENERGY.md 66f5f61a, PCE27 c6c28aca, PCE28 7f214f8b, protected rotor ratio obstruction 152b3404, PCE18 and dark-sector detuning inspected. The main board and those lane records contain no earlier antiresonance calculation found by exact keyword search. Not an exhaustive archive or literature search. Prior result forbids constant distinct rotor-bright resonance ratios under independent inertia variation; here examine the different, measurable transfer-function zeros. Manager P-M30 asks protected graph rotor observable, not continuum vacuum pair susceptibility. No old gates, workflows, peer files or schedules changed. Full historical transcripts and old certificates not replayed. Separate project only.

## Exact signed physical response

Start with the independently derived positive graph wave–rotor Hessian of CONE_ENERGY.md at its Perron fixed-action minimum. Normalize all coordinates except one selected rotor to unit kinetic mass. Then the conservative quadratic Hamiltonian is (|p|² + P²/I + u^T A u + 2 y b^T u + d y²)/2, A>0, d>b^T A^-1 b, I>0. u denotes other coordinates, y the selected rotor angle, p,P conjugate momenta. Units J0 and hbar/J0; reduced inertia is energy*time² in corresponding units. Weak external torque F applied to y, measure y at the same port. For harmonic force at squared angular frequency x, solve (A-x Id)u+b y=0, b^T u+(d-I x)y=F. Diagonalize A; for each distinct eigenvalue a_i retain only its projected b direction, beta_i=||Proj_i b||²>0, all other directions exactly invisible. Then in the coupled block

chi(x)=y/F=1/[d-I x + sum_i beta_i/(x-a_i)].

This is the same Schur complement used for the prior resonance no-go, but analyze its zeros, not its poles. At each active a_i, the continued susceptibility has a simple zero, with chi'(a_i)=1/beta_i independent of I. Between poles of its denominator, derivative of denominator is -I-sum_i beta_i/(x-a_i)^2<0; denominator at x=0 is positive, at a_1 from left it tends to -infinity, from right to +infinity, and at +infinity to -infinity. Consequently exactly m+1 positive bright squared frequencies strictly interlace the m response zeros, for EVERY I>0. Dark modes at coincident a_i do not change the scalar continued response. All zero positions and ratios are independent of the selected rotor inertia. They are NOT normal mode poles or intrinsic decay rates. In general they depend on the other rotors' inertias, graph geometry and couplings. The earlier pole-ratio no-go remains valid.

At exact zero x=a_i, in the active block y=0, u_i=F/sqrt(beta_i), u_j=0 for j!=i. For real force F0 cos(sqrt(a_i) tau), the particular periodic motion has constant internal energy a_i F0²/(2 beta_i), with zero port motion and zero instantaneous port work. This is a prepared particular solution; in an undamped system arbitrary free transients do not decay. A weakly coupled antiresonance may need large internal motion at fixed drive, violating linearization. Reduce drive accordingly, and measure internal wave amplitude as an independent observable. The sign of the displacement response changes across the zero, despite positive Hamiltonian energy and nonnegative modal pole weights. This is an explicit mechanism producing signed interference zeros without zeta amplitudes or prime inputs.

## Dissipation control and experimental discriminator

Add only small viscous damping gamma>=0 uniformly to the mass-normalized other coordinates and eta>=0 to the selected rotor, as an explicitly nonconservative measurement control, not the native model. The unforced energy derivative becomes -gamma|udot|²-eta|ydot|². Complex Laplace response is

chi(s)=1/[I s²+eta s+d - sum_i beta_i/(s²+gamma s+a_i)].

Each quadratic s²+gamma s+a_i has distinct roots from other a_j and the reciprocal response has exactly these zeros (double zero at critical damping), independent of I and eta. For gamma>0 the zeros need not lie on the imaginary axis. At real drive omega=sqrt(a_i), chi(i omega) = [i beta_i/(gamma omega)+R_i(gamma)]^-1, with R_i bounded as gamma ->0 for fixed separated modes and fixed I,eta. Thus |chi(i omega)| ~ gamma omega/beta_i. This predicts a nonzero notch floor, not an exact real-frequency minimum location at finite damping. A local lossless expansion chi(a_i+h)=h/[beta_i+h R_i(h)] gives the characteristic squared-frequency width beta_i/|R_i(0)| when R_i(0) nonzero and locally stable. No universal linewidth is implied. If beta_i tends to zero the visible zero can become unresolvably narrow; at beta_i=0 the corresponding clamped mode is absent from the port response. Nonuniform damping need not preserve the stated zero locations. No assumption of dissipative relaxation in the native system.

Equal-edge triangle, unit edge energies, occupation 3: a=9,beta=12,d=2. The two bright pole ratios change with I as in prior theorem, but the one response zero remains at reduced omega=3. With gamma=.04 its complex zeros are -.02 +/- 2.99993333 i, unchanged when I or eta is varied. Calibrate couplings and inertia independently, perform weak torque sweep, measure complex displacement and internal wave field, then change I by factors of ten while preserving equilibrium. Predict moving poles, unchanged lossless notch center and slope in x, and the above damping floor. Distinguish the real notch minimum at finite damping from the complex zero. Material drift, nonlinearities, finite preparation time and measurement bandwidth are not modeled. No laboratory run. These are standard linear-response mechanisms, no literature priority claim or arithmetic-specific identification.

## Local executed certificate

NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0 after correction. 13 physical graph instances (equal triangle, eight independently seeded random positive weighted nine-site path-plus-three-chord networks, four ordinary distance^-p hopping controls with p=.5,1,2,3), 3 inertias each. 39 full and active reduced eigensystem pairs, 363 exact zero and local slope solves, 726 damped real-frequency comparisons at two small damping resolutions, nine complex zero checks for triangle. Full modal vs Schur maximum scaled discrepancy 6.025001447596003e-12; exact active bordered solve rotor response zero within floating precision; maximum slope relative discrepancy 9.92761428619815e-13; damped floor relative discrepancy 2.847318900212059e-5; damped bordered vs Schur response discrepancy 6.7850369193716e-16. Active eigenvalue grouping tolerance 1e-9, beta cutoff 1e-12, finite controls only. Random and power controls both show protected zeros, with largest/smallest zero-frequency ratios ranging 14.4805869 to 24.2221524; no universal material-independent ratio. Minimum active beta ranged down to 1.410282262e-10. Initial certificate failed because a 1e-10 rotor participation cutoff missed a very weak bright pole; replaced with direct active arrowhead eigenvalues. Another initial slope check failed because adding a tiny offset rounded to the original floating-point frequency; corrected by evaluating the explicitly derived local offset formula. For the same reason the damped diagonal uses exact a_i-x offsets before adding the imaginary part, rather than squaring sqrt(x) in floating point. These are numerical-resolution limitations, not failed physics assertions; the slope check checks the local formula rather than an independent resolvable frequency sweep. Damping values chosen to resolve the local asymptotic, not fitted to target frequencies. No hardware or CI assertion.

Reproduction code (executed locally, final version):
~~~python
import numpy as np
from scipy.linalg import eigh, null_space

def matrix(n, edges, chords, weights):
 A=np.zeros((n,n))
 for (u,v),w in zip(edges+chords,weights):A[u,v]+=w;A[v,u]+=w
 vals,U=eigh(A);r=abs(U[:,-1])*np.sqrt(n);Q=null_space(r[None,:]);m=Q.T@(vals[-1]*np.eye(n)-A)@Q
 vals,V=eigh(m);root=(V*np.sqrt(vals))@V.T;C=np.zeros((n,len(chords)));D=[]
 for j,((u,v),w) in enumerate(zip(chords,weights[len(edges):])):
  C[u,j]=-np.sqrt(2)*w*r[v];C[v,j]=np.sqrt(2)*w*r[u];D.append(2*w*r[u]*r[v])
 b=root@Q.T@C;return np.block([[m@m,b],[b.T,np.diag(D)]])

def active(A,b):
 a,V=eigh(A);B=V.T@b;aa=[];beta=[];i=0
 while i<len(a):
  j=i+1
  while j<len(a) and abs(a[j]-a[i])<1e-9:j+=1
  q=np.sum(B[i:j]**2)
  if q>1e-12:aa.append(a[i:j].mean());beta.append(q)
  i=j
 return np.array(aa),np.array(beta)

rng=np.random.default_rng(20261203);n=9;edges=[(i,i+1) for i in range(n-1)];chords=[(0,2),(3,6),(5,8)]
models=[('triangle',matrix(3,[(0,1),(1,2)],[(0,2)],np.ones(3)))]
for k in range(8):models.append(('random'+str(k),matrix(n,edges,chords,rng.uniform(.5,1.5,len(edges)+len(chords)))))
for p in [.5,1,2,3]:models.append(('power'+str(p),matrix(n,edges,chords,np.array([abs(v-u)**(-p) for u,v in edges+chords]))))
maxresp=maxzero=maxslope=maxdamp=maxroot=0.;num=zerocount=dampcount=0
for name,K in models:
 A=K[:-1,:-1];b=K[:-1,-1];d=K[-1,-1];a,beta=active(A,b);assert len(a)>0
 for I in [.1,1.,10.]:
  z=1/I;L=K.copy();L[-1,:]*=np.sqrt(z);L[:,-1]*=np.sqrt(z);lam,V=eigh(L);p=V[-1]**2
  B=np.diag(np.r_[a,z*d]);B[-1,:-1]=B[:-1,-1]=np.sqrt(z*beta);bright=eigh(B,eigvals_only=True)
  assert np.all(bright[:-1]<a) and np.all(a<bright[1:])
  num+=1
  for x in np.geomspace(.001,100,17):
   if min(abs(lam-x))<1e-8 or min(abs(a-x))<1e-8:continue
   pred=1/(d-I*x+np.sum(beta/(x-a)));modal=z*np.sum(p/(lam-x));err=abs(pred-modal)/max(1,abs(pred));maxresp=max(maxresp,err);assert err<1e-8
  for k,x in enumerate(a):
   C=np.diag(np.r_[a-x,d-I*x]);C[-1,:-1]=C[:-1,-1]=np.sqrt(beta)
   q=np.linalg.solve(C,np.eye(len(a)+1)[:,-1]);err=abs(q[-1]);maxzero=max(maxzero,err);assert err<1e-8
   assert abs(q[k]*np.sqrt(beta[k])-1)<1e-8;zerocount+=1
   sep=min(np.min(abs(np.delete(a,k)-x),initial=np.inf),x)
   h=1e-6*min(sep,1.,beta[k]/(1+abs(d-I*x)+np.sum(np.delete(beta,k)/abs(np.delete(a,k)-x))))
   def chi(hh):return hh/(beta[k]+hh*(d-I*(x+hh)+np.sum(np.delete(beta,k)/(x-np.delete(a,k)+hh))))
   err=abs((chi(h)-chi(-h))/(2*h)*beta[k]-1);maxslope=max(maxslope,err);assert err<.01
   w=np.sqrt(x);R=1+abs(d-I*x)+.2*w+np.sum(np.delete(beta,k)/abs(np.delete(a,k)-x))
   gamma=min(1e-5,1e-4*sep/w,1e-4*beta[k]/(w*R))
   for fac in [1.,.5]:
    g=gamma*fac;s=1j*w;Z=np.diag(np.r_[a-x+g*s,d-I*x+.2*s]);Z[-1,:-1]=Z[:-1,-1]=np.sqrt(beta)
    actual=np.linalg.solve(Z,np.eye(len(a)+1)[:,-1])[-1];pred=1/(d-I*x+.2*s-np.sum(beta/(a-x+g*s)))
    err=abs(actual-pred)/max(abs(pred),1e-30);maxroot=max(maxroot,err);assert err<1e-7
    err=abs(abs(actual)*beta[k]/(g*w)-1);maxdamp=max(maxdamp,err);assert err<.001;dampcount+=1
 print(name,len(a),'min beta',min(beta),'zero ratio',np.sqrt(a[-1]/a[0]))
print('counts',num,zerocount,dampcount,'errors',maxresp,maxzero,maxslope,maxdamp,maxroot)
a=9.;beta=12.;d=2.;gamma=.04
for I in [.1,1.,10.]:
 for eta in [0.,.2,1.]:
  roots=np.roots([1,gamma,a]);s=roots[0];f=s*s+gamma*s+a
  chi=f/((I*s*s+eta*s+d)*f-beta);assert abs(chi)<1e-12
print('triangle damped zeros',roots)
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite response identities, independent manager audit pending. No new fundamental discovery, no decisive broad falsification, no routine user notification. The new distinction is that collocated zeros can be protected and measurable although distinct bright pole ratios cannot. Their material dependence, arbitrarily weak visibility and generic random controls prevent an arithmetic inference. RESUME HERE: manager should audit this result. Do not repeat finite graph inertia sweeps. If no different manager assignment, seek a derived multiport observable that separates intrinsic clamped spectrum from coordinate-selected transfer zeros, and determine whether any invariant survives independent perturbations of all local masses and couplings, rather than merely the selected port inertia. No claim of a universal physical law.
