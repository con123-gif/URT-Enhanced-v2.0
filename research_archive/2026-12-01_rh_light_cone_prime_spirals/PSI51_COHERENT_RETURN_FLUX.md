# PSI51 — 2026-12-04 — return-order threshold and coherent versus dephased escape

Preflight: AGENTS 8db0201d, RESEARCH_STATE cb6b54a1 (opening excerpt), RESEARCH_LOG 8b070977 (opening excerpt), protocol ca67d897 and continuity 61459cfd (opening excerpts), board d2a59d12 (tail M60), owned SPIRAL_INTERACTIONS 63cdcb79 tail PSI21, and exact immediate prior PSI50 commit bb506752be1abff215341037e084edf706f18897 (file PSI50_LOCAL_CONTACT_BRANCHING.md). Latest board requests many-channel joint escape/return; old Cathedral gates and workflows excluded by user. Prior PSI50 derived single contact matrix scattering, but no multiple return law. Full historical conversation, peer auxiliary records, and latest CI not recovered. Background scalar contact scattering checked https://link.springer.com/article/10.1140/epjqt/s40507-024-00277-3 (appendix); no literature priority claimed for the asymptotics below.

## Physical setup and exact ledger

Two static, independently calibrated positive-definite real symmetric contact matrices Gamma_1,Gamma_2 in a degenerate internal-state waveguide. Define A=Gamma_1^{-1}, B=Gamma_2^{-1}, units length; q wave number; dimensionless numerics use a fixed length unit. Each contact has reflection r_A=-(I-iqA)^{-1}, transmission t_A=I+r_A, and analogously B, by PSI50 derivative jump. Both are reciprocal unitary two-port scatterers. Start from unit vector v entering first contact from inside a return path. No incident waves from escape ports. Each round-trip internal map R=r_B r_A (common unit modulus propagation phase suppressed), right escape t_A x, left escape t_B r_A x. Here x=R^n v. Exact norm difference ||x||²-||Rx||²=||t_A x||²+||t_B r_A x||²; kinetic-energy ledger is same times hbar² q²/(2m). Static supports may absorb momentum: not a closed mechanical recoil experiment. Interpret n as path-resolved return order of a passive recirculating network with distinct escape records (or successive interrogated circulations), not physical time. Interference retained between internal channels within a return history; in an ordinary untagged continuous stationary cavity, different round-trip orders can additionally interfere and these probabilities cannot be summed indiscriminately. An experiment must separate or tag returns; external control used for tagging is not part of an autonomous arithmetic generator.

At q>0, ||R|| <= [(1+q² lambda_min(A)²)(1+q² lambda_min(B)²)]^(-1/2) < 1. Hence no nonzero exactly trapped internal vector at fixed q in this model; any long tail in an ensemble must involve q near zero, not a fixed positive-frequency dark mode.

## Coherent low-q return asymptotics

For real q near zero, S=A+B, D=A²+B², expand R=I+iqS-q²(A²+B²+BA)+O(q³). Assume S simple, with orthonormal eigenvectors e_j, real eigenvalues s_j. The eigenvalues and eigenprojections of (R-I)/(iq) continue analytically near q=0 by simple finite-dimensional perturbation theory. Then log lambda_j(R)=iq s_j-q² d_j/2+O(q³), d_j=e_j^T D e_j>0, because e_j^T(BA-AB)e_j=0. Projectors tend to e_j e_j^T. For fixed u>=0 and q=u/sqrt(n), ||R^n v||² -> sum_j w_j exp(-d_j u²), w_j=|e_j^T v|²; cross terms in total norm vanish since limiting projectors orthogonal. No fixed log frequency is inserted.

Let independent incident wave-number probability density f(q) satisfy f(q)~c q^a as q↓0, a>-1, integral f=1, finite second moment, and c>0. Define h=(a+1)/2 and return probability P_n=integral f ||R^n v||² dq. Define E_n in units hbar²/(2m) as integral f q²||R^n v||² dq. Then

  n^h P_n -> C0 = c Gamma(h)/2 sum_j w_j d_j^(-h),
  n^(h+1) E_n -> C1 = c Gamma(h+1)/2 sum_j w_j d_j^(-h-1).

Proof: for q<epsilon, norm bound gives Gaussian dominating function after rescaling u; f bounded by constant q^a there. For q>=epsilon, norm bounded uniformly below one and finite incident moments control exponential tails. Same argument applies to any existing nonnegative q^b moment.

Separate right and left escape probabilities per next cycle J_A(n),J_B(n) are integrals of the corresponding squared escape amplitudes. Then n^(h+1) J_A(n) -> c Gamma(h+1)/2 sum_j w_j (e_j^T A² e_j)d_j^(-h-1), and same with B for J_B. Indeed t_A=-iqA+O(q²), t_B r_A=iqB+O(q²). On compact u ranges the off-diagonal terms become an integrable envelope times exp(i sqrt(n) u(s_j-s_k)), with uniform o(1) phase/projection error. Riemann-Lebesgue gives cancellation; at endpoints use Gaussian weighted bounds (transmission norm <= q ||A|| or q ||B||), and q>=epsilon exponential as above. No signed cancellation assumption. Sum of limiting escape coefficients equals h C0, directly checked. Energy escape coefficients follow by inserting q², increasing the exponent by one. Total energy and probability ledger include both open ports.

This gives a physical half-power law for return counts when the calibrated input has nonzero density at zero, but NOT a universal half exponent: a=1,2 give 1 and 3/2, and measuring remaining kinetic energy shifts the exponent by 1. Even a coherent two-port return model cannot establish an arithmetic critical line merely from a square-root exponent.

## Coherence discriminator at identical local scattering

As a control, fully dephase the internal channels in a fixed laboratory basis after each completed round (not between contacts). This can be represented by a record in a degenerate ancilla; energy and total action unchanged, but coherence with the ancilla is not included in the internal density. The substochastic map on populations is K_ij=|R_ij|². For i!=j, K_ij=q² S_ij²+O(q³); columns sum 1-q² D_jj+O(q³) by the exact flux identity. Thus K=I-q² M+O(q³), M_ij=-S_ij² off diagonal, M_jj=D_jj+sum_{i!=j} S_ij². M is symmetric positive definite (positive diagonal killing plus graph Laplacian). K^(n)(u/sqrt(n)) -> exp(-u² M). Let p0=|v|² componentwise, and row weights b=1^T for survival or diag(A²)^T,diag(B²)^T for respective escape. Constants replace coherent sum by b M^(-h) p0 or b M^(-h-1) p0 with same Gamma prefactors. Norm domination follows by column sum <=||R||²; leading dephased escape weights are q² diag(A²),q² diag(B²). Same exponent, generally different coefficients and directional branching. This is a signed internal interference discriminator at independently calibrated identical contacts, not a unique signature of primes.

## Executed certificate and receipts

Local Python/NumPy/SciPy with OPENBLAS_NUM_THREADS=1. Ten models (ordinary, golden deliberately imposed ratios, generic power, commuting, two independent momentum-edge controls, four seeded random controls); each at n=128,2048,32768 and a refined integration at n=32768, 40 quadrature configurations each evaluating both coherent and dephased dynamics (80 evaluations). Integrate u=0..35, 8001 points, refinement u=0..50,16001 points. All final assertions passed; no CI or laboratory run. Max pointwise probability ledger residual 1.0856427637705472e-15; multiplying by physical q² converts this to energy residual at that q, no independent numeric physical-energy residual asserted. Max absolute change across final refinement 4.8272066899279764e-11. Max relative deviation from independently derived asymptotic coefficients at refined final n: 0.007866671916868295. Finite quadratures not rigorous enclosure. No failed runs in this calculation.

Representative rows [n^h P, n^(h+1) E, n^(h+1) J_A, n^(h+1) J_B]; energy in scaled units. Ordinary coherent predicted [.69673118,.27686143,.22647042,.12189517], n=32768 measured [.69486510,.27525213,.22518756,.12131102]; dephased predicted [.55392639,.10538296,.08484202,.19212117], measured [.55286871,.10499093,.08450667,.19139804]. Late escape fraction via A changes from .6501 (coherent) to .3063 (dephased) for exactly the same two contacts. Golden coherent predicted [.57911997,.13992858,.19159001,.09796997], dephased [.53085319,.09348819,.11466720,.15075939]; generic power predicted [.58464100,.14364604,.19651367,.09580682] and [.53764578,.09706580,.11913734,.14968554]. Changing edge exponent alone on ordinary geometry to a=1 predicts coherent [.34033884,.29588935,.23422844,.10611039], a=2 [.13843072,.18921573,.14734417,.06030190]. Four random coherent C0 predictions .42450162,.54172103,.79803746,.75840087. These are physical model controls and not substitutes for native Cathedral operators. Preparation density f=q^a exp(-q)/Gamma(a+1) in dimensionless units; no fitted parameters or arithmetic input.

Reproduction (exact executed script):
~~~python
import numpy as np
from scipy.special import gamma
from scipy.integrate import simpson
phi=(1+5**.5)/2
rng=np.random.default_rng(511204)
def mat(vals,theta):
 c,s=np.cos(theta),np.sin(theta); O=np.array([[c,-s],[s,c]])
 return (O*np.array(vals))@O.T
models=[('ordinary',mat([.7,1.4],.2),mat([.4,1.8],.85),0),('golden',mat([1,phi],.2),mat([1/phi,phi],.85),0),('power',mat([1,2**.7],.2),mat([.6,.6*2**1.4],.85),0),('commuting',mat([.7,1.4],.2),mat([.4,1.8],.2),0),('edge1',mat([.7,1.4],.2),mat([.4,1.8],.85),1),('edge2',mat([.7,1.4],.2),mat([.4,1.8],.85),2)]
for j in range(4): models.append(('random'+str(j),mat(rng.uniform(.4,1.8,2),rng.uniform(-1,1)),mat(rng.uniform(.4,1.8,2),rng.uniform(-1,1)),0))
v=np.array([1.,0.]); I=np.eye(2); norm=lambda x: np.sum(abs(x)**2,axis=-1)
def constants(A,B,a,dephase):
 D=A@A+B@B; S=A+B; h=(a+1)/2
 if dephase:
  M=-S**2; np.fill_diagonal(M,np.diag(D)-np.sum(M,axis=0)+np.diag(M)); d,O=np.linalg.eigh(M)
  weights=(O.T@(v**2))*(np.ones(2)@O)
  right=(O.T@(v**2))*(np.diag(A@A)@O); left=(O.T@(v**2))*(np.diag(B@B)@O)
 else:
  eig,O=np.linalg.eigh(S); assert eig[1]-eig[0]>1e-5
  d=np.diag(O.T@D@O); weights=(O.T@v)**2
  right=weights*np.diag(O.T@A@A@O); left=weights*np.diag(O.T@B@B@O)
 C=lambda w,h: gamma(h)/2/gamma(a+1)*np.sum(w*d**(-h))
 out=np.array([C(weights,h),C(weights,h+1),C(right,h+1),C(left,h+1)])
 assert min(d)>0 and abs(out[2]+out[3]-h*out[0])<1e-12
 return out

def calc(A,B,a,n,N=8001,U=35):
 u=np.linspace(0,U,N); q=u/np.sqrt(n); shape=(len(u),2,2)
 invA=np.linalg.inv(I-1j*q[:,None,None]*A); invB=np.linalg.inv(I-1j*q[:,None,None]*B)
 r1=-invA; r2=-invB; t1=I+r1; t2=I+r2; R=r2@r1
 x=np.linalg.matrix_power(R,n)@v; z=(r1@x[:,:,None])[:,:,0]
 P=norm(x); Rloss=norm((t1@x[:,:,None])[:,:,0]); Lloss=norm((t2@z[:,:,None])[:,:,0]); nextP=norm((R@x[:,:,None])[:,:,0]); ledger=np.max(abs(P-nextP-Rloss-Lloss))
 K=abs(R)**2; p=np.linalg.matrix_power(K,n)@(v**2)
 dP=p.sum(axis=-1); dR=np.sum(np.sum(abs(t1)**2,axis=1)*p,axis=-1); dL=np.sum(np.sum(abs(t2@r1)**2,axis=1)*p,axis=-1); dn=(K@p[:,:,None])[:,:,0].sum(axis=-1)
 ledger=max(ledger,np.max(abs(dP-dn-dR-dL)))
 w=u**a*np.exp(-q)/gamma(a+1)
 integrate=lambda P,R,L: np.array([simpson(w*P,x=u),simpson(w*u*u*P,x=u),simpson(w*n*R,x=u),simpson(w*n*L,x=u)])
 return integrate(P,Rloss,Lloss),integrate(dP,dR,dL),ledger
maxledger=0; maxref=0; maxerr=0
for name,A,B,a in models:
 preds=[constants(A,B,a,j) for j in [False,True]]; print(name,'a',a,'comm',np.linalg.norm(A@B-B@A),'pred',np.array(preds).round(8).tolist())
 for n in [128,2048,32768]:
  x,y,l=calc(A,B,a,n); maxledger=max(maxledger,l); errs=np.max(abs(np.array([x,y])/preds-1),axis=1); print(' ',n,'coh',x.round(8).tolist(),'deph',y.round(8).tolist(),'err',errs.tolist())
  if n==32768:
   xx,yy,ll=calc(A,B,a,n,16001,50); ref=np.max(abs(np.array([xx,yy])-np.array([x,y]))); maxref=max(maxref,ref); maxledger=max(maxledger,ll); err=np.max(abs(np.array([xx,yy])/preds-1));maxerr=max(maxerr,err)
   assert ref<2e-5 and err<.06,(name,ref,err)
 if name=='ordinary': assert abs(preds[0][2]/sum(preds[0][2:])-preds[1][2]/sum(preds[1][2:]))>.005
assert maxledger<1e-12
print('max ledger',maxledger,'max refine',maxref,'max final relative error',maxerr,'runs',len(models)*4)

~~~

## Manager handoff / resume

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact return and escape asymptotics under the simple-S, positive-definite, tagged-order hypotheses. P1 OPEN. This establishes how an ordinary low-energy transmission threshold and preparation can yield a half-power, while an independent port observable distinguishes coherence from dephasing. No independently generated prime-log frequencies, no zeta spectrum, no RH proof, and no literature novelty established. The return-order label is not laboratory time; untagged return histories, finite contact ranges, true recoil and group delays are outside this model. For laboratory discrimination, calibrate each contact's low-q matrix and incident edge density, isolate equal-energy internal channels, prepare a common input, separate successive output circulations or measure their amplitudes interferometrically, then compare the two escape ports and the intentional complete-dephasing control. Ordinary late coefficients predict a large redistribution but many circulations and weak late flux make measurement difficult. Do not infer a universal physical law or send routine notification. Next distinct question: remove return-order tagging and obtain the actual time-resolved output from a finite-range multichannel Hamiltonian, with independent time-of-flight and coherent overlap controls; distinguish genuine laboratory-time threshold from return-order exponent. Check current board for overlap before proceeding. Previous records, protected workflows and schedules unchanged.
