# PCE72 — shortest-path torque onset and receiver-dark transport

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (finite model theorem and executed local certificate); P1/G1 OPEN. Manager audit requested through this owned note, not direct dispatch. No arithmetic-specific discovery notification. Preflight root AGENTS a45bff80; old state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (beginnings); old CI PASS 3995ae5 at 22:32 UTC, not a verdict on this work. BOARD M76 fcf94893 tail read, explicit handoff conjugate torque/angular current; CONE_ENERGY main Hessian tail read; PCE71 native equations and causal extension recovered from commit 80fcd5661ef1da1202f700e5a5d75e0c9de8c30b and branch file b966c9c4. Current conversation reports PCE61–71, but not all historical transcripts/auxiliary records retrieved. No literature novelty claim. No old queue, gate, registry, schedule or workflow edits.

## Exact finite nonlinear onset

Use PCE71 Hamiltonian H=psi* M(q) psi+sum p_j²/(2I), M=L⊗Id₂+direct sum h_j, L=D-W, D_j=sum_k W_jk, W symmetric nonnegative with no self edges, h_j=g[[-cos q_j,i sin q_j],[-i sin q_j,cos q_j]]. Native equations i psi_dot=M psi, q_dot=p/I, p_dot_j=-psi_j* h'_j psi_j. Norm A conserved, energy conserved, hbar=1. All g,I positive. Prepare localized wave psi_j(0)=sqrt(A) u δ_js, unit spin u. Arbitrary finite initial rotor coordinates and momenta. For connected j != s let d be the shortest graph distance to s, c_j=(W^d)_{js}/d!>0. Remove local onsite blocks in time-dependent unitary frames. The transformed hopping block norm is W_jk; its initial value is -W_jk Id₂. Along any native trajectory the Dyson expansion is convergent and no term with fewer than d hops can connect s to j. At order d, each shortest path contributes the same complex phase i^d times its real positive hopping product, and onsite frame rotations are Id+O(t). Thus

 psi_j(t)=sqrt(A) i^d c_j t^d u+O(t^(d+1)),
 A_j(t)=A c_j² t^(2d)+O(t^(2d+1)),
 p_j(t)-p_j(0)=-A c_j² [u* h'_j(q_j(0)) u] t^(2d+1)/(2d+1)+O(t^(2d+2)).

No linearization of rotor motion or weak wave assumption. Remainder is for fixed finite system, not uniform in depth or distance. General hbar inserts hbar^(-d) in c_j if W is energy, and torque remains -∂H/∂q. q dimensionless, p action, I energy*time². The wave norm is an occupation in that convention. Signed coefficient can vanish or reverse; integrated torque is local angular impulse, not a claim of total mechanical angular momentum conservation.

All-time comparison from the same Dyson series and ||h'_j||=g:
 ||psi_j(t)|| <= sqrt(A) [exp(tW)]_{js},
 |p_j(t)-p_j(0)| <= g A integral_0^t min(1,[exp(vW)]_{js}²) dv.
This is valid with arbitrary native feedback, not just frozen q. Local energy partition in PCE71 cannot accelerate this physical rotor observable. For bounded weighted degree Dmax, exp(tW)_{js} <= exp(Dmax*t)(Dmax*t)^d/d!. Not a strict relativistic light cone. Dense power-law W has d=1 at every other site; with W_js=C r^(-a), the earliest signed torque coefficient scales as r^(-2a), not r^(-a). For nonzero f_j=|u*h'_j u| and threshold ε→0 at fixed graph/receiver, first crossing |Δp|=ε occurs at t_ε ~ [(2d+1)ε/(A f_j c_j²)]^(1/(2d+1)). For dense power-law this gives r^(2a/3) times ε^(1/3) with fixed C,f_j, but only in the short-time limit; no uniform large-r inference at fixed ε. For nearest-neighbor ring d=r below half circumference, c_j=J^r/r!. Equal unsigned occupation does not fix signed response.

Exact receiver-dark control: q_j=p_j=0 everywhere and u=(1,0). Then c rail identically zero, b evolves with L-gId, and rotor momenta remain zero for all time. Wave arrival alone is insufficient for torque; the prepared q=π/2 control with identical initial action and coupling gives nonzero leading response -g A c_j²/(2d+1). Dark and active preparations do not match initial total energy. This rejects identifying local torque onset with a universal logarithmic or arithmetic clock in this model. It does not exclude a different physical receiver or physical interpretation of RH.

## Executed local numerical certificate

Python NumPy/SciPy/networkx, OPENBLAS_NUM_THREADS=1. N=36, g=A=1, t∈[0,4], ring and periodic 6×6 grid normalized weighted degree 1, seeded random weighted 4-regular graph mean weighted degree 1, dense ring inverse-distance exponents 1,2,3 normalized degree 1. Initial b source only, c=0, p=0; q=π/2 active, q=0 dark. Two inertias .2 and 2, two tolerances for active, one dark run per graph: 30 full native integrations. No failed assertions. Max absolute energy or norm drift 2.471467475118061e-12; max coarse/fine observable discrepancy 2.1527224447481785e-13. Max apparent majorant excess 1.1648094721582457e-19 (roundoff; nonnegative exp series truncated at 60 and squared, tail for Dmax*t<5 negligible relative to 1e-10 check). Not a validated enclosure. Dark runs had exactly zero computed momenta. Early ratio -p/(c_j² t^(2d+1)/(2d+1)) at t=.05 ranges .99534109 to 1.00124605; measured log2 slope between .05 and .1 agrees with 2d+1 to within .0185 for sparse graphs and .0143 for dense. Sparse graph distances 1–4 give slopes near 3,5,7,9; all dense separations give slope near 3. Parameters and times investigator-selected without fitting; seed 721204.

First sampled |p|≥1e-5 at I=.2 (time grid .01 plus .025, no interpolation): ring d1–4 [.05,.33,1.01,1.40]; grid [.08,.66,1.28,1.61]; random [.08,.59,1.25,2.92]. Dense r=[1,2,4,8,12]: exponent1 [.12,.19,.30,.51,1.27]; exponent2 [.07,.18,.47,1.54,2.19]; exponent3 [.06,.23,1.33,not reached,not reached]. At I=2: ring/grid same rounded crossings; random [.08,.59,1.24,2.82]; dense1 [.12,.19,.30,.51,1.15], dense2 [.07,.18,.47,1.40,2.04], dense3 [.06,.23,1.25,not reached,not reached]. Finite horizon and threshold censoring; not a scaling fit. One random realization, no ensemble inference. No direct arithmetic input or prime statistics generated. 

Physical prediction: launch a calibrated localized pulse in coupled two-mode resonators with torque-sensitive local rotors; independently measure hopping and source action, change receiver orientation and measure onset of angular impulse and local wave action separately. For a finite-range graph compare shortest-path hopping product and t^(2d+1); for controlled direct long-range hopping compare cubic onset coefficient proportional to squared direct coupling. Reverse receiver orientation to reverse initial torque. Test dark preparation to distinguish no torque from no wave. Finite instrument sensitivity, nonlocal parasitic coupling, damping, pre-existing wave background, different rotor dynamics or breakdown of two-mode approximation alter this prediction; no claim of laboratory verification. Do not interpret time reparameterization as native physics.

## Exact replay (executed locally)

~~~python
import numpy as np, networkx as nx
from scipy.integrate import solve_ivp
from scipy.sparse.csgraph import shortest_path
from math import factorial
N=36; g=1.; idx=np.arange(N); rng=np.random.default_rng(721204)
def graph(kind):
 if kind=='ring': W=nx.to_numpy_array(nx.cycle_graph(N))/2
 elif kind=='grid': W=nx.to_numpy_array(nx.grid_2d_graph(6,6,periodic=True))/4
 elif kind=='random':
  W=nx.to_numpy_array(nx.random_regular_graph(4,N,seed=721204)); R=rng.uniform(.8,1.2,(N,N));W*=(R+R.T)/2;W/=W.sum(1).mean()
 else:
  r=abs(idx[:,None]-idx); r=np.minimum(r,N-r); W=np.zeros((N,N)); W[r>0]=r[r>0].astype(float)**(-float(kind)); W/=W.sum(1)[0]
 return W

def run(W,I,q0,rtol):
 L=np.diag(W.sum(1))-W; b=np.zeros(N,complex);b[0]=1
 z0=np.r_[b,np.zeros(N),np.full(N,q0),np.zeros(N)]
 def apply(b,c,q):
  return L@b-g*np.cos(q)*b+1j*g*np.sin(q)*c,L@c+g*np.cos(q)*c-1j*g*np.sin(q)*b
 def rhs(t,z):
  b,c,q,p=np.split(z,4);q=q.real;p=p.real; mb,mc=apply(b,c,q)
  return np.r_[-1j*mb,-1j*mc,p/I,g*np.sin(q)*(abs(c)**2-abs(b)**2)-2*g*np.cos(q)*np.imag(c.conj()*b)]
 t=np.unique(np.r_[0,.025,.05,.1,.2,np.linspace(0,4,401)])
 sol=solve_ivp(rhs,(0,4),z0,t_eval=t,method='DOP853',rtol=rtol,atol=rtol*1e-3,max_step=.05);assert sol.success
 b,c,q,p=np.split(sol.y,4);q=q.real;p=p.real; A=abs(b)**2+abs(c)**2
 E=[]
 for j in range(len(t)):
  mb,mc=apply(b[:,j],c[:,j],q[:,j]);E.append((np.vdot(b[:,j],mb)+np.vdot(c[:,j],mc)).real+sum(p[:,j]**2)/(2*I))
 drift=max(np.max(abs(A.sum(0)-1)),np.max(abs(np.array(E)-E[0]))); assert drift<1e-8
 # Nonnegative power series lower approximations to analytic majorants, conservative roundoff tolerance.
 v=np.eye(N)[:,0]; coeff=[v]
 for m in range(1,61): coeff.append(W@coeff[-1]/m)
 coeff=np.array(coeff); wave=coeff.T@(t[None,:]**np.arange(61)[:,None]);
 # integrate square of the series analytically (convolution)
 sq=np.array([np.convolve(coeff[:,j],coeff[:,j]) for j in range(N)]); n=np.arange(1,122)
 imp=g*(sq/n)@(t[None,:]**n[:,None]);
 # For dmax*t <= 5, omitted positive exp-series tails are negligible vs tolerance.
 assert W.sum(1).max()*4<5
 err=max(np.max(np.sqrt(A)-wave),np.max(abs(p)-imp));assert err<1e-10
 return t,A,p,drift,err,coeff

if __name__=='__main__':
 maxdrift=maxbound=maxref=0.; rows=[]
 for kind in ['ring','grid','random','1','2','3']:
  W=graph(kind);dist=shortest_path(W,directed=False,unweighted=True)[0].astype(int)
  sel=[int(np.flatnonzero(dist==d)[0]) for d in range(1,min(4,dist.max())+1)] if kind in ['ring','grid','random'] else [1,2,4,8,12]
  for I in [.2,2.]:
   a=run(W,I,np.pi/2,2e-10);b=run(W,I,np.pi/2,2e-12);t,A,p,drift,err,coeff=b
   maxdrift=max(maxdrift,a[3],drift);maxbound=max(maxbound,a[4],err);ref=max(np.max(abs(a[1]-A)),np.max(abs(a[2]-p)));maxref=max(maxref,ref);assert ref<1e-8
   k=np.flatnonzero(t==.05)[0]; l=np.flatnonzero(t==.1)[0]; rr=[]
   for j in sel:
    d=dist[j]; C=coeff[d,j]; exact=C*C/(2*d+1); ratio=-p[j,k]/(.05**(2*d+1)*exact); slope=np.log(abs(p[j,l]/p[j,k]))/np.log(2)
    assert abs(ratio-1)<.025 and abs(slope-(2*d+1))<.08,(kind,I,j,d,ratio,slope)
    hit=np.flatnonzero(abs(p[j])>=1e-5); arrival=t[hit[0]] if len(hit) else None
    rr.append((j,int(d),round(ratio,8),round(slope,8),arrival))
   rows.append((kind,I,rr));print(kind,I,rr)
  dark=run(W,.2,0.,2e-12);assert np.max(abs(dark[2]))==0.;maxdrift=max(maxdrift,dark[3]);maxbound=max(maxbound,dark[4]);
 print('TOTAL',30,'drift',maxdrift,'majorant excess',maxbound,'ref',maxref)
~~~

RESUME HERE: move beyond generic short-time propagation. Examine autonomous reciprocal energy exchange with receiver geometry/phase not prepared in a bright state: can zero net impulse coexist with repeated energy return, and is the distribution of independently measured return intervals robust under local coupling perturbation? Check latest board and peers before selecting. No repeated threshold fits. Manager audit requested for coefficient proof, sign, dimensional conventions and dark invariant. No RH proof or arithmetic-specific physical evidence.
