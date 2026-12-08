# I153 — negative-energy localization in scale-stabilized reciprocal waves
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic result; manager audit requested. P1/G1 OPEN.

Preflight: root AGENTS a45bff80, CONTINUITY 61459cfd, BOARD M154 blob 29a47f58cce39a0404a3b53b2a78837c690d9af4, I152 a72d2150, MANUSCRIPT b6240b0c, OBLIGATIONS 17ce87fa. M154 explicitly assigns superthreshold cross-attractive noncubic waves; I149 critical scalar clock, I150 saturation, I151 vector expansion, I152 coercive aperture bound, M9 prepared soliton and PCE141 cubic-quintic scale covariance (as cited by I150) distinguish this question. This is a uniform lower bound on an observable of unprepared negative-energy waves, not a prepared soliton, collapse claim, or scale-covariance-only argument. Earlier full transcripts, auxiliary specialist records and unrelated Cathedral state/log/CI not comprehensively retrieved; no literature novelty claim. No zeta, primes or URT inputs.

## Governing law and falsifiable concentration prediction
Take equal positive diffraction D, attractive reciprocal cubic cross coefficient h_phys>0 and repulsive self quintic b_phys>0, i u_j,t=-(D/2) Delta u_j-h_phys rho_other u_j+b_phys rho_j^2 u_j, rho_j=|u_j|². Units [D]=length²/time, [h_phys]=1/(time*density), [b_phys]=1/(time*density²). Independent reference coefficients h0,b0 give density h0/b0, time b0/h0², length sqrt(D b0)/h0. In these units the governing equation is i u_j,t=-Delta u_j/2-h rho_other u_j+b rho_j²u_j, with ratios h=h_phys/h0, b=b_phys/b0. The calibrated reference h=b=1 is a nondimensionalization, not a universal physical rate. Any emergent temporal frequency is the dimensionless frequency times h0²/b0; changing materials changes the conversion even at matched dimensionless initial state. No spectrum selected by this covariance.

For smooth finite-energy solutions on R², each M_j=int rho_j and H=K-h O+(b/3)int(rho1³+rho2³) are conserved, K=sum ||grad u_j||²/2, O=int rho1 rho2. M=M1+M2, R=rho1+rho2. Pointwise rho1rho2<=R²/4, rho1³+rho2³>=R³/4. Thus potential density >= -h R²/4+b R³/12 >= -3h² R/(16b), by completing the square R*(b/12)*(R-3h/(2b))². Consequently K<=Kmax=H+3h² M/(16b) for all regular times. If H<0 then O>=|H|/h and int R²>=4|H|/h. This does not imply finite-time collapse; the quintic controls kinetic energy and the conclusion is conditional on regularity over the interval considered.

Here is an explicit spatial discriminator stronger than a global inverse participation bound. Partition R² into disjoint axis-aligned squares Q of any fixed side ell>0; m_Q=int_Q R and m_*=sup_Q m_Q. Set w=sqrt(R), with weak |grad w|²<=sum |grad u_j|² (pointwise Cauchy, approximating at zeros). For f=w² in Q, f(x,y)<=ell^-1 int_line f + int_line |f_x|, similarly for y (average the fundamental theorem estimate over starting points). Multiplying the two bounds and integrating yields int_Q f² <= (m_Q/ell+2 sqrt(m_Q k_x))(m_Q/ell+2 sqrt(m_Q k_y)), where k_i=int_Q |partial_i w|². By product <= square of mean, (a+c)²<=2a²+2c², and (sqrt(k_x)+sqrt(k_y))²<=2(k_x+k_y), this is <=2 m_Q²/ell²+4m_Q(k_x+k_y). Sum over squares, using int |grad w|²<=2K, to obtain int R²<=m_* (2M/ell²+8K). For H<0 the exact lower envelope is therefore

m_* >= 4|H|/[h(2M/ell²+8Kmax)] > 0.

The positive supremum is attained since the square masses are summable. A disk of radius ell/sqrt(2) centered at the maximizing tile contains at least this mass. Holds uniformly in time and for every fixed ell as long as the regular solution exists; for a global regular solution complete vanishing in every moving fixed-size aperture is impossible. Different tiles can maximize at different times: no single persistent packet, bounded centroid, coherent binding, spectral line, or actual asymptotic soliton is proved. Negative H is sufficient, not necessary; positive H does not establish escape. The contrast with I152 is exact: a sufficient cubic coercive regime forces every fixed-size moving aperture to empty asymptotically, whereas independently calibrated quintic stabilization plus negative energy forces some aperture to remain occupied. No H=0 preparation, preformed soliton, arithmetic or fitted parameters. Initial mass and material coefficients selected for a negative-energy example; not a spontaneous universal threshold.

Bench discriminator: independently measure diffraction, both nonlinear coefficients and launch field (including phases), calculate H and M; record maximal action in translated or tiled fixed-size apertures along propagation. Negative H predicts nonvanishing maximum under lossless ideal dynamics, even if a large rms radius grows; a measured violation beyond calibration and truncation error falsifies the model. Compare reversed and absent cross attraction, doubled quintic, randomized smooth phase, tapered power-law envelope at identical component masses. A separate physical test of frequency covariance would rescale h0,b0 and D while keeping dimensionless initial field fixed; no frequency measurement this run. Dissipation, nonlocal response, unequal diffraction, finite aperture and saturation beyond quintic model limit validity.

## Executed local certificate
NumPy FFT symmetric split-step in periodic square, T=4, each M_j=16, unchirped unequal Gaussian widths 3 and 3.3 (random control adds smooth phase). h,b profiles (1,1), (-1,1), (0,1), (1,2), random (1,1), power (1,1). 12 final trajectories, two resolutions per profile, all final assertions passed. Fine results (H, Kmax, predicted tile lower bound, minimum sampled maximum tile mass, final max tile mass, minimum overlap, maximum K):
- Gaussian attractive: -1.51527090,4.48472910,.151991299,6.87950892,6.97433168,4.09689949,1.90913847.
- Reversed: 6.67852808,6.67852808,0,5.10539985,5.10539985,2.10529078,4.35764257.
- No cross: 2.58162859,2.58162859,0,6.15622096,6.15622096,2.83809483,2.17385924.
- Doubled quintic: -.557150112,2.44284989,.0946616601,6.72477547,6.72477547,3.53403459,1.72408502.
- Random phase: -1.36042374,4.63957626,.132347851,6.87950892,8.40280039,4.09689949,2.29590273.
- Tapered power: -1.42469747,4.57530253,.140355916,6.27950879,6.43399828,3.39433663,1.48960784.
Fine max abs mass/H drift 3.94528854e-12/7.11775827e-6, max sampled edge mass 4.27316437e-8. Native final variance 301.890741 vs reversed 554.439254; no asymptotic inference. First grid comparison failed because left-edge sampling changed effective tile centering (.218 max tile mismatch >.08); corrected to midpoint sampling on both grids. Then power case failed edge leakage (.000147488>2e-5), increased box with same dx pairs and reran all 12 without relaxing tolerances. Controls match action, not energy. One seed, selected launch and constitutive law, finite observation windows, joint space/time refinement, one solver, periodic approximation, no independent laboratory/CI or spectrum measurements. Lower bound conservative; finite-time data do not establish global regularity.

Replay (executed final script, OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from numpy.fft import fft2,ifft2,fftfreq
rng=np.random.default_rng(153); phase=rng.uniform(0,2*np.pi,(2,3))
def run(N,dt,profile,h,b):
 L=36. if profile=="power" else 24.;dx=2*L/N;x=(np.arange(N)+.5)*dx-L;X,Y=np.meshgrid(x,x,indexing='ij');r2=X*X+Y*Y;k=2*np.pi*fftfreq(N,dx);kx=k[:,None];ky=k[None,:];T=4.;steps=round(T/dt);dt=T/steps
 us=[]
 for j in range(2):
  w=3.+.3*j
  v=np.exp(-r2/(2*w*w)) if profile!='power' else (1+r2/(4*w*w))**-2*np.exp(-r2/(16*w*w))
  v=v.astype(complex)
  if profile=='random':v*=np.exp(.25j*sum(np.cos((m*X+n*Y)/w+p) for (m,n),p in zip([(1,0),(0,1),(1,1)],phase[j])))
  v*=np.sqrt(16/(dx*dx*np.sum(abs(v)**2)));us.append(v)
 u=np.array(us);lin=np.exp(-.5j*(kx*kx+ky*ky)*dt)
 def obs():
  r=abs(u)**2;M=dx*dx*np.sum(r,axis=(1,2));f=fft2(u,axes=(-2,-1));K=dx*dx*np.sum((kx*kx+ky*ky)*abs(f)**2)/(2*N*N);over=dx*dx*np.sum(r[0]*r[1]);V3=b/3*dx*dx*np.sum(r**3);H=K-h*over+V3;R=r.sum(axis=0)
  nt=int(2*L/4);tile=R.reshape(nt,N//nt,nt,N//nt).sum(axis=(1,3))*dx*dx
  edge=dx*dx*np.sum(R[r2>(.8*L)**2]);I=dx*dx*np.sum(R*r2);return M,K,over,V3,H,tile.max(),edge,I
 m,K,o,v,H,ap,edge,I=obs();M=m.sum();Kmax=H+3*max(h,0)**2*M/(16*b) if b>0 else np.nan;bound=4*max(-H,0)/(h*(2*M/16+8*Kmax)) if H<0 and h>0 and b>0 else 0.;errM=errH=edgeMax=0.; minap=ap;mino=o;maxK=K;last=ap
 for i in range(steps+1):
  if i%20==0 or i==steps:
   m1,K,o,v,e,ap,edge,I=obs();errM=max(errM,max(abs(m1-m)));errH=max(errH,abs(e-H));edgeMax=max(edgeMax,edge);minap=min(minap,ap);mino=min(mino,o);maxK=max(maxK,K);last=ap
  if i==steps:break
  r=abs(u)**2;u*=np.exp(-.5j*dt*(-h*r[::-1]+b*r*r));u=ifft2(lin*fft2(u,axes=(-2,-1)),axes=(-2,-1));r=abs(u)**2;u*=np.exp(-.5j*dt*(-h*r[::-1]+b*r*r))
 assert errM<1e-9 and errH<2e-4 and edgeMax<2e-5,(N,profile,h,b,errM,errH,edgeMax)
 if H<0 and b>0:assert minap>=bound-1e-8 and mino>=-H/h-1e-8 and maxK<=Kmax+1e-8
 return np.array([H,Kmax,bound,minap,last,mino,maxK,errM,errH,edgeMax,I])
profiles=[('gauss',1.,1.),('gauss',-1.,1.),('gauss',0.,1.),('gauss',1.,2.),('random',1.,1.),('power',1.,1.)]
for p in profiles:
 n1,n2=(216,288) if p[0]=="power" else (144,192);a=run(n1,.02,*p);b=run(n2,.01,*p);assert max(abs(a[[0,3,4,5,6]]-b[[0,3,4,5,6]]))<.08,(p,a,b); print(p,repr(b),flush=True)
~~~

RESUME HERE: manager audit pointwise polynomial, square inequality, dimensional units, conditional scope, and contrast I152. I107 pending. Next distinct physical discriminator: does a localized negative-energy wave have a reproducible internal temporal spectrum under independent changes in launch energy/shape and material scaling, without imposing any arithmetic targets? Avoid assuming a stationary soliton or that aperture occupation implies coherent oscillation. No routine notification.
