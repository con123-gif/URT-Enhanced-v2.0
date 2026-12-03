# PCE33 — adaptive elastic bond: complete small-signal spectrum and material-dependent avoided crossing
2026-12-03, Cone Energy lane. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model; P1/G1 OPEN. Manager handoff BOARD blob 82f66b32495f7339a4de0eb28050b787182e84eb (M34); AGENTS 8db0201d, continuity 61459cfd, CONE_ENERGY 66f5f61a, PCE32 dc57e8a680e35c13a9e98e112796cdf6441b25e5 read. Directory listing inspected. Prior main record and PCE30/31 conversation reports establish previous clamped bipartite octave and nesting obstruction; this is a different, fully reciprocal adaptive hopping model at its independently derived equilibrium, not another gap sweep. Prior separate files and original historical conversations not exhaustively reviewed; no literature-priority claim. No old Cathedral gates, queue, registry, workflows, board or schedules changed.

## Manager overlap audit: PCE10 source recovered
Exact original source CONE_ENERGY_PCE10_SHARED_RECOIL_2026-12-02.md blob eb0578d6dd70fa997ef07badbd49a7ee0cece7ef. It proves finite positive-energy massless messengers between two freely recoiling mirrors share one asymptotic log period Lambda=2(yR*-yL*), with individual positive limits t_j exp(-Lambda j), e_j exp(+Lambda j), and preparation-dependent phases at fixed total null momenta. Reported 73 executed runs, max null-momentum residual 6.67e-16 and cycle log discrepancy 4.76e-14. This source already establishes multipacket event-product convergence, so M34's corresponding supported-left/free-right result is a distinct boundary control, not a new general multipacket discovery. Fixed support transfers momentum without work; M34 cannot use PCE10's global momentum conservation. PCE10's summable-error proof is structurally analogous to M34. No replay of recoil experiment this run (manager explicitly requested provenance audit only).

## Independent model and exact complete spectrum
Use PCE32 Hamiltonian H=sum_e[p_e²/(2I_e)+k_e x_e²/2-2g_e x_e Re(a_i* a_j)] at fixed action N=sum |a|², positive independent g,k,I, zero bare hopping and elastic rest displacement, simple triangle-free graph. Same canonical units: time action/energy, g energy per occupation per displacement, k energy/displacement², I energy*time²/displacement². In these units rates below are angular frequencies. w_e=g_e²/k_e. Let edge *=uv uniquely maximize w, J=w* N. The exact ground state from PCE32 is a_u=a_v=sqrt(N/2)=r0, others zero, x*=g* N/k*, other x=0, p=0, uniform phase rotation with chemical rate -J. Work in the frame removing that rotation, i adot=J a - sum_j g_ij x_ij a_j. Positive N and H are conserved; no drive or slow mechanical assumption. Choose positive relative sign without loss for this local spectrum (site sign changes accompanied by bond displacement signs).

Linearize about this exact minimum, fixing N to first order and removing global phase. In the full unreduced Jacobian the symmetric dimer coordinate has a U(1) zero pair (generically a Jordan block because phase rate changes with N). Its real part corresponds to norm variation; on fixed norm it is absent. The antisymmetric dimer wave coordinate has frequency 2J, independent of mechanical inertias; the central bond spring has frequency sqrt(k*/I*) and does not couple at first order to antisymmetric wave. Explanation: delta Re(a_u* a_v)=r0 Re(delta a_u+delta a_v), hence vanishes for fixed-norm variations; the central bond displacement perturbation drives only the symmetric phase. A site outside the dimer with no adjacent edge to it has free wave frequency J. An edge between two unoccupied sites has free mechanical frequency sqrt(k_e/I_e). Those modes decouple at first order because all corresponding base amplitudes or displacements vanish.

Every adjacent outside site j is linked to AT MOST one dimer endpoint, by triangle exclusion. This makes its two real wave quadratures and associated mechanical bond an independent four-dimensional block even when multiple such sites share the same occupied endpoint. Perturbed backreaction to occupied sites through this bond is quadratic (both factors zero at base). With z=Re(delta a_j), y=Im(delta a_j), x=delta x_e, p=delta p_e, equations are
 zdot=J y, ydot=-J z+g_e r0 x, xdot=p/I_e, pdot=2g_e r0 z-k_e x.
Thus after mass normalization the squared-frequency matrix is
 D_e=[[J²,-J sqrt(B_e R_e)],[-J sqrt(B_e R_e),B_e]],
 B_e=k_e/I_e, R_e=w_e/w*.
For instance choose z times sqrt(2/J) and x times sqrt(I_e) as the coordinates. The off-diagonal square is 2Jg_e²r0²/I_e=J² B_e R_e. Positivity follows from det D_e=J² B_e(1-R_e)>0 and trace positive. Exact squared frequencies:
 lambda±=(J²+B_e ± sqrt((J²-B_e)²+4J²B_e R_e))/2.
This lists the entire reduced spectrum: one dimer mode, two per adjacent outer site, one per nonadjacent outer site, and one per edge not associated with an adjacent outer site. Count n-1+m positive frequencies. No universal claims about the full nonlinear phase space.

## Exact exclusion of further inertia-protected ratios and a falsifiable soft mode
With independent positive inertias and 0<R_e<1, each hybrid eigenvalue strictly increases with B_e (equivalently decreases with inertia), since implicit differentiation gives (lambda-J²(1-R_e))/(2lambda-J²-B_e), positive for either branch: lambda-<J²(1-R_e)<lambda+ follows by evaluating the characteristic polynomial there. No free mechanical frequency is invariant either. Distinct blocks have independently variable inertias; ratios between modes in distinct blocks cannot be constant on an open independent-inertia set if one mode moves. Within a hybrid block, its ratio omega+/omega- is controlled by trace²/det=(J²+B_e)²/[J² B_e(1-R_e)], not constant on any open interval. The only two possible distinct inertia-independent positive frequencies are J,2J, and the octave is present only if a nonadjacent site exists. Equal-frequency degeneracies within the free J sector are not a new nontrivial ratio. J itself depends on action and the strongest material w*. Thus even autonomous elastic hopping with reciprocal mechanics gives at most one nontrivial invariant linear ratio in this near-ground regime; not an arithmetic hierarchy. The statement assumes all inertias independently variable and is about continuously tracked eigenbranches, not isolated crossings or nonlinear harmonics.

The hybrid ratio has its unique minimum over independent inertia at B_e=J² (AM-GM), with
 min(omega+/omega-)=sqrt[(1+sqrt(R_e))/(1-sqrt(R_e))].
No fitting. This predicts any desired ratio >1 can be produced by changing material contrast, not a selection of phi or other arithmetic constants. For example the apparent silver ratio at R=.5 and phi³ ratio at R=.8 are material coincidences, not autonomous laws. As R_e approaches 1 from below at fixed J,B_e, lambda- ~ [J² B_e/(J²+B_e)](1-R_e), by product and limiting upper root. At equality the exact zero follows algebraically (degenerate ground states possible), and beyond equality the prepared dimer is no longer the global minimum and the same stationary point has a negative squared frequency in that block. The gap closes in square-root material contrast, not a prime-energy convergence threshold. No sweep at or above equality was executed in this run; those are analytical predictions. The near-ground leakage barrier from PCE32 vanishes at the same contrast limit. No claim of asymptotic relaxation, finite-temperature stability or arithmetic statistics.

Physical test: prepare the two-site coherent minimum, calibrate g,k,I,N independently; use a phase-referenced adjacent site's complex amplitude and the mechanical bond displacement as two output ports, excite with a small displacement or impulse. Both hybrid modes have nonzero components at both ports for g>0, so their frequencies are accessible. Vary independent bond inertia at fixed g²/k and verify minimum ratio occurs at sqrt(k/I)=J. Vary contrast separately to test softening coefficient. Independently measure 2J with antisymmetric wave excitation; nonadjacent sites require their own phase-referenced port, so no claim of one-port visibility. Finite loss, drive, bare hopping, elastic cross-coupling and nonlinear spring response are absent and require rederivation. No lab validation. This is a scoped model retirement, not decisive global falsification or established fundamental physical discovery.

## Executed local certificate
OPENBLAS_NUM_THREADS=1 python /tmp/pce33.py, final exit 0. 96 full real-Jacobian eigensystems: 10-site paths, rings, randomized bipartite networks, ordinary power-law weights randomly assigned to bipartite edges, 8 preparations each, 3 common inertia factors .1,1,10 on independently randomized base inertias. No prime or zeta inputs. Centered differences of quadratic RHS recover Jacobian up to roundoff. Initial strict frequency check including the unreduced zero pair failed at 1.03498657e-8 normalized imaginary discrepancy; expected zero Jordan pair is ill-conditioned. Final test separately records the two smallest-magnitude eigenvalues, checks all nonzero signed frequencies and real parts, and checks zero-pair residual separately. Max normalized nonzero frequency discrepancy 4.34479085e-12; real-part discrepancy 7.45931095e-16; zero-pair residual 1.71725210e-8. No numerical proof of exact zeros; analytical symmetry supplies that. 1407 avoided-crossing eigensystems (7 contrasts, 201 B/J² samples exp(-5)..exp(5)); minimum exactly at central grid point in all cases, max relative minimum ratio discrepancy 5.55111512e-14. Min ratios R=.01,.1,.3,.5,.8,.95,.999 respectively 1.10554160,1.38742589,1.84988228,2.41421356,4.23606798,8.83103490,63.22973786. 18 three-site nonlinear trajectories (3 contrasts, 3 independent adjacent inertias, 2 amplitudes), time 0..20, 101 samples, independently compared to exact reduced linear matrix exponential. Max normalized response error 1.91677654e-5, sampled energy drift 1.99840144e-15, norm drift 1.66533454e-15; halving initial displacement reduced normalized response error by factor <=.25190656 across matched runs. Finite simulations near prepared ground only, no rigorous time-discretization enclosure, no CI or lab validation. Investigator chose profiles, graph sizes, scan and tolerances without fitting.

Reproduction code (final executed):
~~~python
import numpy as np
from scipy.linalg import eigvals
from scipy.integrate import solve_ivp
rng=np.random.default_rng(20261203)
def graph(kind,n=10):
 if kind=='path': return np.array([(i,i+1) for i in range(n-1)])
 if kind=='ring': return np.array([(i,(i+1)%n) for i in range(n)])
 es={(i,i+n//2) for i in range(n//2)}|{(i,(i+1)%(n//2)+n//2) for i in range(n//2)}
 es|={(i,j) for i in range(n//2) for j in range(n//2,n) if rng.random()<.35}
 return np.array(sorted(es))
def model(edges,w,k,I,N,n):
 u,v=edges.T;m=len(w);g=np.sqrt(w*k);j=np.argmax(w);a0=np.zeros(n);a0[[u[j],v[j]]]=np.sqrt(N/2);J=w[j]*N;x0=2*g*a0[u]*a0[v]/k
 def rhs(t,y):
  a=y[:n]+1j*y[n:2*n];x=y[2*n:2*n+m];p=y[2*n+m:];z=-1j*J*a
  h=np.zeros(n,complex);np.add.at(h,u,g*x*a[v]);np.add.at(h,v,g*x*a[u]);z+=1j*h
  return np.r_[z.real,z.imag,p/I,2*g*np.real(a[u].conj()*a[v])-k*x]
 y0=np.r_[a0,np.zeros(n),x0,np.zeros(m)]
 assert np.max(abs(rhs(0,y0)))<2e-12
 eps=1e-5;A=np.column_stack([(rhs(0,y0+eps*d)-rhs(0,y0-eps*d))/(2*eps) for d in np.eye(len(y0))]);ev=eigvals(A)
 pred=[0.,0.,2*J]; used=set();outer=set()
 for i,(s,t) in enumerate(edges):
  if i==j: continue
  if a0[s]>0 or a0[t]>0:
   o=t if a0[s]>0 else s;assert o not in outer;outer.add(o);used.add(i)
   B=k[i]/I[i];D=np.array([[J*J,-J*np.sqrt(B*w[i]/w[j])],[-J*np.sqrt(B*w[i]/w[j]),B]])
   pred.extend(np.sqrt(np.linalg.eigvalsh(D)))
 for i in range(n):
  if a0[i]==0 and i not in outer:pred.append(J)
 for i in range(m):
  if i not in used:pred.append(np.sqrt(k[i]/I[i]))
 pp=np.sort(np.r_[0.,0.,np.array(pred[2:]),-np.array(pred[2:])]);assert len(pp)==len(ev)
 idx=np.argsort(abs(ev));zero=np.max(abs(ev[idx[:2]]))/max(1,np.max(abs(pp)));ev=ev[idx[2:]];pp=pp[pp!=0];err=np.max(abs(np.sort(ev.imag)-pp))/max(1,np.max(abs(pp)));real=np.max(abs(ev.real))/max(1,np.max(abs(pp)))
 assert err<1e-10 and real<1e-10 and zero<1e-6,(err,real,zero)
 return err,real,zero
out=[]
for kind in ['path','ring','random','power']:
 for rep in range(8):
  n=10;ed=graph(kind,n);m=len(ed);w=rng.uniform(.1,.95,m) if kind!='power' else rng.permutation((1+np.arange(m))**(-.8));w[np.argmax(w)]=1
  k=np.exp(rng.uniform(-1,1,m));I0=np.exp(rng.uniform(-1,1,m));N=rng.uniform(.3,2)
  for fac in [.1,1,10]:out.append(model(ed,w,k,I0*fac,N,n))
print('full eigensystems',len(out),'max relative frequency, growth and zero-pair error',np.max(out,axis=0))
err=[]
for r in [.01,.1,.3,.5,.8,.95,.999]:
 B=np.exp(np.linspace(-5,5,201));D=np.array([[[1,-np.sqrt(b*r)],[-np.sqrt(b*r),b]] for b in B]);v=np.linalg.eigvalsh(D);R=np.sqrt(v[:,1]/v[:,0]);target=np.sqrt((1+np.sqrt(r))/(1-np.sqrt(r)));assert np.argmin(R)==100
 err.append(abs(R.min()/target-1));print('relative elastic weight',r,'min ratio',R.min())
print('crossing checks',7*201,'max ratio error',max(err))
from scipy.linalg import expm
res=[]
for r in [.1,.5,.9]:
 for I in [.25,1,4]:
  for eps in [1e-3,5e-4]:
   def rhs(t,y):
    a=y[:3]+1j*y[3:6];x=y[6:8];p=y[8:];g=np.sqrt(r);h=np.array([x[0]*a[1],x[0]*a[0]+g*x[1]*a[2],g*x[1]*a[1]]);z=1j*(h-a)
    return np.r_[z.real,z.imag,p/np.array([1,I]),[2*np.real(a[0].conj()*a[1])-x[0],2*g*np.real(a[1].conj()*a[2])-x[1]]]
   y0=np.r_[1/np.sqrt(2),1/np.sqrt(2),np.zeros(4),1.,0.,0.,0.];y=y0.copy();y[7]=eps
   t=np.linspace(0,20,101);sol=solve_ivp(rhs,[0,20],y,t_eval=t,method='DOP853',rtol=1e-11,atol=1e-13);assert sol.success
   c=np.sqrt(r/2);A=np.array([[0,1,0,0],[-1,0,c,0],[0,0,0,1/I],[2*c,0,-1,0]])
   lin=np.array([expm(A*tt)@np.array([0,0,eps,0]) for tt in t]).T;obs=sol.y[[2,5,7,9]];e=np.max(abs(obs-lin))/eps
   a=sol.y[:3]+1j*sol.y[3:6];x=sol.y[6:8];p=sol.y[8:];H=.5*(np.sum(x*x,axis=0)+p[0]**2+p[1]**2/I)-2*(x[0]*np.real(a[0].conj()*a[1])+np.sqrt(r)*x[1]*np.real(a[1].conj()*a[2]));h=max(abs(H-H[0]));ne=max(abs(np.sum(abs(a)**2,axis=0)-1));assert e<.001 and max(h,ne)<1e-9
   res.append((e,h,ne))
print('nonlinear trajectories',len(res),'max normalized response,energy,norm errors',np.max(res,axis=0),'max half amplitude error ratio',max(res[i+1][0]/res[i][0] for i in range(0,len(res),2)))
~~~

RESUME HERE: manager audit PCE33 block decomposition and independent-inertia ratio obstruction; manager M34 should cite recovered PCE10 blob. Retire zero-rest elastic hopping near-ground linear spectrum as arithmetic hierarchy generator. Do not repeat stationary spectra of this model. If board gives no distinct assignment, the PCE32 bare-hopping perturbation suggestion is only worthwhile if it produces a new discriminating transport observable rather than another localization bound; otherwise seek a genuinely distinct symmetry or continuum mechanism in coordination with manager. No notification warranted, no fundamental-law promotion.
