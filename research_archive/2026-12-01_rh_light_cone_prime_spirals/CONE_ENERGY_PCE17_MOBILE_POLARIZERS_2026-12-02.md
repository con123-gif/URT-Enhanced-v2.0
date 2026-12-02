# PCE17 — autonomous mobile polarization axes: torque, action exchange and nonselection
2026-12-02. Handoff to manager P-M18: moving polarization axes with reciprocal torque and wave action exchange. Read AGENTS.md (8db0201d), CONTINUITY_PROTOCOL.md (61459cfd), BOARD.md (e201b242), CONE_ENERGY.md (66f5f61a), PCE5 (4340b61d), PCE7 (a5693cd2), PCE15 (f3eb438c), PCE16 (06e4f353). Latest relevant manager handoff explicitly assigns this experiment; PCE5 mobile cycle phases are a distinct static screening problem, PCE16 fixed polarization axes a causal scattering problem. This is a two-mode cavity surrogate, not a continuation of the open guide transfer function. Current conversation recovered; full historical transcripts and unrelated Cathedral queues not freshly retrieved. No old files, gates, workflow, board or schedule changed. P1 OPEN.

## Autonomous Hamiltonian and exact conservation
A two-polarization harmonic cavity displacement q in R² with canonical momentum p; two independently free mechanical rotors at angles a,b, momenta l1,l2, each inertia M. Let e(theta)=(cos theta,sin theta); P=e e^T. Set
H = (|p|² + q^T K q + (l1²+l2²)/M)/2,
K = Id + k1 P(a) + k2 P(b), k1,k2>0.
No time-dependent control, dissipation, primes, zeta, fitted constants, or imposed golden angle. Physical realization requires degenerate unperturbed modal pair and adjustable positive directional elastic stiffnesses, freely rotating couplers exerting reciprocal torque. Dimensionless units: choose effective cavity mass m0, unperturbed frequency w0, displacement q0; time 1/w0, energy m0 w0² q0², rotor inertia unit m0 q0², momentum unit m0 w0 q0, angular momentum unit m0 w0 q0². k_i are directional stiffness divided by m0 w0². Single-mode-pair truncation, no continuum/relativistic claim.

Hamilton equations qdot=p, pdot=-Kq, theta_i dot=l_i/M, l_i dot=-k_i (e_i dot q)(e_i_perp dot q). Thus mechanical work equals minus wave energy change: dH_wave/dt = -sum theta_i dot l_i dot. Simultaneous rotations of q,p and both axes are exact symmetry. With J_wave=qx py-qy px, dJ_wave/dt = -l1dot-l2dot, so J=J_wave+l1+l2 is exactly conserved. Energy positive; angular momentum is signed. Neither individual wave action nor individual rotor angular momentum is conserved generally. Scalar/isotropic control K=c Id yields no orientation torque, and clamped axes yield fixed independent modal actions (external support can take torque).

## Independent averaged prediction, not an exact full dynamical theorem
For k1 != k2, define relative angle d=b-a, A=1+(k1+k2)/2, r(d)=sqrt(k1²+k2²+2k1 k2 cos(2d))/2. Exact instantaneous squared frequencies w_±²=A±r, uniformly positive and nondegenerate. In slow motion, approximate the modal actions I_±=(P_±²+w_±² Q_±²)/(2 w_±) as constant, with Q,P in instantaneous orthonormal eigenbasis. Frozen-angle independent phase average (or long-time average at distinct positive frequencies) yields generalized conservative force from U(d)=I_+ sqrt(A+r)+I_- sqrt(A-r). This follows either directly by averaging q q^T = sum (I_j/w_j) e_j e_j^T or by differentiating the eigenvalues. The common-angle mean torque vanishes; instantaneous torque need not. Equal inertia gives the relative equation d²d/dτ²=-2 U'(d), τ=t/sqrt(M), initially zero rotor velocities. No global adiabatic error theorem claimed; numerical controls below include breakdown.

As function of r, U''=-I_+/(4 w_+³)-I_-/(4 w_-³)<0 for nonzero excitation and nonnegative actions. Since r is strictly monotone for 0<d<pi/2, every interior stationary angle of this averaged potential is a strict maximum, with d²U/dd²=U''(r)(r')²<0. Its condition is I_+/I_-=w_+/w_-, a continuously preparation-dependent ratio, not a stable selection rule. Minima occur at aligned or orthogonal configurations, depending on action preparation; pure upper action favors orthogonal, pure lower favors aligned. Endpoint ratios respectively sqrt(1+k1+k2) and sqrt((1+max(k1,k2))/(1+min(k1,k2))), both continuously material-dependent. No relaxation to minima asserted for conservative motion. Exact full-system periodic trajectories exist at either endpoint when q,p initially in a single common eigenaxis and l_i=0: torques identically vanish, frequency is the corresponding oscillator frequency. Thus symmetry and energy alone cannot fix one universal frequency ratio even with fully reciprocal moving axes. Averaged instability is not automatically instability of all finite-inertia exact trajectories or a universal nonselection theorem. For k1=k2 the orthogonal point is degenerate; exclude from averaged calculation.

## Executed local certificate (Python NumPy/SciPy, exit 0)
20 full Hamiltonian integrations at two inertias (400,6400), 6 resolution integrations, 2 independent phase preparations, 2 additional higher-inertia runs for near-gap control. Velocity Verlet (rotation-symmetric kinetic and potential split), sampled energy, angular momentum and instantaneous actions; independent adaptive RK integration of averaged relative-angle equation. Five seeded random stiffness/action controls, two power-law stiffness controls k2=2^(-1/2),2^(-2), three nominal action controls at k=(1,.6). Initial relative angle .8 rad, slow duration 5; no phase averaging imposed in full trajectories. 100 independent central-difference checks of full conservative force and rotation Ward identity. Maximum force discrepancy 4.260752e-10; instantaneous Ward residual 1.332268e-15. Over initial 20 runs maximum relative energy error 5.933135e-5, J error 6.039613e-13. Across all 30 runs maximum sampled J discrepancy 3.637979e-12 (last near-gap run), same energy-error scale. This is a sampled finite-time certificate, not a long-time stability proof.

Representative final relative angles (full, averaged) at M=6400:
- pure upper (2.2206334,2.2130784), pure lower (-.55857981,-.55855017), equal actions (-.48519499,-.48366967). Same apparatus, different initial actions, different response. These are unwrapped angle coordinates, not relaxed equilibrium angles.
- phase-control equal actions with initial phases (0,pi/2) and (.3,.9) gave max wave-angular-momentum changes 4.15398 and 3.29185 respectively, despite total J errors 2.47e-13 and 3.67e-13. Exchange is dynamical, not assumed.
- The stationary action ratio at d=.8, k=(1,.6) is 1.3928599055884867 (not a fixed target).
- Three nominal dt-halving final-angle differences 6.78e-7,4.66e-7,3.05e-6; energy error ratios ~4 as expected for second order.
- All five random controls at M=6400 have maximum sampled averaged-angle discrepancies <=.002383. The power-two control discrepancy .000830.
- IMPORTANT near-gap power-half control: at M=400,6400,25600,102400 maximum angular discrepancies .275286,.548714,.092979,.000733 respectively; maximum action drifts .281008,.226227,.140799,.0433914. Averaging convergence is not uniform or monotone. Do not infer exact adiabatic dynamics from positive spectral gap alone at finite inertia. Nominal pure-upper M=400 also has substantial deviation (1.13618 rad). These failures are preserved, not filtered away.

## Reproduction (executed source)
~~~python
import numpy as np
from math import sin,cos,sqrt,atan2,pi
from scipy.integrate import solve_ivp

def modes(a,b,k):
    c1,s1,c2,s2=cos(a),sin(a),cos(b),sin(b)
    x=k[0]*cos(2*a)+k[1]*cos(2*b);y=k[0]*sin(2*a)+k[1]*sin(2*b)
    r=sqrt(x*x+y*y)/2;A=1+sum(k)/2;z=atan2(y,x)/2
    return sqrt(A+r),sqrt(A-r),cos(z),sin(z)
def force(qx,qy,a,b,k):
    c,s,C,S=cos(a),sin(a),cos(b),sin(b);u=c*qx+s*qy;v=C*qx+S*qy
    return -qx-k[0]*u*c-k[1]*v*C,-qy-k[0]*u*s-k[1]*v*S,-k[0]*u*(-s*qx+c*qy),-k[1]*v*(-S*qx+C*qy)
def energy(x,k,M):
    qx,qy,a,b,px,py,l1,l2=x
    return (qx*qx+qy*qy+px*px+py*py+k[0]*(qx*cos(a)+qy*sin(a))**2+k[1]*(qx*cos(b)+qy*sin(b))**2+(l1*l1+l2*l2)/M)/2
def adforce(d,k,I):
    r=sqrt(k[0]**2+k[1]**2+2*k[0]*k[1]*cos(2*d))/2;A=1+sum(k)/2
    return k[0]*k[1]*sin(2*d)/(2*r)*(I[0]/sqrt(A+r)-I[1]/sqrt(A-r))
def run(k,I,M,dt,d0=.8,phase=(0,0),slow=5):
    a,b=-d0/2,d0/2;wp,wm,c,s=modes(a,b,k)
    qp=sqrt(2*I[0]/wp)*cos(phase[0]);qm=sqrt(2*I[1]/wm)*cos(phase[1]);pp=-sqrt(2*I[0]*wp)*sin(phase[0]);pm=-sqrt(2*I[1]*wm)*sin(phase[1]);qx,qy=c*qp-s*qm,s*qp+c*qm;px,py=c*pp-s*pm,s*pp+c*pm;l1=l2=0.
    H0=energy((qx,qy,a,b,px,py,l1,l2),k,M);J0=qx*py-qy*px;Hmax=Jmax=Jwave=act=0.;samples=[];n=round(slow*sqrt(M)/dt);dt=slow*sqrt(M)/n;sample=max(1,n//100)
    f=force(qx,qy,a,b,k)
    for j in range(n+1):
        if j%sample==0 or j==n:
            H=energy((qx,qy,a,b,px,py,l1,l2),k,M);J=qx*py-qy*px;Hmax=max(Hmax,abs(H/H0-1));Jmax=max(Jmax,abs(J+l1+l2-J0));Jwave=max(Jwave,abs(J-J0));wp,wm,c,s=modes(a,b,k);Qp=c*qx+s*qy;Qm=-s*qx+c*qy;Pp=c*px+s*py;Pm=-s*px+c*py;act=max(act,abs((Pp*Pp+wp*wp*Qp*Qp)/(2*wp)-I[0]),abs((Pm*Pm+wm*wm*Qm*Qm)/(2*wm)-I[1]));samples.append((j*dt/sqrt(M),b-a))
        if j==n:break
        px+=dt*f[0]/2;py+=dt*f[1]/2;l1+=dt*f[2]/2;l2+=dt*f[3]/2
        qx+=dt*px;qy+=dt*py;a+=dt*l1/M;b+=dt*l2/M
        f=force(qx,qy,a,b,k);px+=dt*f[0]/2;py+=dt*f[1]/2;l1+=dt*f[2]/2;l2+=dt*f[3]/2
    t,d=np.array(samples).T;sol=solve_ivp(lambda t,z:(z[1],adforce(z[0],k,I)),[0,slow],[d0,0.],t_eval=t,rtol=1e-10,atol=1e-12)
    return np.array([d[-1],sol.y[0,-1],max(abs(d-sol.y[0])),Hmax,Jmax,Jwave,act])
if __name__=='__main__':
 rng=np.random.default_rng(20261202)
 k=(1.,.6);wp,wm,*_=modes(-.4,.4,k);print('stationary ratio',wp/wm)
 cases=[('upper',k,(1.,0.)),('lower',k,(0.,1.)),('mixed',k,(1.,1.)),('power-half',(1.,2**(-.5)),(1.,.3)),('power-two',(1.,2**(-2)),(.3,1.))]+[(f'random-{i}',(1.,float(rng.uniform(.2,.85))),tuple(rng.uniform(.1,1.2,2))) for i in range(5)]
 rows=[]
 for name,k,I in cases:
    for M in [400,6400]:
      r=run(k,I,M,.01);rows.append(r);print(name,k,I,M,np.array2string(r,precision=7));assert r[3]<.001 and r[4]<1e-9
 for I in [(1.,0.),(0.,1.),(1.,1.)]:
    a=run((1.,.6),I,6400,.01);b=run((1.,.6),I,6400,.005);print('resolution',I,'delta difference',abs(a[0]-b[0]),'energy ratio',a[3]/b[3]);assert abs(a[0]-b[0])<.002
 for ph in [(0.,pi/2),(.3,.9)]:
    r=run((1.,.6),(1.,1.),6400,.005,phase=ph);print('phase',ph,r);assert r[4]<1e-9 and r[5]>.1
 arr=np.array(rows);print('max energy/J',arr[:,3].max(),arr[:,4].max(),'mean adiabatic errors',arr[::2,2].mean(),arr[1::2,2].mean(),'max action drift high mass',arr[1::2,6].max())
 e=0.;w=0.
 for _ in range(100):
    qx,qy,a,b=rng.normal(size=4);k=rng.uniform(.1,2,2);x=np.array([qx,qy,a,b,0.,0.,0.,0.]);f=np.array(force(qx,qy,a,b,k));h=1e-5
    g=np.array([(energy(x+h*np.eye(8)[i],k,1)-energy(x-h*np.eye(8)[i],k,1))/(2*h) for i in range(4)]);e=max(e,max(abs(f+g)));w=max(w,abs(qx*f[1]-qy*f[0]+f[2]+f[3]))
 print('force errors',e,w);assert e<1e-8 and w<1e-12
 # Two higher inertia cases were executed separately after the above script:
 for m in [25600,102400]:
    r=run((1.,2**(-.5)),(1.,.3),m,.01);print(m,r)
~~~

## Physical predictions / next step
Calibrate modal stiffnesses and cavity effective mass, rotor inertias, coupling angles and initial actions independently. With low damping and isolation from external torques, measure both signed rotor momenta and the two-mode wave angular momentum from calibrated displacement/velocity. Test equality of their exchanged changes and contrast with fixed axes or isotropic coupler (orientation-independent energy). In the slow regime vary only the initial upper/lower mode content; relative acceleration sign reverses. Approach near-degeneracy to test failure of frozen actions; do not use a universal adiabatic bound at fixed finite inertia. Finite dissipation, unequal base frequencies, cavity-mode leakage, external reaction torque, and imperfect supports would change assumptions and must be measured. No lab data; no literature novelty claim; no CI execution claimed. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact conservation and scoped finite calculations; independent manager audit pending. No arithmetic-specific law or fundamental discovery; no routine notification. RESUME: retire two-mode passive orientation selection as direct arithmetic generator in this scoped averaged model; if manager assigns a further experiment, require a new physical mechanism, e.g. independently generated nonlinear wave interaction changing the action distribution, and derive its conservation before any ratio test. No claim that all such mechanisms fail.
