# PCE66 — signed gauge-mode instability at fixed local wave action
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact linear finite-model result; P1/G1 OPEN. Manager audit requested. PCE65 parent 4f9c6cdeba768b7e9bd7d0f6ac74c3aec2c125e0 (read exact patch; total-action activation bound). PCE64 internal branch tangent source 0f97431a4455b10db20990e49a4b78bccf4571ce (via previous record). CONE_ENERGY.md 66f5f61a stationary ground-state signed Hessian/product rule (read tail); this is a different excited-state geometry with exact uniform local action, no exponential dilution. AGENTS a45bff80, BOARD 35125ca1 (M70 tail, native gauge conjugate response assignment), state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cf; state/log only partial. Unrelated Cathedral CI summary 643f236a, PASS at 16:43 UTC for d90d327, not replay of this certificate. Earlier conversation summaries available, complete historical records not reconciled. Preserve all previous archives, workflows, queues and gates.

## Model and theorem
To remove depth dilution and match action exactly per site, use two identical reciprocal wave networks on any finite connected weighted undirected base graph, joined by independently movable phase-coupled rungs. Let L be its positive weighted graph Laplacian, g>0 common rung hopping frequency, I>0 common rotor inertia. Diagonal site energies are chosen to implement the Laplacian (this is an explicit change from the zero-onsite tree, not a claim about PCE65's exact model). In units hbar=1, H=u*Lu+v*Lv-2g sum Re(conj(u_j) exp(i theta_j) v_j)+sum p_j²/(2I); A=sum(|u|²+|v|²) conserved. Native equations in rotating frame lambda=-g:
u'=i(-Lu+g exp(i theta)v+g u), v'=i(-Lv+g exp(-i theta)u+g v),
theta'=p/I, p'=-2g Im(conj(u) exp(i theta)v).
These are autonomous conservative equations with no arithmetic inputs. The uniform excited antisymmetric standing wave u=a 1, v=-a 1, theta=p=0 is exact with local action a² on each wave site. a>0. For Lw=ell w, ||w||=1, a symmetric perturbation delta u=delta v=(x+i y)w, delta theta=q w, delta p=P w forms an invariant linear block:
x'=-D y+g a q, y'=D x, q'=P/I, P'=-4g a y+2g a² q, D=2g-ell.
The orthogonal antisymmetric wave perturbations are free linear wave modes, not coupled to q,P at first order. This follows by expanding the phase factors and summing/differencing the two rail equations. The quadratic rotating-frame energy coefficient for the symmetric block is
Q=-2D(x²+y²)+4g a y q-g a² q²+P²/(2I).
It is exactly conserved by the displayed tangent equations (differentiate and cancel). It is generally indefinite: positivity of the total wave action or conservation of signed energy does not ensure neutral modes. Negative bare rotor stiffness alone likewise does not establish instability because dynamical backreaction can stabilize it.

Set k=2g a²/I (units frequency²). The characteristic polynomial is
s^4+(D²-k)s²+k D ell=0.
Derive by eliminating x and y or taking determinant; the polynomial also holds at D=0. For ell>2g the constant term is negative, hence a strictly positive squared exponent and an imaginary pair for every a>0. At ell=2g there is a positive real exponent sqrt(k). For 0<ell<2g, the two roots s² have negative real value and are both real precisely in the non-growing region k<=k_-(ell), where
k_-(ell)=(2g-ell)(sqrt(2g)-sqrt(ell))².
Indeed the discriminant in s² is (D²-k)²-4kD ell, with zeros k_±=D(sqrt(2g) ± sqrt(ell))²; k_-<D²<k_+. Below k_- both roots negative; between the roots they are complex conjugate and s contains a growing quartet; above k_+ both roots positive. At either equality degeneracy can give Jordan growth, so this is a statement about positive real exponents only, not bounded stability at threshold. ell=0 gives s²(s²+4g²-k); zero modes need a separate gauge treatment and may be secular. No claim of nonlinear stability from the tangent result.

The independent, physically measurable lower-side instability boundary has an exact small-density asymptote. For delta=2g-ell>0,
k_-=delta³/(sqrt(2g)+sqrt(2g-delta))² ~ delta³/(8g).
It increases strictly with delta in (0,2g), so for 0<k<4g² the unstable band on the lower side has width delta_c ~ (8g k)^(1/3) = (16g² a²/I)^(1/3). A finite graph only samples this band at its measured ell values. This is a density-to-bandwidth law with physical units, no fitted parameters, no branching or prime frequencies required. It is not the RH half-plane or a log-spectrum generator. Any identification of the instability boundary with arithmetic neutrality needs a distinct physical mechanism selecting ell and g; tuning g independently shifts it.

## Executed certificate and controls
Local container OPENBLAS_NUM_THREADS=1 python /tmp/pce66.py. Six base geometries: degree-four ring (nearest and second-neighbor), periodic square grid, random four-regular graph (matched weighted off-diagonal budget 1 at every site for those three); ordinary path and binary tree with max budget 1 but smaller boundary budgets; inverse-square ring with weighted budget 1. Onsite terms compensate local row sums in all cases. Same g=.55, I=1, local a² in {1e-6,1e-4,.01,.1}; n=16,36,64,144 rungs. Investigator-selected material values, no arithmetic input. 96 spectra, 6240 individual 4x4 blocks; finite differences of native vector field and physical rotating-frame energy on 288 directions. Checked polynomial eigenvalues and exact exponent-threshold classification away from numerical equality. Native nonlinear evolutions n=16,36, a²=.01, selected most unstable mode and a nonuniform neutral-exponent control mode per geometry; small preparation 1e-6, 101 samples, DOP853. Unstable time min(20,3/rate), neutral controls time 8. Compared whole trajectory perturbation against independent tangent integration, not fitted growth rate. All final assertions passed. Maximum errors: Jacobian abs 4.29055e-10, polynomial eigenvalue set distance 4.13048e-9, quadratic energy coefficient abs 5.66441e-7, relative native perturbation discrepancy 2.80678e-4; native absolute energy/action drift 2.77556e-16/2.22045e-16. 24 native runs.

Initial attempt with 20-time-unit neutral-mode control failed for grid4 n=16 (relative full-state tangent discrepancy .0155961 vs .002 tolerance); final design shortened neutral controls to 8. This limits the claim to short-time tangent response in an otherwise potentially unstable system; no attribution of the discrepancy solely to roundoff or nonlinear mixing was verified. No assertion of long-term neutral-mode protection.

Selected n=144 rows, columns geometry, local action, number positive-growth symmetric blocks, number of these below ell=2g, maximum Re(s):
ring4 1e-6 78 2 .00850079; .01 105 29 .20226405
grid4 1e-6 57 0 .00395513; .01 95 38 .20006827
random4 1e-6 65 1 .00795751; .01 93 29 .20225659
path 1e-6 68 1 .00849852; .01 83 16 .20226361
power 1e-6 75 0 .00812637; .01 101 26 .20225069
tree 1e-6 47 0 .00603576; .01 51 4 .20224290.
All cases have fixed local wave action by construction; no universal geometrical count or exponential slowdown appears in the tangent classification. Similar peak rates at .01 are finite observations, not proof of geometry independence. Counts are multiplicity counts of growing blocks, not numbers of activated rotors. No comparison of nonlinear saturation, no statistical ensembles of random graphs, no zeta or log-frequency fit, no continuum or lab test. No fundamental discovery or broad decisive falsification; no user-facing notification requested.

## Falsifiable physical prediction
Calibrate two identical reciprocal resonator networks, the rung coupling and moment of inertia; independently measure the base Laplacian spectrum with rotors decoupled and then prepare the uniform antisymmetric wave at controlled local action. Perturb one mode at a time and measure phase-resolved rung torque and complex wave sidebands, checking the full signed tangent matrix and the critical action I k_-(ell)/(2g). In a dense tunable base spectrum the lower-side instability bandwidth scales as (16g² a²/I)^(1/3). Compare same-budget ring, grid and random regular topology and the inverse-square variant; tune g independently and check that the spectral crossing shifts to 2g. A stationary passive spectrum, fixed local action and matched inertia distinguish the prediction from depth dilution. External dissipation, unequal rails, unequal I or g, calibration noise, saturation and implementation feasibility are not addressed. The excited state is deliberately prepared; no spontaneous prime selection asserted.

## Reproduction (executed)
~~~python
import numpy as np
import networkx as nx
from scipy.linalg import eigh, eig, eigvals
from scipy.integrate import solve_ivp
rng=np.random.default_rng(661204)
g=.55; I=1.; max_jac=max_poly=max_energy=max_action=max_growth=max_q=0.; blocks=0; rows=[]; dyn=[]
def model(n,kind):
 if kind=='ring4': G=nx.watts_strogatz_graph(n,4,0); W=nx.to_numpy_array(G)/4
 elif kind=='grid4':
  q=int(np.sqrt(n)); assert q*q==n; W=nx.to_numpy_array(nx.grid_2d_graph(q,q,periodic=True))/4
 elif kind=='random4': W=nx.to_numpy_array(nx.random_regular_graph(4,n,seed=661204+n))/4
 elif kind=='path': W=nx.to_numpy_array(nx.path_graph(n))/2
 elif kind=='power':
  j=np.arange(n); dist=abs(j[:,None]-j); dist=np.minimum(dist,n-dist); W=np.zeros((n,n)); mask=dist>0; W[mask]=dist[mask].astype(float)**-2; W/=W.sum(axis=1).max()
 elif kind=='tree':
  G=nx.Graph(); G.add_nodes_from(range(n));G.add_edges_from(((j-1)//2,j) for j in range(1,n)); W=nx.to_numpy_array(G)/3
 L=np.diag(W.sum(axis=1))-W
 return L

def block(ell,a):
 D=2*g-ell; k=2*g*a*a/I
 B=np.array([[0,-D,g*a,0],[D,0,0,0],[0,0,0,1/I],[0,-4*g*a,2*g*a*a,0]])
 roots=np.roots([1,0,D*D-k,0,k*D*ell]);return B,roots

def rhs(L,a,z):
 n=len(L);u=z[:n];v=z[n:2*n];th=z[2*n:3*n].real;p=z[3*n:].real;e=g*np.exp(1j*th)
 return np.r_[1j*(-L@u+e*v+g*u),1j*(-L@v+e.conj()*u+g*v),p/I,-2*np.imag(u.conj()*e*v)]

def energy(L,z):
 n=len(L);u=z[:n];v=z[n:2*n];th=z[2*n:3*n].real;p=z[3*n:].real
 return (np.vdot(u,L@u)+np.vdot(v,L@v)).real-2*g*np.sum(np.real(u.conj()*np.exp(1j*th)*v))+np.sum(p*p)/(2*I)

def lift(w,c):
 x,y,t,p=c;return np.r_[(x+1j*y)*w,(x+1j*y)*w,t*w,p*w]
for n in [16,36,64,144]:
 for kind in ['ring4','grid4','random4','path','power','tree']:
  L=model(n,kind); ell,V=eigh(L); assert np.max(abs(L@np.ones(n)))<1e-12
  for density in [1e-6,1e-4,.01,.1]:
   a=np.sqrt(density); k=2*g*density/I; z0=np.r_[np.full(n,a),np.full(n,-a),np.zeros(2*n)].astype(complex); assert np.max(abs(rhs(L,a,z0)))<1e-12
   growth=[]; count=0; near=0
   for j,l in enumerate(ell):
    D=2*g-l; B,roots=block(l,a); ev=eigvals(B); er=max(max(min(abs(z-roots)) for z in ev),max(min(abs(z-ev)) for z in roots));max_poly=max(max_poly,er); assert er<2e-6
    if abs(l)<1e-10:l=0.
    threshold=(2*g-l)*(np.sqrt(2*g)-np.sqrt(l))**2 if l<2*g else 0.
    predicted=k>threshold+1e-10 if l<2*g else True
    measured=max(ev.real)>1e-7
    if abs(k-threshold)>1e-9: assert measured==predicted,(kind,n,l,k,threshold,ev)
    count+=measured; near+=l<2*g and measured; growth.append(max(ev.real));blocks+=1
    if j in [0,n//2,n-1]:
     w=V[:,j];c=rng.normal(size=4);d=lift(w,c);h=1e-5;fd=(rhs(L,a,z0+h*d)-rhs(L,a,z0-h*d))/(2*h);pred=lift(w,B@c);err=np.max(abs(fd-pred));max_jac=max(max_jac,err);assert err<2e-8
     x,y,t,p=c;Q=-2*D*(x*x+y*y)+4*g*a*y*t-g*a*a*t*t+p*p/(2*I)
     aug=lambda z:energy(L,z)-g*np.sum(abs(z[:2*n])**2)
     hh=3e-4;fdq=(aug(z0+hh*d)+aug(z0-hh*d)-2*aug(z0))/(2*hh**2);errq=abs(fdq-Q);max_q=max(max_q,errq);assert errq<2e-5,(fdq,Q)
   rows.append((n,kind,density,count,near,float(max(growth))))
  if n in [16,36]:
   density=.01;a=np.sqrt(density);z0=np.r_[np.full(n,a),np.full(n,-a),np.zeros(2*n)].astype(complex)
   modes=[]
   for j,l in enumerate(ell):
    B,_=block(l,a);ev,U=eig(B);ix=np.argmax(ev.real);modes.append((max(ev.real),j,ev[ix],U[:,ix],B))
   chosen=[max(modes,key=lambda x:x[0])]; stable=[m for m in modes if m[0]<1e-9 and m[1]>0 and abs(m[2].imag)>1e-6];
   if stable:chosen.append(stable[0])
   for rate,j,e,c,B in chosen:
    w=V[:,j];v=c.real;v/=np.linalg.norm(v);eps=1e-6;T=min(8,3/max(rate,1e-12)) if rate<1e-9 else min(20,3/rate);ts=np.linspace(0,T,101)
    sol=solve_ivp(lambda t,z:rhs(L,a,z),[0,T],z0+eps*lift(w,v),t_eval=ts,rtol=2e-11,atol=1e-13,method='DOP853');assert sol.success
    lin=solve_ivp(lambda t,z:B@z,[0,T],v,t_eval=ts,rtol=2e-11,atol=1e-13,method='DOP853');assert lin.success
    delta=sol.y-z0[:,None];pred=np.column_stack([lift(w,lin.y[:,i]) for i in range(len(ts))]);err=np.linalg.norm(delta-eps*pred)/np.linalg.norm(eps*pred);max_growth=max(max_growth,err);assert err<.002,(kind,n,err)
    H=np.array([energy(L,z) for z in sol.y.T]);N=np.sum(abs(sol.y[:2*n])**2,axis=0);he=max(abs(H-H[0]));ne=max(abs(N-N[0]));max_energy=max(max_energy,he);max_action=max(max_action,ne);assert he<1e-8 and ne<1e-8
    dyn.append((n,kind,j,float(ell[j]),float(rate),float(err)))
for row in rows:
 if row[0]==144:print(row)
print('blocks',blocks,'spectra',len(rows),'native',len(dyn),'max jac/poly/Q/native/energy/action',max_jac,max_poly,max_q,max_growth,max_energy,max_action)
print('native examples',dyn[:8])
~~~

RESUME HERE: audit the signed tangent block and threshold, in particular the distinction between a growing quartet and a purely exponential pair. Next concrete step: determine whether the native nonlinear resonant mode selection in the cube-root band generates a distinct measurable spectrum not already determined by the passive graph Laplacian. Compare matched local action and initial broadband noise across the same regular graphs, including density quench, and separately measure torque and wave action transfer. Do not claim arithmetic emergence from the instability threshold. No CI replay claimed. Prior research preserved.