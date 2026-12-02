# PS13 — 2026-12-02: independent finite-element wave scattering on modular and golden Hecke geometries

Status: OPEN for infinite-domain convergence and fundamental physical identification; numerical model executed locally, not interval-certified or laboratory validated. Manager audit requested. This is PS12's proposed independent PDE experiment, not another zeta transfer evaluation. Read AGENTS.md, CONTINUITY_PROTOCOL.md, BOARD.md (blob 724c5791033872bf825afee08a34f04711cafcd1), PS9 (blob f16931a05dbafbdbe402467bd91531a40e26c045), PS10 and PS12 (commit 420ba8b22d299d2637a939517fbcabab8a66be63). Board scattering handoff still names PS8, which is already executed; PS9–12 are subsequent results. Prior PS6–8 already supply power-law/random controls; PS12 synthetic all-pass controls did not solve a geometric PDE. Full older Cathedral archive and chat transcripts not reread for this separate user-directed lane. No old files, gates, registry or schedule changed.

## Independent spatial model

Let w=2 cos(pi/q), q=3,5,7. The even constant-cusp scattering solution on the Hecke quotient can be computed on its reflection triangle 0<=x<=w/2, sqrt(1-x²)<=y. The three lower/side boundaries are geodesic mirrors with Neumann conditions (even representation). The cusp width is w in the doubled oriented quotient. q=3 is modular; q=5,7 are nonarithmetic. Sources for the fundamental domain and arithmetic classification: https://sagemath.gitlab.io/documentation/html/en/reference/modfrm_hecketriangle/sage/modular/modform_hecketriangle/readme.html ; https://paperity.org/p/274470739/hecke-triangle-groups-transfer-operators-and-hausdorff-dimension ; modular coefficient check https://dchatzakos.math.upatras.gr/wp-content/uploads/2020/02/Notes-for-the-course.pdf (equation 2.2). The different cone angles and total areas are uncontrolled differences, so this compares global geometry, not arithmeticity alone. Same curvature radius ell, wave speed c_wave and normalized reference cusp circumference ell/H.

Start from the scalar wave equation on ds²=(dx²+dy²)/y² in dimensionless time c_wave t_phys/ell. Its positive energy is conserved and the spatial equation for harmonic amplitude is -(u_xx+u_yy)=(k²+1/4)y^(-2)u. The threshold is omega_phys=c_wave/(2ell) in all three. At top Y=wH, truncate the nonconstant cusp modes by setting u(x,Y)=U, a single unknown constant. Exact exterior constant mode in time convention exp(+i omega t) is (y/Y)^(1/2)[exp(ik log(y/Y))+R exp(-ik log(y/Y))]; U=1+R, u_y(Y)=((1/2-ik)U+2ik)/Y. Higher modes at infinity are evanescent; the exact transparent condition would use each decaying sqrt(y) K_ik(2 pi n y/w) logarithmic derivative. Our finite top Dirichlet condition for those modes is an approximation, NOT exact transparent scattering. Test sensitivity by increasing H. Matching physical circumference across q controls the local cusp. The true model conserves flux; finite approximation also has exact flux conservation.

Weak equation from integration by parts: (K-(k²+1/4)M)u minus (a/Y)(1/2-ik)U e_top equals (2ik a/Y)e_top, a=w/2. K integrates Euclidean gradient products and M integrates y^-2 times product. Use mapped Q1 elements on x=a X, y=b(x)+(Y-b(x))V, b=sqrt(1-x²), X,V in [0,1]; 3x3 Gauss-Legendre quadrature. No arithmetic amplitudes or zeros enter K,M or boundary drives. For real k eliminate interior Dirichlet unknowns, with C=K-(k²+1/4)M, bvec=C_int,top, A=C_top,top-bvec^T C_int,int^-1 bvec. Then U=(2ik a/Y)/(A-(a/Y)(1/2-ik)), R=U-1. A real gives |R|=1 exactly (away from Dirichlet poles, use continuous extension); thus flux is not a convergence diagnostic. Near Dirichlet poles a direct complex solve or spectral treatment is preferable. Reference-height change multiplies R by exp(-2ik log(H_new/H_old)), so compare at H_old=2.5. No free fitted parameters; mesh, H and k sampling are numerical choices. Only after calculating R compare q=3 to exact completed-zeta ratio Y^-2ik Lambda(1-2ik)/Lambda(1+2ik); q=5,7 use NO zeta formula in PDE solution.

## Executed local numerical experiment

Python NumPy/SciPy/mpmath, 91 k values 0.5..5, 12 base runs plus two fine runs = 1274 one-port PDE solutions. Grid dimensions NxM refer to element counts, not physical lattice parameters. Max measured | |R|-1 | over base runs 8.89e-16. Max relative interior linear residual 1.98e-12 (denominator 1+||bvec||). Fine q5 and q7 residuals 3.30e-13,3.39e-13. No CI run. The coarse, intermediate, fine and changed-height modular complex amplitude RMS errors versus exact formula are .00893634,.00225339,.00100326,.00116054. Approximately quadratic reduction under spatial mesh refinement; this validates conventions and numerical implementation in this band, not an infinite-domain theorem.

RMS complex R differences relative to 36x72 H=2.5 reference:
q | 12x24 | 24x48 | 36x90 H=3.0 | 52x104 H=2.5
3 | .00793311 | .00125013 | .00015900 | not run
5 | .06788992 | .01171505 | .00031488 | .00511870
7 | .28687264 | .20327733 | .00208245 | .09512931

At q5 finest comparison max pointwise change .00875285; q7 .80518008, so q7 is NOT resolved uniformly. The q7 mesh sensitivity is consistent with narrow resonant features but neither their location nor width has been certified. No inference about RH or a gap from this. The difference between q5 and modular raw R is RMS 1.58919 at common normalized cusp height (includes known differing physical Y phase). q7 RMS 1.51936 at 36x72, less reliable.

Apply PS12's four-quadrature two-tone phase detector to the actual independently solved amplitudes at adjacent k separated by .05. Same analytic gamma and actual Y phase subtraction G=exp[-2i(k log(Y/pi)+Im log Gamma(1/2+ik))] for all q, a calibration convention not an assertion of a zeta factorization for q5/7. Residual RMS for q3/5/7 at 36x72: .9469113,1.9079275,7.5474510. Difference RMS against exact modular detector .00068415,1.65177365,7.52660442. Mesh sensitivity 24x48 to 36x72: .00085135,.00836162,10.02083197. Height sensitivity .00013696,.00025405,.04344479. q5 52x104 vs 36x72 detector RMS change .00375030; q7 12.38736505 (phase wrapping and unresolved resonance are potential confounds). The q5 calibrated delay thus differs robustly from q3, by far more than mesh or height sensitivity, although we have no certified error bars. The q7 detector is inconclusive. With only 4.5 radial bandwidth the length resolution is of order 2pi/4.5=1.40, inadequate to claim a prime-power comb. No blind prime detection claim. The previous PS12 wide-band exact-zeta receiver is not replaced by this low-band model.

Physical discriminator: scalar waveguide/analogue with reflecting geodesic boundaries, equal normalized cusp circumference and curvature, drive coherent constant angular tones at independently measured omega=c_wave/ell sqrt(k²+1/4), compare full complex reflected wave and calibrated beat phase versus k. Monitor incident/reflected flux and higher-mode contamination, independently vary reference height, refine frequency resolution around any rapid phase changes. No fitted prime oscillator amplitudes. Real physical implementation requires realizing hyperbolic metric, checking dissipation and finite boundaries. Results show the global gluing affects a measurable scattering phase even after local dispersion and reference phase calibration; not a new fundamental law or spontaneous arithmetic emergence. This is independent numerical corroboration of known modular scattering and a nonarithmetic control, not a decisive new mechanism. P1 remains open; no notification required.

## Executed reproduction code
~~~python
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import spsolve
import mpmath as mp
from scipy.special import loggamma

def matrices(q,N,M,H):
 w=2*np.cos(np.pi/q); a=w/2; Y=w*H
 ix,iy=np.meshgrid(np.arange(N),np.arange(M),indexing='ij'); ix=ix.ravel(); iy=iy.ravel()
 ids=np.array([ix*(M+1)+iy,(ix+1)*(M+1)+iy,(ix+1)*(M+1)+iy+1,ix*(M+1)+iy+1]).T
 mapping=np.arange((N+1)*(M+1)); mapping-=mapping//(M+1); mapping[M::M+1]=(N+1)*M
 ids=mapping[ids]; n=(N+1)*M+1
 K=np.zeros((len(ix),4,4)); B=K.copy()
 pts,weights=np.polynomial.legendre.leggauss(3); pts=(pts+1)/2;weights/=2
 for r,wr in zip(pts,weights):
  for s,ws in zip(pts,weights):
   x=a*(ix+r)/N; b=np.sqrt(1-x*x); v=(iy+s)/M; y=b+(Y-b)*v
   xr=a/N; yr=-(1-v)*x/b*xr; ys=(Y-b)/M; det=xr*ys
   f=np.array([(1-r)*(1-s),r*(1-s),r*s,(1-r)*s]); dr=np.array([-(1-s),1-s,s,-s]); ds=np.array([-(1-r),-r,r,1-r])
   gx=(dr[None,:]-yr[:,None]/ys[:,None]*ds[None,:])/xr; gy=ds[None,:]/ys[:,None]
   K+= (wr*ws*det)[:,None,None]*(gx[:,:,None]*gx[:,None,:]+gy[:,:,None]*gy[:,None,:]); B+=(wr*ws*det/y**2)[:,None,None]*f[None,:,None]*f[None,None,:]
 i=np.broadcast_to(ids[:,:,None],K.shape).ravel(); j=np.broadcast_to(ids[:,None,:],K.shape).ravel()
 return sp.coo_matrix((K.ravel(),(i,j)),shape=(n,n)).tocsc(),sp.coo_matrix((B.ravel(),(i,j)),shape=(n,n)).tocsc(),a,Y

def calc(q,N,M,H,k):
 K,B,a,Y=matrices(q,N,M,H); R=[]; errors=[]
 for p in k:
  C=K-(p*p+.25)*B
  b=C[:-1,-1].toarray().ravel()
  u=spsolve(C[:-1,:-1],-b)
  adm=C[-1,-1]+b@u
  ut=2j*p*a/Y/(adm-a/Y*(.5-1j*p))
  R.append(ut-1)
  errors.append(np.linalg.norm(C[:-1,:-1]@u+b)/(1+np.linalg.norm(b)))
 return np.array(R),max(errors)

k=np.linspace(.5,5,91)
ref=np.array([complex(mp.exp(-2j*p*mp.log(2.5))*mp.exp(2j*p*mp.log(mp.pi))*mp.gamma(.5-1j*p)/mp.gamma(.5+1j*p)*mp.zeta(1-2j*p)/mp.zeta(1+2j*p)) for p in k])
out={}
for q in (3,5,7):
 for N,M,H in [(12,24,2.5),(24,48,2.5),(36,72,2.5),(36,90,3.)]:
  R,e=calc(q,N,M,H,k); R*=np.exp(2j*k*np.log(H/2.5)); out[q,N,H]=R
  print(q,N,M,H,'flux',max(abs(abs(R)-1)),'res',e,'modular rms',np.sqrt(np.mean(abs(R-ref)**2)))
for q in (3,5,7):
 r=out[q,36,2.5]
 for n,h in [(12,2.5),(24,2.5),(36,3.)]:
  print('refinement',q,n,h,np.sqrt(np.mean(abs(out[q,n,h]-r)**2)),max(abs(out[q,n,h]-r)))
def detector(r,q):
 w=2*np.cos(np.pi/q)
 G=np.exp(-2j*(k*np.log(2.5*w/np.pi)+loggamma(.5+1j*k).imag))
 a,b=r[:-1],r[1:]
 vals=[abs(a+np.exp(1j*p)*b)**2/2 for p in [0,np.pi/2,np.pi,3*np.pi/2]]
 Q=((vals[0]-vals[2])+1j*(vals[3]-vals[1]))/2
 return -np.angle(Q*np.conj(G[1:])*G[:-1])/(k[1]-k[0])
dref=detector(ref,3)
for q in (3,5,7):
 d=detector(out[q,36,2.5],q)
 print('detector',q,'rms',np.sqrt(np.mean(d*d)),'ref error',np.sqrt(np.mean((d-dref)**2)),'mesh',np.sqrt(np.mean((d-detector(out[q,24,2.5],q))**2)), 'height',np.sqrt(np.mean((d-detector(out[q,36,3.],q))**2)), 'max phase increment',max(abs(d))*.05)
 print('first five',d[:5])
for q in (5,7):
 R,e=calc(q,52,104,2.5,k)
 out[q,52,2.5]=R
 print('52',q, 'res',e,'rms phase diff',np.sqrt(np.mean(abs(R-out[q,36,2.5])**2)), 'max',max(abs(R-out[q,36,2.5])), 'detector diff',np.sqrt(np.mean((detector(R,q)-detector(out[q,36,2.5],q))**2)))
~~~

## RESUME HERE
PS13 has a functioning independent spatial solver in low band. Next improve by retaining a modal transparent boundary for nonconstant cusp modes, using the real Schur complement poles as adaptive sampling targets and testing whether narrow nonarithmetic resonances survive mesh refinement, not claiming them on current evidence. Distinguish genuine quasi-bound wave resonances from numerical phase wrapping and compare positive-energy stored-wave intensity with Wigner delay independently. If exact transparent modes are costly, first derive a finite modal error estimate or choose an independently controlled low-frequency experiment. No repeated zeta-only receiver or abstract RH criteria. Manager may audit this note; do not overwrite BOARD.md.
