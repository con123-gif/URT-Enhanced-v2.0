# PCE68 — signed cancellation of a frequency-matched quadratic daughter
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, finite-time perturbation theorem; P1/G1 OPEN. Manager audit requested, not a fundamental discovery notification. Read current AGENTS.md, BOARD P-M72 tail, CONE_ENERGY.md tail and PCE67 source at commit 2c8d81bb667cfa1909888c3e5b87893bbfeb6828 (blob acd746cfbdd457be9fab95b6155d50390a0f7aec). Manager specifically assigns temporal daughter frequencies at varied g,I. PCE67 derived spatial overlap and general Duhamel source but did not diagonalize the temporal resonance or identify its signed zero. Full historical discussions and old state/log/CI not re-read this cycle; no old queue/registry/workflow/gate edits. Separate lane.

## Signed temporal resonance
Same two-rail native equations as PCE67 (reduced time in inverse hopping units, hbar=1), with real symmetric weighted graph Laplacian L, positive rung g and inertia I. Let C=sqrt(2 density), w real unit eigenvector Lw=ell w, v real unit eigenvector Lv=h v, m=<v,w^2>. Prepare b=i eps Y w, c=C 1, q=eps w, p=0. Unlike PCE67, prepare both quadratures required for a single parent tangent normal mode. This is not spontaneous mode selection. For d=2g-ell>0 and a=g C^2/I, tangent equations for b/eps=(x+iy)w, q/eps=Q w are x'=-d y+g C Q, y'=d x, Q''=a Q-2g C y/I. A pure oscillatory mode with 0<omega<d is Q=cos(omega t), y=Y cos(omega t), x=-(omega/d)Y sin(omega t), Y=d g C/(d^2-omega^2). Its exact tangent dispersion is
(a+omega^2)(d^2-omega^2)=2dg a,
or a=omega^2(d^2-omega^2)/(d ell+omega^2). For ell>0 the second squared frequency is d^2-a-omega^2; require positive and distinct for this experiment. This does not imply stability of the entire excited uniform background.

The order-eps^2 daughter coefficient Z=<v,(c-C)/eps^2> obeys Z'=-i h Z+m[i g(C/2-Y)cos^2(omega t)+g omega Y/d cos(omega t)sin(omega t)], Z(0)=0 at this order. Decomposing the source as A0 + Aplus exp(2i omega t)+Aminus exp(-2i omega t),
A0=i g(C/2-Y)/2,
Aplus=i g(C/2-Y-omega Y/d)/4,
Aminus=i g(C/2-Y+omega Y/d)/4 = i g C (omega-ell)/(8(d+omega)).
The last equality uses Y(1-omega/d)=g C/(d+omega). Define F(k,t)=(exp(i k t)-1)/(i k), F(0,t)=t. Exact order-eps^2 solution:
Z=m exp(-i h t)[A0 F(h,t)+Aplus F(h+2omega,t)+Aminus F(h-2omega,t)].
Actual Z differs by O(eps^2) at fixed finite time by smooth dependence and parity. It has only forced 0, +/-2omega and passive -h frequencies at this order, or secular t exp(-i h t) at nonzero resonant coupling. Thus frequency matching h=2omega and a nonzero geometric overlap m are NOT sufficient for secular excitation. If h=2ell, then exact resonance implies omega=ell and Aminus=0 independently of g,I consistent with dispersion. Moreover for this geometry, near resonance the would-be resonant contribution is uniformly bounded at all times at quadratic order: |m Aminus F(2ell-2omega,t)| <= |m| g C/[8(d+omega)] for omega != ell, and zero at omega=ell. This follows by cancelling the detuning factor, not an energy positivity inequality. No nonlinear all-time bound or higher-order cancellation implied. The two bounded terms need not vanish at resonance.

Concrete geometry: 6x6 periodic square grid with weighted degree one, w proportional to cos(2pi x/6)+cos(2pi y/6), v proportional to their product, ell=1/4, h=1/2, m=1/6. The mixed daughter is symmetry allowed but its secular coefficient vanishes. A degree-one nearest-neighbor ring with n=36, w=cos(4pi j/36) normalized and v=cos(8pi j/36) normalized instead gives ell=.060307379,h=.23395556,m=.11785113, so resonance is bright. Inverse-square ring and one seeded random regular graph are alternative controls. No prime or zeta information enters.

## Executed model certificate
Local Python/SciPy/NumPy/networkx, OPENBLAS_NUM_THREADS=1, DOP853 rtol=2e-13 atol=2e-15, T=24, 481 equally spaced times, density=.01, n=36. Choose g=.8,1.1 and set I from tangent dispersion for omega=r h/2, r=.8,1,1.2. Thus intentionally tune physical resonance and detuning, no arbitrary arithmetic fit. 48 native forward integrations, eps=.001,.0005 per case, all assertions passed, maximum relative L2 daughter discrepancy 9.2373647033e-5, maximum absolute sampled energy/action/signed impulse drift 6.6613381478e-16. Six further grid integrations (four repeat prior cases and two new eps=.00025) all passed. No failed assertions. No independent CI or laboratory replay.
At eps=.0005, exact resonant coefficient magnitude |m Aminus| and measured coefficient magnitude from complex demodulated response (subtract independently predicted bounded background, project onto F, not a free frequency fit):
graph g   exact         measured
ring .8   5.7012346e-5  5.7012315e-5
ring 1.1  5.7549239e-5  5.7549169e-5
grid .8   0             4.5528866e-10
grid 1.1  0             1.4350354e-10
power .8  1.8050831e-5  1.8050932e-5
power 1.1 1.8104307e-5  1.8104417e-5
random .8 1.2471822e-5  1.2471948e-5
random 1.1 1.2499607e-5 1.2499623e-5
Grid detuned coefficient magnitudes 7.60330e-5,7.14249e-5 for g=.8 and r=.8,1.2, respectively; bounded detuned response, not a secular slope. At grid g=.8 the max residual demodulated amplitude at eps=.001,.0005,.00025 was 3.57427e-7,9.02164e-8,1.92635e-8; g=1.1 was 4.06116e-8,1.07210e-8,9.72794e-9 (numerical floor at smallest amplitude, no further scaling claim). These residuals are in units of eps^2-normalized response. Grid exact quadratic total daughter peak ~.00495 (g=.8), so disappearance concerns the secular term, not all daughter population. Finite windows and prepared modes; a single random topology, different graph dispersions, no matched isospectral controls. Material parameters and mode selection investigator-chosen without fitting, including I deliberately tuned from measured passive dispersion in this diagnostic, not a parameter-free physical selection. No new arithmetic law. No notification.

## Reproduction (main sweep and repeat)
~~~python
import numpy as np, networkx as nx
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
N=36; C=np.sqrt(.02); t=np.linspace(0,24,481)

def graph(kind):
 if kind=='grid':
  W=nx.to_numpy_array(nx.grid_2d_graph(6,6,periodic=True))/4
  x,y=np.indices((6,6)); a=np.cos(2*np.pi*x.ravel()/6); b=np.cos(2*np.pi*y.ravel()/6)
  w=a+b; v=a*b
 elif kind=='ring':
  j=np.arange(N); W=nx.to_numpy_array(nx.cycle_graph(N))/2; w=np.cos(4*np.pi*j/N);v=np.cos(8*np.pi*j/N)
 elif kind=='power':
  j=np.arange(N); r=abs(j[:,None]-j);r=np.minimum(r,N-r);W=np.zeros((N,N));W[r>0]=r[r>0].astype(float)**-2;W/=W.sum(1)[0];w=np.cos(2*np.pi*j/N);v=np.cos(4*np.pi*j/N)
 else:
  W=nx.to_numpy_array(nx.random_regular_graph(4,N,seed=681204))/4
  L=np.eye(N)-W; l,V=eigh(L); w=V[:,np.argmin(abs(l-.22))];over=abs(V.T@(w*w));over[l<1e-9]=0;v=V[:,np.argmax(over)]
 L=np.diag(W.sum(1))-W;w=w/np.linalg.norm(w);v=v/np.linalg.norm(v);ell=w@L@w;h=v@L@v;M=v@(w*w)
 assert max(np.linalg.norm(L@w-ell*w),np.linalg.norm(L@v-h*v))<1e-12 and abs(M)>1e-4
 return L,w,v,ell,h,M

def run(kind,g,r,eps):
 L,w,v,ell,h,M=graph(kind); d=2*g-ell;om=r*h/2
 a=om**2*(d*d-om**2)/(d*ell+om**2);I=g*C*C/a;other=d*d-a-om**2
 assert a>0 and other>0 and abs(other-om**2)>1e-6,(kind,g,r,ell,h,other)
 Y=d*g*C/(d*d-om*om); assert abs((a+om*om)*I-2*g*C*Y)<1e-12
 coef=np.array([1j*g*(C/2-Y)/2,1j*g*(C/2-Y-om*Y/d)/4,1j*g*(C/2-Y+om*Y/d)/4]);nus=np.array([0,2*om,-2*om]);assert abs(coef[2]-1j*g*C*(om-ell)/(8*(d+om)))<1e-12
 def F(k):
  return t.astype(complex) if abs(k)<1e-12 else np.expm1(1j*k*t)/(1j*k)
 pred=M*np.exp(-1j*h*t)*sum(z*F(h+nu) for z,nu in zip(coef,nus))
 def rhs(_,z):
  b,c,q,p=np.split(z,4);q=q.real;p=p.real;co=np.cos(q);si=np.sin(q)
  return np.r_[1j*(-L@b+g*(1+co)*b)+g*si*c,1j*(-L@c+g*(1-co)*c)-g*si*b,p/I,g*si*(abs(c)**2-abs(b)**2)-2*g*co*np.imag(c.conj()*b)]
 z0=np.r_[1j*eps*Y*w,np.full(N,C),eps*w,np.zeros(N)]
 sol=solve_ivp(rhs,(0,t[-1]),z0,t_eval=t,method='DOP853',rtol=2e-13,atol=2e-15);assert sol.success
 b,c,q,p=np.split(sol.y,4);q=q.real;p=p.real
 obs=v@(c-C)/eps**2;err=np.linalg.norm(obs-pred)/np.linalg.norm(pred)
 H=np.sum((b.conj()*(L@b)+c.conj()*(L@c)).real-g*np.cos(q)*(abs(b)**2-abs(c)**2)+2*g*np.sin(q)*np.imag(c.conj()*b)+p*p/(2*I),axis=0);A=np.sum(abs(b)**2+abs(c)**2,axis=0);J=np.sum((c.conj()*b).real-p,axis=0)
 drift=max(np.max(abs(x-x[0])) for x in [H,A,J]);assert drift<1e-9 and err<.002,(kind,g,r,eps,err,drift)
 bg=M*np.exp(-1j*h*t)*sum(z*F(h+nu) for z,nu in zip(coef[:2],nus[:2])); demod=np.exp(1j*h*t)*(obs-bg);kernel=F(h-2*om)
 est=np.vdot(kernel,demod)/np.vdot(kernel,kernel); exact=M*coef[2]; fiterr=abs(est-exact)
 assert fiterr<2e-5,(kind,g,r,eps,fiterr)
 return dict(ell=ell,h=h,I=I,omega=om,overlap=M,slope=abs(exact),measured=abs(est),error=err,drift=drift,peak=max(abs(obs)),demod_peak=max(abs(demod)))

if __name__=='__main__':
 rows=[]
 for kind in ['ring','grid','power','random']:
  for g in [.8,1.1]:
   for r in [.8,1,1.2]:
    for eps in [.001,.0005]:
     z=run(kind,g,r,eps);rows.append(z)
     if eps==.0005: print(kind,g,r,{k:float(f'{v:.8g}') for k,v in z.items()},flush=True)
 print('NATIVE',len(rows),'maxerr',max(z['error'] for z in rows),'maxdrift',max(z['drift'] for z in rows))
 for g in [.8,1.1]:
  for eps in [.001,.0005,.00025]: print(g,eps,run('grid',g,1,eps))
~~~

## Physical discriminator and resume
Independently measure passive Laplacian bands and parent rotor-wave frequency/quadratures, prepare a small single parent and scan inertia across daughter resonance. Compare cross-direction daughter in square grid with doubled momentum in ring. Look for bounded rather than secular envelope despite nonzero spatial overlap and exact frequency matching, after removing the independently calibrated bounded background. Amplitude scaling and time-window controls separate quadratic cancellation from higher-order leakage. This rejects the claim that resonance+positive energy+spatial overlap suffice for second-order energy accumulation in this model, not a general theorem for physical media. Next: determine whether the cancellation persists in a genuine two-parent interaction with distinct ell and omega, and compare sum/difference triads under independently varied materials; if a complete on-shell vertex is proportional to a dispersion defect, investigate physical implications before any arithmetic comparison. Manager independently audit. Previous evidence untouched.
