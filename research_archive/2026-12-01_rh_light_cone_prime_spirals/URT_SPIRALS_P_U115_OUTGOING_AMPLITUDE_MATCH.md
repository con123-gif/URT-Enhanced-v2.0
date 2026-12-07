# P-U115 — angularly resolved outgoing-wave matching
2026-12-07. Scoped numerical investigation; PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. Manager handoff. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI 1e872e20 (PASS on unrelated cd8d7ed), BOARD 84860041 M128 retains screened nonlocal orbital rotation lane. U114 968cc342 retrieved directly, including full replay. U113–114 establish failed persistence/domain convergence, not an infinite-plane no-go. This session follows U114's explicitly assigned outgoing matching rather than a new root sweep. Historical duplicate search incomplete; no priority claim. Native gates/registry/protected workflows unchanged. 

Hypothesis: a finite-square rotating nonlinear wave root could be a true confined state if its independently produced nonlinear source has vanishing on-shell amplitudes in all open angular channels. Test the actual U114 sources, not an assumed zeta spectrum. Units as U114 (length L0, time m_phys L0^2/hbar, energy hbar^2/(m_phys L0^2)). For H=-laplacian/2+V and angular index m, the equation is (d_r²+r^-1 d_r-m²/r²+k_m²)f_m=S_m, k_m²=2(mu+Omega*m), S_m=2(V psi)_m. Fourier coefficient uses 1/(2pi) normalization. For compact S, regular origin and purely outgoing exterior give f_m=A_m H_m^(1)(k_m r) outside source, A_m=pi/(2i) integral_0^infty J_m(k_m r) S_m(r) r dr, by the Wronskian 2i/(pi r). The outward norm current is 2pi r Im(conj(f_m) f_m')=4|A_m|². Physical rate is this dimensionless norm per L0-time unit (hbar/(m_phys L0²)); energy rate for free outgoing mode multiplies by its inertial energy hbar² k_m²/(2m_phys L0²). No net radial contribution from the rotating-frame angular derivative. The two inversion-related components have equal flux magnitudes; numbers below are for ONE component. Nonradiating compact sources can exist even in open channels: choose S=(radial Laplacian+k²)g with localized g; integration by parts gives zero on-shell overlap if boundary terms vanish. Analytic Gaussian controls g=r^m exp(-r²/2), S=g gives integral k^m exp(-k²/2), S=(k²-2(m+1)+r²)g gives zero. Gaussian not exactly compact but tails negligible at tested apertures. This is conventional outgoing Green-function physics, not a new universal law.

Executed locally in container, NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/u115.py, final exit 0. Reproduced U114 N49,65 B16 roots (both solver success False at iteration cap, normalized residuals 1.36684231509e-8, 1.22276087677e-9, mu=-.26108831006,-.26138176250). Constructed polar Fourier coefficients from their actual nonlinear source using cubic interpolation on 256 angles, radial samples spaced .005; applied smooth cutoff over one unit ending r=5,6,7. This deliberately freezes/truncates the source: outgoing solution is NOT a self-consistent new nonlinear state. Tested all open positive m<=8 at five angular frequencies for both source grids, 30 source/frequency/cutoff profiles, golden and sqrt2 frequency division, factor-two division, seeded random scalar frequency. These are kinematic frequency controls holding the source and mu fixed, not new equilibria or true golden/power-law spirals. 

Independent radial solve of u=sqrt(r) f on [0,R] with u(0)=0, second-order finite differences, outgoing Robin derivative u'/u=1/(2R)+k H'_m(kR)/H_m(kR), or independent absorbing exterior (positive imaginary k² beyond r=9, Dirichlet at far boundary). Measured amplitude and norm flux at r=8. Eight analytic radiating/nonradiating radial controls, 30 radial solves of U114 source for m=2,3,4,5,8 at cut=6 using R=12/h=.04, R=18/h=.02, R=40/h=.01 with absorber. All final numerical guards passed. Independent amplitudes (complex) checked to 1.5% relative with floor 1e-10; flux to 3% relative with floor 1e-20. Actual maximum magnitude relative disagreement .00182902 and maximum flux relative disagreement .00157218. Analytic radiating |A|=.73000463369, finest measured .7299700, flux 2.13139364. Analytic nonradiating overlap <2.21e-10 and measured residual flux drops from 1.3846e-8 at h=.04 to 5.4034e-11 at h=.01. Initial execution matched only m2,3 and used weak absolute-floor guard; final replay expanded to dominant m4,5,8 and tightened guard, exit 0.

Total outgoing norm flux for truncated open m<=8, baseline 49-grid cut 5/6/7: 2.52081e-5,5.21299e-5,5.72772e-5; refined 65-grid: 1.49715e-5,2.70851e-5,2.98717e-5. At cut6, m4 contributes 2.06227e-5/2.41289e-5, m5 2.95686e-5/3.95921e-7, m8 1.93859e-6/2.56028e-6, m2 and m3 <=2.74e-14. Near-suppressed low open harmonics are not evidence of full cancellation. Strong m5 grid sensitivity and m4/m8 dominance could reflect square boundary anisotropy; no claim of nonzero infinite-plane leakage. At cut6 across 49/65 grids, golden 1.03485e-5/5.30115e-6; sqrt2 1.91513e-5/9.82169e-6; factor-two 2.90306e-6/1.45255e-6; random Omega=.18748931584, 3.02162e-5/1.55069e-5. Golden not singled out; slower rotation generally suppresses these tested fluxes. Source cutoff and original grid influence exceed radial solver discrepancy. No autonomous radiation-reaction experiment, closed-system conservation replay or laboratory/independent CI verification. Missing m>8, noncompact tail and self-consistent outgoing feedback; no exact localized-state existence or exclusion. No logarithmic or arithmetic spectrum or RH physical law established.

Physical prediction: for a calibrated prepared rotating envelope, independently measure mu/Omega and angular source profile; exterior outgoing norm currents at wavenumber k_m/L0 are predicted by the source Hankel overlap rather than by channel openness alone. A source with vanishing overlap has no free outgoing field in that channel even when k_m²>0. Experimental norm normalization and finite-aperture/source error must be calibrated. 

## Executed replay
Run with OPENBLAS_NUM_THREADS=1 python u115.py.
~~~python
import numpy as np
from scipy.special import jv,hankel1,h1vp
from scipy.integrate import simpson
from scipy.sparse import lil_matrix,diags
from scipy.sparse.linalg import spsolve,LinearOperator
from scipy.fft import fft2,ifft2,fftfreq
from scipy.optimize import root
from scipy.ndimage import map_coordinates

def radial(m,k,R,h,source,cap=False):
 n=round(R/h);r=np.linspace(0,R,n+1);h=r[1];x=r[1:];s=source(x)
 diag=k*k-(m*m-.25)/x**2-2/h**2+0j
 if cap: diag+=1j*4*np.maximum((x-9)/(R-9),0)**3
 A=diags([np.ones(n-1)/h**2,diag,np.ones(n-1)/h**2],[-1,0,1],format='lil',dtype=complex);b=np.sqrt(x)*s
 A[-1,:]=0;b[-1]=0
 if cap:A[-1,-1]=1
 else:
  D=.5/R+k*h1vp(m,k*R)/hankel1(m,k*R)
  A[-1,-3:]=[1/(2*h),-2/h,3/(2*h)-D]
 u=spsolve(A.tocsc(),b);i=round(8/h)-1;f=u[i]/np.sqrt(x[i]);amp=f/hankel1(m,k*x[i]);I=simpson(jv(m,k*r)*source(r)*r,x=r);exact=np.pi/(2j)*I
 flux=2*np.pi*np.imag(np.conj(u[i])*(u[i+1]-u[i-1])/(2*h));return exact,amp,flux

def seed_root(N,B,om,q=1,seed=None,sep=2.06715864,width=2.04210797):
 a=B/N;x=(np.arange(N)-N//2)*a;X,Y=np.meshgrid(x,x);k=2*np.pi*fftfreq(N,a);KX,KY=np.meshgrid(k,k);K2=KX**2+KY**2;K=(1+K2)**(-q);P=8.
 if seed is not None:
  c=np.random.default_rng(seed).uniform(-.25,.25,4);K*=np.exp(sum(c[i]*np.cos((i+1)*np.sqrt(K2)) for i in range(4)))
 idx=(2*(N//2)-np.arange(N))%N
 def invp(z):return z[np.ix_(idx,idx)]
 def sym(z):return (z+np.conj(z[idx,:]))/2
 def unpack(v):return v[:-1].reshape(2,N,N)[0]+1j*v[:-1].reshape(2,N,N)[1],v[-1]
 def pack(z,m):return np.r_[z.real.ravel(),z.imag.ravel(),m]
 def op(z):
  f=fft2(z);lz=-1j*(X*ifft2(1j*KY*f)-Y*ifft2(1j*KX*f));V=-ifft2(K*fft2(abs(z)**2+abs(invp(z))**2)).real
  return ifft2(.5*K2*f)+V*z-om*lz,V
 z=np.sqrt(P/np.pi)/width*np.exp(-((X+sep/2)**2+Y*Y)/(2*width**2)-1j*om*sep/2*Y);z=sym(z);z*=np.sqrt(P/(np.sum(abs(z)**2)*a*a));mu=np.vdot(z,op(z)[0]).real*a*a/P
 def f(v):
  z,m=unpack(v);s=sym(z);r=op(s)[0]-m*s;return pack(sym(r)+(z-s),(np.sum(abs(s)**2)*a*a-P)/(2*P))
 def pre(v):
  z,m=unpack(v);return pack(ifft2(fft2(z)/(.5*K2+.4)),m)
 M=LinearOperator((2*N*N+1,)*2,matvec=pre,dtype=float)
 sol=root(f,pack(z,mu),method='krylov',options={'maxiter':240,'fatol':1e-10,'jac_options':{'inner_M':M,'inner_maxiter':60},'line_search':'armijo'})
 z,m=unpack(sol.x);H,V=op(z);res=np.linalg.norm(H-m*z)*a/np.sqrt(P);print('root',N,B,om,q,seed,sol.success,res,m,flush=True)
 return z,V,m,a

def polar_source(z,V,a,m,cut):
 r=np.linspace(0,7.8,1561);th=np.arange(256)*2*np.pi/256;X=r[:,None]*np.cos(th);Y=r[:,None]*np.sin(th);c=np.array([Y/a+z.shape[0]//2,X/a+z.shape[0]//2]);s=2*V*z
 vals=map_coordinates(s.real,c,order=3)+1j*map_coordinates(s.imag,c,order=3);s=(vals*np.exp(-1j*m*th)).mean(axis=1)
 w=np.clip((cut-r)/1.,0,1);s*=w*w*(3-2*w)
 def source(x):return np.interp(x,r,s.real,right=0)+1j*np.interp(x,r,s.imag,right=0)
 return source

def main():
 k=.8;m=2;g=lambda r:r**m*np.exp(-r*r/2)
 for name,s in [('radiating',g),('nonradiating',lambda r:(k*k-2*(m+1)+r*r)*g(r))]:
  for R,h,cap in [(12,.04,False),(18,.02,False),(30,.02,True),(40,.01,True)]:
   ex,a,j=radial(m,k,R,h,s,cap);print('analytic',name,R,h,cap,ex,a,j,flush=True)
   assert abs(ex-(np.pi/(2j)*k**m*np.exp(-k*k/2) if name=='radiating' else 0))<1e-7
   assert abs(a-ex)<(.012 if cap else .002)
 # Baseline and refined actual U114 source; controls use its held nonlinear source with altered rotation to isolate channel kinematics.
 for N in [49,65]:
  om=.23401968;z,V,mu,a=seed_root(N,16,om)
  assert np.isfinite(mu)
  for label,o in [('base',om),('golden',om/((1+np.sqrt(5))/2)),('sqrt2',om/np.sqrt(2)),('power',om/2),('random',om*np.random.default_rng(115).uniform(.45,.95))]:
   for cut in [5.,6.,7.]:
    flux=0.;fs=[]
    for m in range(1,9):
     if mu+o*m<=0:continue
     k=np.sqrt(2*(mu+o*m));s=polar_source(z,V,a,m,cut);r=np.linspace(0,8,1601);ex=np.pi/(2j)*simpson(jv(m,k*r)*s(r)*r,x=r);flux+=4*abs(ex)**2;fs.append((m,4*abs(ex)**2))
     if label=='base' and cut==6 and m in [2,3,4,5,8]:
      for R,h,cap in [(12,.04,False),(18,.02,False),(40,.01,True)]:
       e,b,j=radial(m,k,R,h,s,cap);print('match',N,m,R,h,cap,abs(e),abs(b),j,4*abs(e)**2,flush=True);assert abs(e-b)<.015*max(abs(e),1e-10); assert abs(j-4*abs(e)**2)<.03*max(4*abs(e)**2,1e-20)
    print('source',N,label,o,cut,flux,fs,flush=True)
if __name__=='__main__':main()
~~~

Manager handoff / RESUME HERE: outgoing diagnostic validated for frozen source, but U114 root grid/domain sensitivity unresolved and m4/m8 likely require a rotationally invariant polar nonlinear core. Do not repeat generic Cartesian roots or frozen frequency sweeps. Next distinct experiment: construct a self-consistent radial single-angular-harmonic two-component stationary state with independently generated chemical potentials, then compute the first angular symmetry-breaking perturbation and compare closed and outgoing channels. This follows U114 fallback and separates genuine phase exchange from square anisotropy. No user notification: no substantial new physical discovery or decisive falsification of the broad hypothesis. Existing schedules and evidence unchanged.
