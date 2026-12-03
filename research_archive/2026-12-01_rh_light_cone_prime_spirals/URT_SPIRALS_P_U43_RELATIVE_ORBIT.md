# P-U43 — autonomous relative optical orbit and pitch discriminator — 2026-12-03

Manager handoff; P1/G1 OPEN. Read U40, U41 independent replay f8eac0c0878cb4c8d44bf9f875f03eefee3ce7f8, current U42 dipole work (already performed, not duplicated), root AGENTS/state/log/protocol/continuity and BOARD M48 tail. Current manager assignment returns this lane to reciprocal nonlocal refractive geometry with independent orbital motion, not imposed pitch; comply rather than duplicate U42. Prior U32–37 optical work covered wavelength selection, counterrotating internal waves, stationary spectra and radial stationary obstruction. New specific observable is relative centroid orbit versus independently measured interaction kernel, with longer propagation and handedness controls. Archive search incomplete; no protected files or schedules altered. Separate Cathedral CI failure reported in leading log (run 47154714453, research timeout, sharding fix noted); not evidence about this lane.

## Hypothesis, dynamics and physical prediction

Can independently evolving self-guided optical envelopes generate constant logarithmic relative pitch without forcing a spiral? In normalized paraxial units (propagation coordinate z, not physical relativistic time), two incoherent distinguishable envelopes obey i d_z psi_i = -Delta psi_i/2 - (K*rho_i + g K*rho_j) psi_i, rho=|psi|², K real even isotropic normalized response, g reciprocal. Conserved H = sum integral |grad psi_i|²/2 - sum integral rho_i(K*rho_i)/2 - g integral rho_1(K*rho_2). Individual powers P_i conserved. Exact infinite-plane centroid relations P_i R_i'=p_i=integral Im(psi_i* grad psi_i); p_1'=g integral rho_1 grad(K*rho_2), p_2'=-p_1' by oddness of grad K; self force vanishes. Total transverse momentum conserved, total orbital+internal angular momentum conserved on full plane by rotation symmetry, not exact on square periodic torus. No angular momentum conservation asserted for the relative centroids alone: deformable beams exchange orbital/internal momentum. Energy and power are propagation invariants, not an experimental physical-energy budget.

Useful independent conditional prediction: for rigid centroids with central relative acceleration a_r and constant specific orbital angular momentum h=r² theta', a logarithmic orbit r=r0 exp(beta theta) requires a_r=-(1+beta²)h²/r³. Derivation r'=beta h/r, r''=-beta²h²/r³ and a_r=r''-r theta'^2. Therefore exact nonzero constant pitch over a radial range needs inverse-cube acceleration over that range in this reduction; even if a_r=-C/r³, beta²=C/h²-1 varies with independently prepared h, not golden by necessity. Extended beams need not obey rigid reduction; finite Gaussian/exponential response is not scale-free. Golden quarter-turn pitch magnitude ln(phi)/(pi/2)=0.30635... is a post hoc comparison only. No imposed arithmetic amplitudes, prime weights, zeta frequencies or golden pitch. The uncoupled ballistic reference r=sqrt(36+(.4z)²) predicts 14.13648 at z=32; not a logarithmic orbit despite positive fitted slope.

## Executed local experiment

10 full two-envelope split-step Fourier evolutions (7 short, 3 expanded-box longer), NumPy/SciPy in local container. Start two separately relaxed beams at x=±3, y=0 with opposite transverse tilts ±v in y. Finite imaginary-time preparation (not exact stationary solve). g=.7, P=15, response width 1.5, Gaussian, exponential response, and one seeded mixture of both (not a statistical ensemble). No external trajectory, no prescribed relative phase pattern beyond the initial tilts. Compare zero cross coupling, reverse handedness, higher tilt, alternative kernel, and resolution. Circular means estimate positions; widths use ordinary Cartesian distances and become unreliable near periodic seams. Fit log separation against unwrapped polar angle, quantify residual and local pitch quantiles. Near centroid overlap angle is ill-conditioned: exclude r<.6 for local pitch only; full-fit statistics in overlapping cases are diagnostic, not reliable physical pitch estimates.

Receipt columns: N,dt,g,kernel (0 Gaussian,1 exponential,2 mixture),v,seed,T,L, final separation, net angle, fitted pitch, log-fit RMS, local pitch 10/50/90 percentile, relative H error, angular diagnostic drift, maximum edge mass fraction:
~~~text
96 .08 .7 0 .20 0 32 40 1.649349 3.819555 -.385675 .075914 [-.544665,-.290139,-.024091] .000164101 .003035 .000852
128 .04 .7 0 .20 0 32 40 1.649426 3.819657 -.385660 .075913 [-.544659,-.290105,-.024090] .000041055 .003029 .000792
96 .08 0 0 .20 0 32 40 14.136476 1.132460 .801758 .081765 [.223975,1.066608,1.909285] .000004658 .00000464 .00000283
96 .08 .7 1 .20 0 32 40 4.767625 2.087359 -.098915 .026781 [-.269616,-.084024,-.000398] .000008802 .001970 .001136
96 .08 .7 2 .20 43 32 40 9.330363 1.578965 .270613 .045651 [.064626,.279241,.729150] .000028491 .000529 .000163
96 .08 .7 0 -.20 0 32 40 1.649349 -3.819555 .385675 .075914 [.024091,.290139,.544665] .000164101 .003035 .000852
96 .08 .7 0 .32 0 32 40 17.544415 1.541717 .735363 .116817 [.206447,1.072575,2.233338] .000058155 .003947 .001401
160 .08 .7 0 .20 0 80 64 2.396130 5.379809 -.338953 .529362 [-.956714,-.299807,1.164793] .000164545 .373849 .026909
160 .08 .7 1 .20 0 80 64 2.106791 3.075314 -.503979 .520039 [-1.396095,-.141830,1.136642] .000025409 .067685 .005929
160 .08 .7 2 .20 43 80 64 22.992407 2.131829 .671581 .181170 [.126560,1.209009,2.694170] .000028491 .001607 .000124
~~~
All ten assertions passed (H error <.002, total momentum absolute discrepancy <1e-7, power relative discrepancy <1e-8). Actual max H error 1.64546e-4, max momentum discrepancy 1.8283e-10, max power relative discrepancy 2.18e-13. Preparation residual 0.00112–0.00282; not a converged stationary solution. Short baseline refinement confirms final r and pitch to ~8e-5 and 1.55e-5 absolute. Both preparation and cross-response vary with material, so the material control is not matched on initial width. Gaussian and exponential long cases approach r_min=.05216 and .54499 respectively, with strong beam deformation (Gaussian width estimate 10.57 vs initial 2.096) and angular diagnostic drift 37.4% / 6.77%; explicitly reject these as reliable isolated-plane late-time angular trajectories, retain as finite-torus overlap/radiation warnings. No inference of indefinite capture or scattering from finite propagation. Even short baseline is not a constant-pitch spiral: local pitch varies broadly and reverses handedness under tilt reversal. Mixture and higher initial tilt yield outward motion over the tested window. Mixture fitted slope superficially near golden magnitude at z=32, but changes from .2706 to .6716 by z=80 and is not stable in the local pitch observable. No generated logarithmic frequency spectrum, RH/golden interaction, arithmetic evidence, causal material response or empirical validation. The Gaussian, exponential, random mixture, P, g, tilts, separations, grid and measurement windows are investigator choices. Not a new physical law or decisive broad falsification. First attempt to start container streaming job failed before script creation; reran synchronously, no lost accepted trajectories.

Related optical orbit physics already established: experimental long-range soliton capture into circular spiraling orbits, https://www.nature.com/articles/nphys445 ; central-force/Binet modeling of nonlocal optical solitons https://doi.org/10.1103/PhysRevA.97.013817 . These are background, not validation of the present kernels or claims.

## Reproduction
Executed local Python (first seven and last three in separate commands, combined entry point below). OPENBLAS_NUM_THREADS=1 python u43.py. Exact dynamics and diagnostics:
~~~python
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq

def run(N=128,dt=.04,g=.7,kind=0,vel=.20,seed=0,T=32,L=40):
 dx=L/N; x=(np.arange(N)-N//2)*dx; X,Y=np.meshgrid(x,x,indexing='ij'); KX,KY=np.meshgrid(2*np.pi*fftfreq(N,dx),2*np.pi*fftfreq(N,dx),indexing='ij'); K2=KX*KX+KY*KY; P=15; sig=1.5
 rng=np.random.default_rng(seed)
 if kind==0: K=np.exp(-sig**2*K2/2)
 elif kind==1: K=(1+sig**2*K2)**(-1.5)
 else:
  a=rng.uniform(.2,.8); s=rng.uniform(.7,1.3,2)*sig; K=a*np.exp(-s[0]**2*K2/2)+(1-a)*(1+s[1]**2*K2)**(-1.5)
 conv=lambda rho:ifft2(K*fft2(rho)).real
 norm=lambda p:dx*dx*np.sum(abs(p)**2)
 p=np.exp(-(X*X+Y*Y)/3); p*=np.sqrt(P/norm(p)); it=.04; damp=np.exp(-it*K2/4)
 for _ in range(800):
  p=ifft2(damp*fft2(p)); p*=np.exp(it*conv(abs(p)**2)); p=ifft2(damp*fft2(p)); p*=np.sqrt(P/norm(p))
 H=.5*ifft2(K2*fft2(p))-conv(abs(p)**2)*p; mu=(np.vdot(p,H)/np.vdot(p,p)).real; res=np.sqrt(norm(H-mu*p)/P)
 u=ifft2(fft2(p)*np.exp(-3j*KX))*np.exp(1j*vel*Y); v=ifft2(fft2(p)*np.exp(3j*KX))*np.exp(-1j*vel*Y); A=np.stack([u,v]); kin=np.exp(-.5j*dt*K2)
 def fields(A):
  rho=abs(A)**2; C=ifft2(K*fft2(rho)).real; return rho,C,C+g*C[::-1]
 def measure(t):
  rho,C,_=fields(A); F=fft2(A); ux=ifft2(1j*KX*F); uy=ifft2(1j*KY*F); jx=np.imag(A.conj()*ux); jy=np.imag(A.conj()*uy); area=dx**2
  energy=area*(.5*np.sum(abs(ux)**2+abs(uy)**2)-.5*np.sum(rho*C)-g*np.sum(rho[0]*C[1])); mom=area*np.array([jx.sum(),jy.sum()]); J=area*np.sum(X*jy-Y*jx)
  centers=np.array([[(np.angle(np.sum(rr*np.exp(2j*np.pi*Z/L)))*L/(2*np.pi)) for Z in [X,Y]] for rr in rho]); delta=centers[0]-centers[1]; delta=(delta+L/2)%L-L/2
  width=np.sqrt(np.sum(rho[0]*((X-centers[0,0])**2+(Y-centers[0,1])**2))*area/P)
  edge=area*np.sum(rho[:,(abs(X)>L/2-3)|(abs(Y)>L/2-3)])/(2*P)
  return [t,*delta,energy,*mom,J,norm(A[0]),norm(A[1]),width,edge]
 rec=[measure(0)]; _,_,V=fields(A)
 for i in range(1,round(T/dt)+1):
  A*=np.exp(.5j*dt*V); A=ifft2(kin*fft2(A)); _,_,V=fields(A); A*=np.exp(.5j*dt*V)
  if i%round(.4/dt)==0:rec.append(measure(i*dt))
 a=np.array(rec); rad=np.hypot(a[:,1],a[:,2]); th=np.unwrap(np.arctan2(a[:,2],a[:,1])); lr=np.log(rad); dth=np.diff(th); valid=(abs(dth)>1e-5)&(rad[:-1]>.6)&(rad[1:]>.6); pitch=np.diff(lr)[valid]/dth[valid]; fit=np.polyfit(th,lr,1); rms=np.sqrt(np.mean((lr-np.polyval(fit,th))**2)); eerr=max(abs(a[:,3]-a[0,3]))/abs(a[0,3]); jerr=max(abs(a[:,6]-a[0,6]))/max(1,abs(a[0,6])); perr=np.max(np.linalg.norm(a[:,4:6]-a[0,4:6],axis=1)); nerr=np.max(abs(a[:,7:9]/P-1))
 out=dict(N=N,dt=dt,g=g,kind=kind,vel=vel,seed=seed,T=T,stationary_residual=res,initial_r=rad[0],min_r=rad.min(),max_r=rad.max(),end_r=rad[-1],angle=th[-1]-th[0],pitch_fit=fit[0],pitch_rms=rms,pitch_q=np.quantile(pitch,[.1,.5,.9]).tolist(),pitch_pos=float(np.mean(pitch>0)),eerr=eerr,jerr=jerr,perr=perr,nerr=nerr,width0=a[0,9],width_end=a[-1,9],edge=max(a[:,10]))
 print(out,flush=True); assert eerr<.002 and perr<1e-7 and nerr<1e-8 and np.all(np.isfinite(a));return out
if __name__=='__main__':
 for c in [(96,.08,.7,0,.2,0),(128,.04,.7,0,.2,0),(96,.08,0,0,.2,0),(96,.08,.7,1,.2,0),(96,.08,.7,2,.2,43),(96,.08,.7,0,-.2,0),(96,.08,.7,0,.32,0)]:run(*c)
 for c in [(160,.08,.7,0,.2,0,80,64),(160,.08,.7,1,.2,0,80,64),(160,.08,.7,2,.2,43,80,64)]:run(*c)
~~~

## RESUME HERE
Audit centroid force sign and rigid inverse-cube condition; independent audit pending. Physical next step if lane continues: evaluate finite-width cross-force from independently prepared beam shapes, compare the resulting measured radial acceleration to centroid trajectories and quantify orbital/internal angular transfer on a sufficiently large domain before wall contamination. Test inverse-cube law as a separate experimentally calibrated control, not select pitch. No further fit-only sweeps. No user-facing notification. Status: finite executed numerical evidence, exact conditional rigid-orbit identity CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN.
