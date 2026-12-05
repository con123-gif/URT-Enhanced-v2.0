# C100 — comparable modal energy, moving-minimum energy and action audit
2026-12-05, Exact Certification lane. C99 (250ff63224f2be662aab235fd4f9898ba65f607f) explicitly left comparable-energy pump depletion untested. Follow manager M96 board (1cd99bc54980c1139190bc85c0b7d31ac6c023ac) to finish M91/M92 coordinate verification, not repeat equilibrium mass sweeps. AGENTS, state, log, protocol, continuity excerpts and certification ledger inspected; latest prior CI PASS 47548272962 at 01abae8 is not a replay of this work. Historical archive not exhaustively searched. No Cathedral operator, gates, workflows or schedules changed. P1/G1 OPEN.

## Physical hypothesis
If hard and soft modes carry comparable energies, does the internal vibration still set the soft clock or exchange order-one energy? Same reciprocal three-particle trap as C99, no arithmetic inputs, externally maintained drive or fitted constants. Use dimensionless units of C99, with q=p+2, a0=(p(1+2^(-p-1)))^(1/q), lc=3/(1+2^(-p-1)), B=q lc(3-lc)/4. Exact potential V(a,Y)=a²+lambda Y²/2+2(a²+1.5Y²)^(-p/2)+(2a)^(-p) and kinetic energy a_dot²+Y_dot²/2. Restrict to reflection-invariant plane, check one independent Cartesian replay.

At each Y define the unique positive axial minimum a*(Y): solve 1=p(a²+1.5Y²)^(-q/2)+p2^(-p-1)a^(-q), strictly decreasing RHS from infinity to zero. Thus Vmin(Y)=V(a*,Y) and Vmin'=V_Y(a*,Y). Exact energy decomposition relative to V(a0,0):
H=a_dot²+V(a,Y)-Vmin(Y), S=Y_dot²/2+Vmin(Y)-V(a0,0). H>=0, S need not be positive in double-well detuning. H+S conserved and S_dot=3p Y Y_dot [(a²+1.5Y²)^(-q/2)-(a*²+1.5Y²)^(-q/2)]=-H_dot. This provides an independent work measurement, not an inference from a harmonic proxy. The split allocates all axial kinetic energy to H, including the moving minimum's kinetic energy; not a unique modal energy in a nonlinear system.

Choose Y=a0 sqrt(e) y, a-a*=O(a0 e), lambda=lc+c B e, tau=sqrt(e)t. At c=0 initialize y0=(4q/B)^(1/4), making leading relaxed quartic energy a0²e² B y0^4/4 equal to leading hard energy a0²e² q for unit hard amplitude. C99's dynamical stabilization shift is O(e²), whereas this soft stiffness and detuning are O(e); formal leading averaged motion y''=-B(c y+y³) on tau, independent of hard amplitude. Oscillating axial displacement contributes a rapidly oscillating force at the same instantaneous order, but its leading mean is zero; rigorous uniform averaging bound not established. This is a formal prediction tested at finite times, not a proof of adiabatic invariance.

Additional diagnostic J=[(a_dot-a*'(Y)Y_dot)²+V(a,Y)-Vmin(Y)]/omega(Y), omega²=V_aa(a*,Y)/2. This is an instantaneous moving-minimum action proxy, not exact canonical action or exact energy decomposition. Since a*'=O(sqrt(e)), Y_dot=O(e), and hard velocity O(e), the difference between raw H and moving-frame energy has relative cross term O(sqrt(e)). Therefore raw work excursions need not imply secular depletion. Formal expectation: relative J excursions smaller than relative H excursions as e decreases. Independently measure both.

## Executed receipts
Local container NumPy/SciPy DOP853; 80 primary, 10 tighter replays, 1 full Cartesian replay, 1 finer work-quadrature replay (92 exact trajectories plus scalar references per trajectory). Profiles .5,1,.7272924347653622,1.4775329096944536; last two seeded random. Controls hard pump absent, quadrature initial phase, negative detuning, generic power laws. Initial script without J and extended script with J both passed programmed assertions. Final results:
e | initial H/S range c=0 pump on | max |H-H0|/H0 | max |J-J0|/J0 | max no-pump H/scale | max no-pump J/scale | max slow-coordinate discrepancy
.02 | .835952-.968394 | .816545 | .510378 | .583103 | .0834217 | .535569
.01 | .913675-.983939 | .568427 | .248970 | .251834 | .0203772 | .341848
.005 | .955728-.991907 | .379390 | .123593 | .111223 | .00494937 | .234612
.0025 | .977582-.995938 | .254386 | .0613403 | .0507046 | .00122420 | .165231
Scale=a0²e². Max energy drift/scale 1.9410110851936224e-8; max independent work discrepancy/scale 1.7174017627147146e-6; tighter trajectory difference 3.8410608027561466e-11; independent Cartesian difference 5.370548450400747e-11. Work quadrature step halved in Coulomb e=.005 pump-on case: discrepancy 2.3239778961848569e-7 -> 1.4548289795825327e-8 (roughly factor 16). At finest Coulomb e=.0025 and c=0, hard initial energy/scale 2.965349 (rest phase) or 3 (quadrature), soft 3.018810; maximum raw hard excursion .617508 or .672682; max J excursion .0934768 or .0842826 (J0 1.720615 or 1.740721). No-pump max hard energy .0353868, J .00101636. Relative moving action excursions roughly halve upon halving e in this sample; raw energy excursions decline more slowly. No asymptotic rate theorem, phase-independent result or secular depletion bound claimed. This supports separation of reversible exchange and moving-minimum kinematics, and confirms comparable energies in the smallest tests. At fixed physical trap one can release independently calibrated axial/transverse excitations with this amplitude relation and measure axial force work, both coordinates and local stiffness; the two diagnostics give discriminating amplitude scalings.

Limitations: ideal trap, invariant subspace, energy split, amplitudes, phases, material profiles, tolerances, finite tau window 6 all investigator-selected. No arbitrary perturbation, laboratory validation, interval proof, long-time resonance/capture, or CI replay. No arithmetic spectrum or universal physical threshold established. No notification warranted. Manager handoff: comparable-energy scaling now actually tested, but raw H exchange includes moving-minimum motion; J is only a proxy. Do not treat its small finite-window drift as a proof of adiabatic invariance. Next: canonical action or cycle-resolved flux and longer-time resonance under independently varied detuning; avoid duplicating M96.

## Executed replay (python; final version)
~~~python
import numpy as np
from scipy.integrate import solve_ivp, cumulative_simpson
rng=np.random.default_rng(1001205)
ps=[.5,1.,*rng.uniform(.6,1.8,2)]
def run(p,e,c,P,phase,tol=2e-11,full=False,step=.025):
 q=p+2;lc=3/(1+2**(-p-1));a0=(p*(1+2**(-p-1)))**(1/q);B=q*lc*(3-lc)/4;lam=lc+c*B*e
 def amin(Y):
  a=np.full_like(np.asarray(Y),a0,dtype=float)
  for _ in range(12):
   D=a*a+1.5*Y*Y;f=1-p*D**(-q/2)-p*2**(-p-1)*a**(-q)
   fp=p*q*a*D**(-q/2-1)+p*2**(-p-1)*q*a**(-q-1);a-=f/fp
  assert np.max(abs(1-p*(a*a+1.5*Y*Y)**(-q/2)-p*2**(-p-1)*a**(-q)))<2e-14
  return a
 def V(a,Y):return a*a+lam*Y*Y/2+2*(a*a+1.5*Y*Y)**(-p/2)+(2*a)**(-p)
 def rhs(t,z):
  a,v,Y,w=z;d=(a*a+1.5*Y*Y)**(-q/2);return [v,-a+p*a*d+p*2**(-p-1)*a**(-p-1),w,-lam*Y+3*p*Y*d]
 y0=(4*q/B)**.25;Y0=a0*np.sqrt(e)*y0; a=amin(Y0)+a0*e*P*np.cos(phase);v=-a0*e*P*np.sqrt(q)*np.sin(phase)
 end=6/np.sqrt(e); t=np.linspace(0,end,int(np.ceil(end/step))+1)
 if full:
  ax=np.array([-1,0,0,0,1,0])/np.sqrt(2);soft=np.array([0,1,0,-2,0,1])/np.sqrt(6)
  def f(t,z):
   r=z[:6].reshape(3,2);g=-r*np.array([1.,lam])
   for i,j in [(0,1),(1,2),(0,2)]:
    d=r[i]-r[j];ff=p*d*(d@d)**(-q/2);g[i]+=ff;g[j]-=ff
   return np.r_[z[6:],g.ravel()]
  s=solve_ivp(f,[0,end],np.r_[np.sqrt(2)*a*ax+Y0*soft,np.sqrt(2)*v*ax],t_eval=t,method='DOP853',rtol=tol,atol=tol/100,max_step=.25);assert s.success
  A=ax@s.y[:6]/np.sqrt(2);Ad=ax@s.y[6:]/np.sqrt(2);Y=soft@s.y[:6];Yd=soft@s.y[6:]
 else:
  s=solve_ivp(rhs,[0,end],[a,v,Y0,0],t_eval=t,method='DOP853',rtol=tol,atol=tol/100,max_step=.25);assert s.success
  A,Ad,Y,Yd=s.y
 ast=amin(Y);base=V(a0,0);scale=a0*a0*e*e
 H=(Ad*Ad+V(A,Y)-V(ast,Y))/scale;S=(Yd*Yd/2+V(ast,Y)-base)/scale;E=H+S
 W=3*p*Y*Yd*((A*A+1.5*Y*Y)**(-q/2)-(ast*ast+1.5*Y*Y)**(-q/2))/scale
 work=cumulative_simpson(W,x=t,initial=0)
 ref=solve_ivp(lambda t,z:[z[1],-B*(c*z[0]+z[0]**3)],[0,6],[y0,0],t_eval=t*np.sqrt(e),rtol=1e-12,atol=1e-14,method='DOP853').y[0]
 y=Y/(a0*np.sqrt(e))
 D=ast*ast+1.5*Y*Y
 fa=p*q*ast*D**(-q/2-1)+p*2**(-p-1)*q*ast**(-q-1)
 astY=-1.5*p*q*Y*D**(-q/2-1)/fa
 omega=np.sqrt(ast*fa)
 J=((Ad-astY*Yd)**2+V(A,Y)-V(ast,Y))/scale/omega
 metrics=[H[0],S[0],max(abs(H-H[0])),max(abs(E-E[0])),max(abs(S-S[0]-work)),max(abs(y-ref)),max(abs(y)),min(y),max(abs(J-J[0])),J[0]]
 return np.array(metrics),y
rows=[];refines=[];fulls=[]
for p in ps:
 for e in [.02,.01,.005,.0025]:
  for c,P,ph in [(0,1,0),(0,1,np.pi/2),(0,0,0),(-1,1,0),(-1,0,0)]:
   m,y=run(p,e,c,P,ph);rows.append([p,e,c,P,ph,*m])
   if e==.0025 and p in [1.,ps[-1]]:
    mm,yy=run(p,e,c,P,ph,2e-13);refines.append(max(abs(y-yy)))
   if p==1 and e==.01 and c==0 and P==1 and ph==0:
    mm,yy=run(p,e,c,P,ph,2e-12,True);fulls.append(max(abs(y-yy)))
   if p==1 and e==.005 and c==0 and P==1 and ph==0:
    mm,yy=run(p,e,c,P,ph,step=.0125);print('work refinement',m[4],mm[4]);assert mm[4]<m[4]
R=np.array(rows);print('profiles',ps,'runs',len(rows),len(refines),len(fulls),'+ work replay')
for e in [.02,.01,.005,.0025]:
 r=R[(R[:,1]==e)&(R[:,2]==0)&(R[:,3]==1)];n=R[(R[:,1]==e)&(R[:,2]==0)&(R[:,3]==0)]
 print(e,'initial H/S range',min(r[:,5]/r[:,6]),max(r[:,5]/r[:,6]),'max relative exchange',max(r[:,7]/r[:,5]),'null max H',max(n[:,7]),'ref err',max(r[:,10]),'relative moving action drift',max(r[:,13]/r[:,14]),'null action',max(n[:,13]))
print('max energy/work error',max(R[:,8]),max(R[:,9]),'refinement/full',max(refines),max(fulls))
print('Coulomb finest rows',R[(R[:,0]==1)&(R[:,1]==.0025)])
assert max(R[:,8])<1e-6 and max(R[:,9])<1e-4 and max(refines)<1e-6 and max(fulls)<1e-6
r=R[(R[:,1]==.0025)&(R[:,2]==0)&(R[:,3]==1)];assert min(r[:,5]/r[:,6])>.9 and max(r[:,5]/r[:,6])<1.1
assert max(r[:,7]/r[:,5])<.3
print('PASS')
~~~
