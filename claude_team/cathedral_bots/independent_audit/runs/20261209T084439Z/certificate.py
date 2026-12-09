"""
# Independent audit: coherent inverse-capture channel selection (conditional)
20261209T084439Z. Manager handoff, not a gate closure. No RH work.

Source provenance: AGENTS blob a45bff80c17a9ffcfe344ffd61366806e726226d, Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and leading RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd read. All seven requested Dec8 ZIPs materialized, principal report openings inspected. Original NOV7 blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 independently checked with git hash-object. Geometry prefix only; Delta and eta lines excluded. Prior independent_audit commit 25aee11e3ae68d517e6ad24c8465e2476b1d936f read; private search recovered older checkpoint names, not latest ZIPs. Manager 2f36dbc250692b4f7c2cfb36988b9a21436933a2 checkpoint read; it assigns Q4 fixed density to energy lane. Energy_exchange 36418e5f54c7b75400b718a0af9bdf95a4668116 and hidden_selector 2136eccdd276619587cd4ce874fc702e8c159c74 opening read; control law 0b5758a07d094b71e4a88f47f2db896e227269ee summary read. Distinct from control lane's energy aperture: coherent null-space control of dressed output, retaining full internal winding. No synchronous manager reply claimed. Historical full reconciliation/CI outstanding.

## Independent reproduction
Original native face portal T(a,i,j) reconstructed from actual 50-vertex Hodge+bridge matrix, face source and hidden quartet bases. Explicit pair tensor contraction agrees with band Schur product Gram to 4.44e-16. Independently assemble 72-state Q2 axial Fock model at manager's diagnostic resonant volume, without bright compression. P5 fraction of dephased surviving parent population 1.7588480282818767e-7; manager 1.7588480282840755e-7 (comparison only after computation). Thus accept this limited axial numerical result. Not an audit of every manager full-shell result or of actual physical selection.

## New construction and proof
Same conditional external canonical Lorentzian time, 3D continuum dispersion, charge-two particle-only RWA, common stripped cubic/quartic gains. These are model hypotheses, not original dynamics. H = [[M,-D F],[-F*D,Epair+F*F]], D=M^-1/2, with pair shell factor F and contact retained. Positive by square completion; total charge and total momentum fixed; Hermitian at finite cutoff. All eight portal-active bands, all ordered internal clock pairs u,v with u+v=k mod24 included in main control; fixed m=9-only compared. k=18 chosen from twice the lowest clock m, not physical selection. No antiparticles. Inverse capture from energy-normalized incident pair channels, not an asymptotic probability of capture into a stable parent.

For ordered pair squared masses a,b, energies omega_i,omega_j, free pair energy E, native pair Gram W_ij, momentum radial integration of d^3p/[(2pi)^3 2N omega_i omega_j] with delta(E-omega_i-omega_j) gives q(E)/(4pi^2 N E) W_ij, where q(E)^2=[(E^2-a-b)^2-4ab]/(4E^2). Count all ordered bands and clock pairs, no extra identical-pair factor. Apply sharp radial cutoff p<=Lambda; channel threshold sqrt(a)+sqrt(b). J(E) is total on-shell density. S(E)=PV integral J(x)/(E-x) dx - i pi J(E) is retarded self-energy. Adaptive scalar quadrature via subtraction on open channels; no rigorous interval errors. A A*=J, A is square-root factor on coupled channel space. Since F maps incident channel amplitudes to native source, incident source f=A z with ||z||=1. Let y=Fp, h parent response. Stationary outgoing equation:
  (E-M)h + D y = 0,
  S D h + (I-S)y = A z.
This 16x16 system avoids division by E-M even at the bare resonance. B maps z to h. Outgoing channel S-matrix I-2pi i A*(y-Dh) evaluated as operator on z; on dark complement identity. Unitarity follows from imaginary part of <y-Dh,y>=<y-Dh,Az>+<y-Dh,S(y-Dh)>: left real since (E-M)h=-Dy and M,D commute, so optical theorem holds. Numerically checked independently. B3=P3 B and B5=P5 B. If Z orthonormal spans ker B5, maximal P3 response subject to zero P5 is exactly ||B3 Z||^2 (spectral norm squared), attained by leading right singular vector in Z. This is an explicit coherent incident wave preparation using native kernel, not insertion of target population or coupling. For incident amplitude error ||dz||<=epsilon, leakage odds <= [epsilon||B5||/(||B3z||-epsilon||B3||)]^2 when denominator positive. Tests at epsilon=.01 illustrative engineering tolerance, not fitted coefficient. P3 power is squared energy-normalized response, dimensional inverse-energy in adopted units, not probability. Incoherent control is maximally mixed on coupled incident shell only (not all incoming histories).

## Executed findings
Eight cases: m-only versus all24, cutoff 1.01q (avoid exact cutoff endpoint) versus 2q, bare P3 energy vs arithmetic midpoint of native parent masses. Both cutoffs diagnostic, no chosen physical regulator. Rank 8 J and 4-dim B5 kernel in all eight. At all24, cut2q, E=M3, retains .9996874192357228 of unconstrained maximum P3 power, residual P5 1.3983516056161423e-18; incoherent P5 fraction .0006706744166871698; 1% error bound 6.734719260448074e-8 on odds. At midpoint all24, cut2q, retains .9986116367866869; incoherent P5 .08771013151752403; error odds bound 9.424201260154279e-6. Full all-clock continuum has larger incoherent P5 than m-only near resonance. All on-shell solves residual <=4.15e-17; max S unitarity residual 5.99e-15. All assertions passed locally. No measured or frozen target inputs. Full outputs embedded below.

## Scope and next gap
Explicit viable selective coherent preparation, not an autonomous reverse amplitude, irreversible capture, attractor or predicted stationary population. Constructed input depends on E and cutoff; exact nulling does not select a natural incident state. Pole widths, cutoff limit, normalized finite wavepacket, neutral antiparticle and physical gauge/current response not derived. Physical time, gains and charge action remain open. Next repair: test whether actual native source pulse from retarded pair emission followed by charge-conserving scattering produces overlap with these four-dimensional incident null spaces without external phase selection; use finite-bandwidth unit-norm wave packets and integrated time-resolved parent probabilities. Manager independently validate optical theorem and phase-space factors before use. No physical gate promotion. No original files, schedules or RH archives edited.

REPRODUCE: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
OPENBLAS_NUM_THREADS=1 python -u certificate.py nov7.py
Python NumPy SciPy git. The public combined certificate contains this report and exact executed stdout in docstring, followed by code.

EXECUTED STDOUT:
bands [2.         2.38085331 4.         6.         6.30208326 7.40756305
 8.43736443 9.        ] ranks [5, 3, 3, 8, 3, 3, 3, 3] Gram trace 26.733126291998975 explicit pair error 4.440892098500626e-16 m,k,q,M 9 18 1.520389933771637 [4.24384598 4.00127839]
axial explicit Fock dim 72 dephased [5.00091809e-01 8.79585646e-08] share 1.7588480282818767e-07
case 1 E 4.243845982730506 cut/q 1.01 open ordered 18 rank 8 J eig [0.00010704 0.00010704 0.00010704 0.00010745 0.00146783 0.00146783
 0.00146783 0.00147585] cond 1070.3178725447692
null dim 4 retained peak power 0.9999503139806966 P3 power 254.75671509021893 P5 residual 3.574843448741622e-20 incoherent P5 1.8007858209213866e-06 1pct error odds upper 1.8283750373220226e-10 solve residual 1.761756902704291e-17 S unitarity residual 5.984107634242875e-15
case 1 E 4.122562184544389 cut/q 1.01 open ordered 17 rank 8 J eig [0.00015539 0.00015539 0.00015539 0.00015719 0.00131823 0.00131823
 0.00131823 0.00135908] cond 10.32908563577586
null dim 4 retained peak power 0.9989288812435594 P3 power 0.021745558094669232 P5 residual 6.068803057265189e-19 incoherent P5 0.11060432914546191 1pct error odds upper 1.253877088595364e-05 solve residual 1.504481418191372e-17 S unitarity residual 2.7197127845688096e-16
case 1 E 4.243845982730506 cut/q 2.0 open ordered 19 rank 8 J eig [0.00017007 0.00017007 0.00017007 0.00017398 0.00146845 0.00146845
 0.00146845 0.00147678] cond 850.620973804135
null dim 4 retained peak power 0.9997434897936439 P3 power 160.1205419276172 P5 residual 1.2058357156845342e-19 incoherent P5 4.687386480527368e-06 1pct error odds upper 4.697439184644435e-10 solve residual 1.5070741739221865e-17 S unitarity residual 2.0273580682227136e-15
case 1 E 4.122562184544389 cut/q 2.0 open ordered 17 rank 8 J eig [0.00015539 0.00015539 0.00015539 0.00015719 0.00131823 0.00131823
 0.00131823 0.00135908] cond 10.363103755455287
null dim 4 retained peak power 0.998925407608582 P3 power 0.021929100917585695 P5 residual 4.2265573365369815e-19 incoherent P5 0.10940506473515252 1pct error odds upper 1.2385934338133151e-05 solve residual 1.0499761336796761e-17 S unitarity residual 3.3308407556089666e-16
case 24 E 4.243845982730506 cut/q 1.01 open ordered 128 rank 8 J eig [0.00090876 0.00093681 0.00093681 0.00093681 0.0101     0.0101
 0.0101     0.01046147] cond 151.84676520310768
null dim 4 retained peak power 0.999958243848868 P3 power 34.084457501051546 P5 residual 1.6570701056756582e-19 incoherent P5 0.00011488566537463634 1pct error odds upper 1.1777360731926445e-08 solve residual 4.142598781016753e-17 S unitarity residual 5.504865389035435e-15
case 24 E 4.122562184544389 cut/q 1.01 open ordered 103 rank 8 J eig [0.0009409  0.00095758 0.00095758 0.00095758 0.00845151 0.00845151
 0.00845151 0.00898839] cond 10.794856968060117
null dim 4 retained peak power 0.9986587029941126 P3 power 0.14949420774149358 P5 residual 1.4410141635964938e-18 incoherent P5 0.09995780620712726 1pct error odds upper 1.0891130127778307e-05 solve residual 4.094531920559509e-17 S unitarity residual 1.645743785250983e-16
case 24 E 4.243845982730506 cut/q 2.0 open ordered 131 rank 8 J eig [0.00110589 0.00112358 0.00112358 0.00112358 0.01010182 0.01010182
 0.01010182 0.01046425] cond 73.90932270611245
null dim 4 retained peak power 0.9996874192357228 P3 power 6.920378288807658 P5 residual 1.3983516056161423e-18 incoherent P5 0.0006706744166871698 1pct error odds upper 6.734719260448074e-08 solve residual 3.814527647785912e-17 S unitarity residual 1.8617877106621752e-15
case 24 E 4.122562184544389 cut/q 2.0 open ordered 103 rank 8 J eig [0.0009409  0.00095758 0.00095758 0.00095758 0.00845151 0.00845151
 0.00845151 0.00898839] cond 12.306638680111014
null dim 4 retained peak power 0.9986116367866869 P3 power 0.16523266379470083 P5 residual 1.7072236401899811e-18 incoherent P5 0.08771013151752403 1pct error odds upper 9.424201260154279e-06 solve residual 1.9969573383027297e-17 S unitarity residual 1.199194367850224e-16
ALL ASSERTIONS PASSED
"""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh, svd, null_space
from scipy.integrate import quad_vec
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(x for x in p.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not x.startswith(('Delta=','eta='))),s)
idx=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
w,U=eigh((s['D']@s['D']+s['Cbridge'])[np.ix_(idx,idx)]);X=s['C']@s['Plinear']@U
blocks=[]
for i,x in enumerate(w):
 if not blocks or abs(x-w[blocks[-1][0]])>1e-8:blocks.append([i])
 else:blocks[-1].append(i)
blocks=[b for b in blocks if np.linalg.norm(X[:,b])>1e-8]
Q=np.column_stack([eigh(s['P'+str(j)])[1][:,-4:] for j in [3,5]])
T=np.einsum('fa,fi,fj->aij',Q,X,X); G=[X[:,b]@X[:,b].T for b in blocks]
W=np.array([[Q.T@(a*b)@Q for b in G] for a in G]); Wdirect=np.array([[np.einsum('aij,bij->ab',T[:,a][:,:,b],T[:,a][:,:,b]) for b in blocks] for a in blocks]); err=np.max(abs(W-Wdirect));assert err<1e-12
lam=np.array([w[b[0]] for b in blocks]);N=s['N'];r=s['r'];theta=s['theta'];cl=2*r*r*(1-np.cos(theta-2*np.pi*np.arange(N)/N));m=int(cl.argmin());k=2*m%N
M=np.repeat(np.sqrt(np.array([18,16])+2*r*r*(1-np.cos(2*theta-2*np.pi*k/N))),4);D=np.diag(1/np.sqrt(M));A=lam+cl[m];q=np.sqrt(((M[0]**2-A[0]-A[1])**2-4*A[0]*A[1])/(4*M[0]**2))
print('bands',lam,'ranks',[len(b) for b in blocks],'Gram trace',np.trace(W.sum((0,1))),'explicit pair error',err,'m,k,q,M',m,k,q,M[[0,4]])
# Independently reproduce manager axial +/- q two-band, ordered pairs using explicit amplitudes.
V=(2*np.pi/q)**3; sel=blocks[0]+blocks[1]; pairs=[]; energies=[]
for i in sel:
 for j in sel:
  wi,wj=np.sqrt(w[[i,j]]+cl[m]+q*q);pairs.append(T[:,i,j]/np.sqrt(V*N*wi*wj));energies.append(wi+wj)
F=np.column_stack(pairs); E=np.array(energies);H=np.block([[np.diag(M),-D@F],[-F.T@D,np.diag(E)+F.T@F]]);ev,Z=eigh(H);pop=np.zeros(2);groups=[]
for i,x in enumerate(ev):
 if not groups or abs(x-ev[groups[-1][0]])>1e-10:groups.append([i])
 else:groups[-1].append(i)
for g in groups:
 a=Z[:8,g]@Z[:4,g].T;pop+=np.array([np.linalg.norm(a[:4])**2,np.linalg.norm(a[4:])**2])/4
print('axial explicit Fock dim',len(H),'dephased',pop,'share',pop[1]/pop.sum());assert ev.min()>0;assert abs(pop[1]/pop.sum()-1.7588480282840755e-7)<1e-12 # manager value, comparison only
# All ordered (band,clock) pairs; momentum integral already counts both +/- directions.
# Continuum shell density dG/dE=q(E)/(4 pi^2 N E) W_ij.
def density(E,lo,hi):
 if E<=np.sqrt(lo)+np.sqrt(hi):return 0.
 return np.sqrt(max(0.,(E*E-lo-hi)**2-4*lo*hi))/(8*np.pi**2*N*E*E)
# PV integral over energy support [a,b], endpoint-free subtraction.
# Analytic imaginary part is -pi density. Sharp cutoff is a declared regulator.
def matrices(E,cut,clocks):
 S=np.zeros((8,8),complex);J=np.zeros((8,8));nopen=0
 for u in clocks:
  v=(k-u)%N
  for i,li in enumerate(lam):
   for j,lj in enumerate(lam):
    lo=li+cl[u];hi=lj+cl[v];a=np.sqrt(lo)+np.sqrt(hi);b=np.sqrt(lo+cut**2)+np.sqrt(hi+cut**2);f=lambda x:density(x,lo,hi)
    if a<E<b:
     nopen+=1;g=f(E);J+=g*W[i,j]
     # scipy quad_vec uses adaptive quadrature; no fit.
     val=quad_vec(lambda x:(f(x)-g)/(E-x) if abs(E-x)>1e-11 else -(f(E+1e-6)-f(E-1e-6))/2e-6,a,b,epsabs=1e-11)[0]+g*np.log((E-a)/(b-E))-1j*np.pi*g
    else:
     val=quad_vec(lambda x:f(x)/(E-x),a,b,epsabs=1e-11)[0]
    S+=val*W[i,j]
 assert np.linalg.norm(S.imag+np.pi*J)<1e-11
 return S,J,nopen
# Solve stationary scattering without dividing by E-M, including bare resonance.
def analyze(E,cut,clocks):
 S,J,nopen=matrices(E,cut,clocks);j,V=eigh(J);assert j.min()>-1e-12
 # Source of energy-normalized incident channel amplitude; source dark complement decouples.
 good=j>1e-14;A=V[:,good]*np.sqrt(j[good]);L=np.block([[E*np.eye(8)-np.diag(M),D],[S@D,np.eye(8)-S]]);rhs=np.vstack([np.zeros_like(A),A]);sol=np.linalg.solve(L,rhs);err=np.linalg.norm(L@sol-rhs);assert err<1e-10
 B=sol[:8]; scat=np.eye(A.shape[1])-2j*np.pi*A.conj().T@(sol[8:]-D@B); unity=np.linalg.norm(scat.conj().T@scat-np.eye(A.shape[1]));assert unity<1e-9; B3=B[:4];B5=B[4:];s0=svd(B3,compute_uv=False);Z=null_space(B5,rcond=1e-10)
 print('case',len(clocks),'E',E,'cut/q',cut/q,'open ordered',nopen,'rank',len(j[good]),'J eig',j,'cond',np.linalg.cond(L))
 if Z.shape[1]==0: print('no exact source control');return
 U0,s1,Vh=svd(B3@Z,full_matrices=False);z=Z@Vh[0].conj();h=B@z;eff=s1[0]**2/s0[0]**2;leak=np.linalg.norm(h[4:]);assert leak<1e-9*max(1,np.linalg.norm(h));assert abs(np.linalg.norm(z)-1)<1e-12
 # Deterministic incoherent control: equal density matrix in coupled incident shell.
 unc=np.linalg.norm(B5)**2/np.linalg.norm(B)**2
 # Worst-case directional amplitude error bound at fixed energy, normalized incident amplitude.
 epsilon=0.01; upper=(epsilon*np.linalg.norm(B5,2)/(np.linalg.norm(h[:4])-epsilon*np.linalg.norm(B3,2)))**2 if np.linalg.norm(h[:4])>epsilon*np.linalg.norm(B3,2) else np.inf
 print('null dim',Z.shape[1],'retained peak power',eff,'P3 power',np.linalg.norm(h[:4])**2,'P5 residual',leak,'incoherent P5',unc,'1pct error odds upper',upper,'solve residual',err,'S unitarity residual',unity)
for clocks in [[m],list(range(N))]:
 for cut in [q*1.01,q*2]:
  for E in [M[0],(M[0]+M[4])/2]:analyze(E,cut,clocks)
print('ALL ASSERTIONS PASSED')
