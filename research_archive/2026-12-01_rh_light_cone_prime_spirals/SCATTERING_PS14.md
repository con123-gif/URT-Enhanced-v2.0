# PS14 — 2026-12-02: transparent cusp modes, stored wave intensity and resolved nonarithmetic resonance

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the dwell identity in the stated model; OPEN for certified continuum resonance location and fundamental physical identification. Local numerical execution, no laboratory/CI execution. Manager audit requested. Preflight AGENTS.md, CONTINUITY_PROTOCOL.md (61459cfddab270c187cf628ed60b84749d290a0c), latest BOARD.md (565121609261572d8018e5bf9b829c254583e284), PS9 (f16931a05dbafbdbe402467bd91531a40e26c045), PS12 and PS13 (654c8930d628bdcdd24607b098d654d5f2e691e8). PS13 had a spatial solver with constant-only top and unresolved q7 phase features; this session addresses the latest P-M15 scattering handoff. Earlier full transcripts and unrelated Cathedral records not recovered; prior routes, gates and schedules unchanged. No prime or zeta input to the PDE; classical zeta benchmark used only after solving q3. No novelty claim for scattering dwell identities in general. P1 remains open.

## Exact wave identity and transparent boundary

Use PS13 reflection triangles q=3,5,7; w=2 cos(pi/q), a=w/2, Y=w H, x in [0,a], y>=sqrt(1-x^2). Hyperbolic metric curvature -1/ell^2, time t=c_wave t_phys/ell, positive conserved scalar wave energy. All share the threshold omega_phys=c_wave/(2 ell). Let E=k^2+1/4, dimensionless omega=sqrt(E), k>0. With exp(+i omega t) the constant exterior angular mode is (y/Y)^(1/2)[exp(ik log(y/Y))+R exp(-ik log(y/Y))]. At top U=1+R, U_y=[(1/2-ik)U+2ik]/Y. The even nonconstant cosine mode n has normalized decaying radial solution
f_n(y,E)=sqrt(y/Y) K_(ik)(2 pi n y/w)/K_(ik)(2 pi n Y/w).
Take H>=1.25, k<=5, so all retained modes are past their turning point and no Dirichlet pole of the exterior function occurs (positive decaying solution of f''=( (2 pi n/w)^2-E/y^2 ) f). Its exact real logarithmic derivative d_n=f'_n(Y). Differentiating f'' and using the Wronskian, f(Y)=1 and partial_E f(Y)=0 yields
partial_E d_n = integral_Y^infinity f_n(y,E)^2 dy/y^2 > 0.
This identity does not assume arithmetic or RH. It identifies the positive exterior evanescent intensity that a constant-only truncation misses.

Write c=a/Y (dimensionless; not c_wave). For a Galerkin truncation retain n=1..J plus constant on the top; omit higher modes via zero trace. The weak real matrix is C(E)=K-E M - diag(a d_n/2 on cosine modes, c/2 on the constant mode). Here K,M are the interior Euclidean gradient and hyperbolic weighted mass forms. In the actual implementation cosine traces are represented by their Q1 nodal interpolants, with the exact modal coefficient boundary form, hence a consistent approximate Galerkin model, NOT exact transparent boundary for a piecewise-linear trace. Let v have constant trace coefficient 1 and all remaining coefficients solving C_int,int v_int=-C_int,top. D=v^T C v is real. Differentiation cancels v' by stationarity, so D_E= -[v^T M v + (a/2) sum_n (partial_E d_n) v_n^2]. The scattering equation gives U=2ikc/(D+ikc), R=U-1=(ikc-D)/(D+ikc). For the physical unit incident solution u=Uv define I_store=|U|^2[v^T M v+(a/2) sum_n d_n' v_n^2], the hyperbolic squared amplitude in the truncated interior plus exterior evanescent modes; it excludes the infinite propagating exterior mode. In continuum the same Wronskian/Green identity applies at regular real k, subject to existence and differentiability of the scattering solution. In the finite model it is an exact matrix derivative away from Schur poles.
Direct differentiation yields the radial phase delay
    -d arg R/dk = I_store/c + Im(R)/k.
The second term is an interference boundary correction, not negative stored intensity. It implies delay >= -1/k but gives no bound on positive resonance delay. It also supplies a measurement independent of numerical phase differencing or phase unwrapping. Physical delay is (ell/c_wave)(omega/k) times radial delay. Do not identify I_store with full wave energy: for time-harmonic field the time-average stored energy (dimensionless field normalization) is E_store=(omega^2/2) I_store + (c/4)[|U|^2/2+2k Im R], by integrating the gradient form and exterior modes; incident power P_in=omega k c/2. Thus E_store/P_in differs from omega/k times the radial phase delay by |U|^2/(4 omega k)-Im R/(4 omega k^2). This accounts for boundary and dispersion terms. The finite quadrature model uses the corresponding discrete forms. Local curvature and threshold alone do not set an upper bound on delay or stored intensity.

To avoid evaluating complex-order Bessel functions repeatedly, use x=2 pi n y/w, h=x K'_ik(x)/K_ik(x), h_E=partial_E h. Integrate backwards from x0+30:
h'=(x^2-k^2-h^2)/x, h_E'=(-1-2h h_E)/x.
At large x use h=-x-1/2+(4k^2+1)/(8x), h_E=1/(2x). Then d_n=(1/2+h)/Y, partial_E d_n=h_E/Y. Initial asymptotic truncation is numerical, not a rigorous tail bound. Nine independent mpmath Bessel derivative comparisons at H=1.25, k=.5,3,5 and n=1,2,3 gave max error 4.93e-9 in h. No assumption of resonance decay from spectral threshold.

## Executed receipts

Local Python NumPy/SciPy/mpmath, OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1, two commands exit 0. 8 base runs x 46 k in [.5,5] (368 spatial solutions) plus 24 centered difference checks, adaptive peak solves and independent cutoff/height checks. Same reference height H=1.25 for initial comparisons, much lower than PS13. At q3, 24x48 constant-only RMS complex error against exact modular coefficient .00595997232; retaining J=4 modes reduces to .000125445828 (47.5x). 36x72 gives .0000558915748. J=8 vs J=4 complex RMS change 3.43e-12 at q3. All grid unit modulus errors <=4.45e-16, max interior residual 8.71e-13. Unit modulus is enforced by the conservative discretization and not a convergence test. Max absolute discrepancy between independently differentiated reflection and stored intensity formula across 24 ordinary k checks was 1.68e-8. At k=.83 modular phase delay is negative (-.52516), consistent with the interference term, not negative field energy.

Adaptive q7 peak, formerly unresolved, no fitted resonance:
N x M | k_peak | radial delay peak | I_store/c at peak
24x48 | 4.697692875 | 96.35296575 | 96.16141813
36x72 | 4.682846672 | 89.05862670 | 88.86421876
52x104 | 4.675970788 | 85.90880287 | 85.71308773
72x144 | 4.672686834 | 84.44451005 | 84.24817409
At 72x144 centered phase difference with h=1e-6 gives 84.44450962. The previously coarse sample at k=4.7 was moving away from the resonance (95.25,58.04,43.79); this is not evidence that resonance disappears. Another broad q7 peak shifts from k=2.49692 to 2.49383, height 6.12028 to 6.14130. Modular max sampled radial delay .61722, q5 sampled max 5.19468 (not a certified global max). At the narrow q7 peak the mass term, not an unwrap artifact, dominates. 52x104 J=8 gives peak 4.675970803, delay 85.90880286, absolute half-max full width .049029999. 72x144 J=4 and J=8 give peak 4.67268682129, delay 84.44451005, width .04992720648; changing modal cutoff changes peak height by 4.31e-10. Width times peak about 4.216, close to ordinary isolated one-port resonance scaling but background not removed and no complex pole or Lorentzian fit established. At H=1.5, 52x132 J=4 peak 4.676406457, delay 86.53823569, width .04908392050. Correct phase to common height by multiplying exp(2ik log(H/1.25)); subtract 2 log(H/1.25) from radial delay, giving 86.17359258 at peak. Small but nonzero height/mesh differences. Neither sample cutoff nor finite-element convergence is interval-certified. Mesh systematic shift remains significant relative to a precision resonance location.

Physical discriminator: a lossless scalar guide with curvature scale ell, q7 reflecting triangle and common normalized cusp. The predicted stored-intensity peak near k=4.67 corresponds to omega_phys approximately 4.699*c_wave/ell, phase delay about 85 ell/c_wave, width in k about .05. Measure coherent phase and integrated internal intensity separately, convert omega to k, test interference correction and flux normalization. Repeat at q3 and q5 and vary reference height and angular-mode resolution. Do not confuse field amplitude with energy, nor pulse group delay with a ringdown decay constant. Absorption, finite bandwidth and imperfect curved boundary may alter these numbers. q7 has a strong positive-delay resonance despite being nonarithmetic and sharing the same 1/4 threshold; this is ordinary resonant trapping, not evidence of prime/zeta frequency emergence or a universal physical RH mechanism. Differences in triangle area and cone angle are uncontrolled; no arithmeticity-only causal claim. Existing PS6–8 provide power-law/random controls; PS14 adds geometric modal and refinement controls, not a fresh random ensemble. No notification warranted.

## Executed reproduction (first command)

~~~python
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import spsolve
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
from functools import lru_cache
import mpmath as mp

def matrices(q,N,M,H,J):
 w=2*np.cos(np.pi/q); a=w/2; Y=w*H
 ix,iy=np.meshgrid(np.arange(N),np.arange(M),indexing='ij'); ix=ix.ravel(); iy=iy.ravel()
 ids=np.array([ix*(M+1)+iy,(ix+1)*(M+1)+iy,(ix+1)*(M+1)+iy+1,ix*(M+1)+iy+1]).T
 n=(N+1)*(M+1); K=np.zeros((len(ix),4,4)); B=K.copy()
 pts,weights=np.polynomial.legendre.leggauss(3); pts=(pts+1)/2;weights/=2
 for r,wr in zip(pts,weights):
  for s,ws in zip(pts,weights):
   x=a*(ix+r)/N; b=np.sqrt(1-x*x); v=(iy+s)/M; y=b+(Y-b)*v
   xr=a/N; yr=-(1-v)*x/b*xr; ys=(Y-b)/M; det=xr*ys
   f=np.array([(1-r)*(1-s),r*(1-s),r*s,(1-r)*s]); dr=np.array([-(1-s),1-s,s,-s]); ds=np.array([-(1-r),-r,r,1-r])
   gx=(dr[None,:]-yr[:,None]/ys[:,None]*ds[None,:])/xr; gy=ds[None,:]/ys[:,None]
   K+=(wr*ws*det)[:,None,None]*(gx[:,:,None]*gx[:,None,:]+gy[:,:,None]*gy[:,None,:]); B+=(wr*ws*det/y**2)[:,None,None]*f[None,:,None]*f[None,None,:]
 i=np.broadcast_to(ids[:,:,None],K.shape).ravel(); j=np.broadcast_to(ids[:,None,:],K.shape).ravel()
 K=sp.coo_matrix((K.ravel(),(i,j)),shape=(n,n)).tocsc(); B=sp.coo_matrix((B.ravel(),(i,j)),shape=(n,n)).tocsc()
 top=np.arange(M,n,M+1); inner=np.setdiff1d(np.arange(n),top); ni=len(inner)
 modes=np.r_[np.arange(1,J+1),0]; C=np.cos(np.pi*np.arange(N+1)[:,None]*modes[None,:]/N)
 T=sp.coo_matrix((np.r_[np.ones(ni),C.ravel()],(np.r_[inner,np.repeat(top,J+1)],np.r_[np.arange(ni),np.tile(np.arange(ni,ni+J+1),N+1)])),shape=(n,ni+J+1)).tocsc()
 return (T.T@K@T).tocsc(),(T.T@B@T).tocsc(),a,Y
@lru_cache(None)
def ric(k,H,J):
 if J==0:return np.array([]),np.array([])
 x=2*np.pi*H*np.arange(1,J+1); xx=x+30
 init=np.r_[-xx-.5+(4*k*k+1)/(8*xx),.5/xx]
 def f(t,u):
  z=x+t; h,he=u[:J],u[J:]; return np.r_[(z*z-k*k-h*h)/z,(-1-2*h*he)/z]
 sol=solve_ivp(f,(30,0),init,rtol=2e-9,atol=2e-10)
 assert sol.success
 return sol.y[:J,-1],sol.y[J:,-1]
class Model:
 def __init__(self,q,N,M,H,J):
  self.K,self.B,self.a,self.Y=matrices(q,N,M,H,J);self.H=H;self.J=J
 def calc(self,k):
  K,B,a,Y,H,J=self.K,self.B,self.a,self.Y,self.H,self.J
  h,he=ric(float(k),H,J); n=K.shape[0]; c=a/Y
  diag=np.zeros(n);diag[n-J-1:n-1]=c/2*(.5+h);diag[-1]=c/2
  C=K-(k*k+.25)*B-sp.diags(diag,format='csc')
  b=C[:-1,-1].toarray().ravel(); v=spsolve(C[:-1,:-1],-b); D=C[-1,-1]+b@v
  U=2j*k*c/(D+1j*k*c); R=U-1
  vv=np.r_[v,1.]; mass=abs(U)**2*(vv@(B@vv)+c/2*np.dot(he,vv[n-J-1:n-1]**2))
  delay=mass/c+R.imag/k
  residual=np.linalg.norm(C[:-1,:-1]@v+b)/(1+np.linalg.norm(b))
  return R,delay,mass/c,residual

def ref(k,H):
 return complex(mp.exp(-2j*k*mp.log(H/mp.pi))*mp.gamma(.5-1j*k)/mp.gamma(.5+1j*k)*mp.zeta(1-2j*k)/mp.zeta(1+2j*k))
if __name__=='__main__':
 for k in (.5,3.,5.):
  h,he=ric(k,1.25,3)
  for j in range(1,4):
   x=2*np.pi*1.25*j; f=lambda z: mp.besselk(1j*k,z).real
   h0=float(x*mp.diff(f,x)/f(x)); print('ric',k,j,abs(h[j-1]-h0));assert abs(h[j-1]-h0)<1e-6
 ks=np.linspace(.5,5,46); refv=np.array([ref(k,1.25) for k in ks]);out={}
 for q,N,M,H,J in [(3,24,48,1.25,0),(3,24,48,1.25,4),(3,36,72,1.25,4),(3,36,72,1.25,8),(5,36,72,1.25,4),(7,24,48,1.25,4),(7,36,72,1.25,4),(7,52,104,1.25,4)]:
  model=Model(q,N,M,H,J);v=np.array([model.calc(k) for k in ks]);out[q,N,J]=v
  print('grid',q,N,M,H,J,'R-ref',np.sqrt(np.mean(abs(v[:,0]-refv)**2)),'delay peak',max(v[:,1].real),'at',ks[np.argmax(v[:,1].real)],'flux',max(abs(abs(v[:,0])-1)),'res',max(v[:,3].real),flush=True)
  for k in (.83,2.37,4.18):
   R,d,m,e=model.calc(k);h=1e-5;fd=-np.angle(model.calc(k+h)[0]/model.calc(k-h)[0])/(2*h);print('dwell check',q,N,J,k,d,fd,abs(d-fd),flush=True);assert abs(d-fd)<1e-3*(1+abs(d))
 for q,N,J in [(3,24,4),(3,36,8),(7,24,4),(7,52,4)]:
  v=out[q,N,J];w=out[q,36,4]; print('change vs 36',q,N,J,np.sqrt(np.mean(abs(v[:,0]-w[:,0])**2)),max(abs(v[:,0]-w[:,0])))
 for N,M in [(24,48),(36,72),(52,104),(72,144)]:
  mod=Model(7,N,M,1.25,4);v=out[7,min(N,52),4][:,1].real
  peaks=np.where((v[1:-1]>v[:-2])&(v[1:-1]>v[2:]))[0]+1
  print('coarse peaks',N,[(float(ks[i]),float(v[i])) for i in peaks],flush=True)
  for i in peaks[np.argsort(v[peaks])[-2:]]:
   opt=minimize_scalar(lambda k:-mod.calc(k)[1],bounds=(ks[max(i-1,0)],ks[min(i+1,len(ks)-1)]),method='bounded',options={'xatol':1e-8}); k=opt.x;R,d,m,e=mod.calc(k)
   h=1e-6; fd=-np.angle(mod.calc(k+h)[0]/mod.calc(k-h)[0])/(2*h)
   print('peak',N,k,d,m,fd,'res',e,flush=True)
~~~

Second executed command, save first block as ps14.py and run this as ps14b.py with same BLAS environment:

~~~python
from ps14 import *
from scipy.optimize import brentq
for N,M,H,J in [(52,104,1.25,8),(52,132,1.5,4),(72,144,1.25,4),(72,144,1.25,8)]:
 m=Model(7,N,M,H,J); opt=minimize_scalar(lambda k:-m.calc(k)[1],bounds=(4.64,4.71),method='bounded',options={'xatol':1e-9}); k=opt.x; R,d,stored,e=m.calc(k); lo=brentq(lambda z:m.calc(z)[1]-d/2,4.61,k);hi=brentq(lambda z:m.calc(z)[1]-d/2,k,4.75);omega=np.sqrt(k*k+.25)
 print('fine',N,M,H,J,'k',k,'delay',d,'stored',stored,'FWHM',hi-lo,'width*height',(hi-lo)*d,'physical delay',d*omega/k,'res',e)
 for k0 in [2.4938,4.65,4.6727,4.69]:
  R,d,s,e=m.calc(k0); Rc=R*np.exp(2j*k0*np.log(H/1.25)); dc=d-2*np.log(H/1.25)
  print('matched',k0,Rc,dc)
~~~

Sources for geometry: Sage reference https://sagemath.gitlab.io/documentation/html/en/reference/modfrm_hecketriangle/sage/modular/modform_hecketriangle/readme.html ; Hecke arithmetic classification and half-plane domain as in PS9/PS13. No claim of new mathematics from the classical modular scattering formula.

RESUME HERE: PS14 resolves PS13's q7 narrow feature as actual stored-wave intensity in the numerical model, not a phase artifact. Next single experiment: independently compute complex resonance pole and residue using analytically continued exterior modes and compare a real-time pulse/ringdown against that pole and a same-energy nonresonant control; distinguish finite-frequency delay and asymptotic tail (threshold branch cut). If complex pole continuation proves too expensive, derive a controlled finite-band pulse synthesis from numerical R first. No claim of zeta modes from q7 resonance and no repeat of generic phase sweeps. Manager audit requested; BOARD.md not edited.
