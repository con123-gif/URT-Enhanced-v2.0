# P-U21 — competing reciprocal nonlocal wave stresses and finite-radius orbits (2026-12-02 UTC)

P1 OPEN. URT Spiral Structure lane. Scoped reduced-model exact result and finite executed wave experiment: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. Independent audit requested. No user notification warranted. Preflight AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972, continuity protocol 61459cfddab270c187cf628ed60b84749d290a0c, manager BOARD.md ed4c34b16d98c2e50bcc54c711fec58005004f99 (latest handoff explicitly requests reciprocal nonlocal optical response, stable relative radius, angular momentum and local/repulsive controls). U9 blob 9ced87c2b8d38d1b5f9f350a81280e3d59ee7f70: purely attractive screened field has angular-momentum-dependent restricted circular radii. U10 blob 51a4061ac98c7ffedf58705650b6001f57d71d51: full fields broaden despite restricted stability; rotating-frame radiation channels prevent ordinary gap protection. U19/U20 nonlinear conversion/loop interference retained. New ingredient here is a shorter-range positive cross interaction competing with longer-range negative cross interaction; finite radius exists even at zero angular momentum, and separate strong self-binding permits a better finite propagation test than U10. U21 path returned 404 before writing. Full historical transcripts and unrelated Cathedral state not reread; this is the separate RH-as-physics project. No other files, schedules, gates or protected workflows changed.

## Physical hypothesis and independently specified dynamics

Can the competition of two reciprocal nonlocal optical stresses bind two propagating wave packets at a finite relative radius, and does the resulting motion select an intrinsic dimensionless phase ratio? Use two distinguishable envelopes psi_i in the transverse plane. Let rho_i=|psi_i|^2, each integrated norm 1. Hamiltonian
 H = sum_i (int |grad psi_i|^2/2 + int rho_i (Ks*rho_i)/2) + int rho_1 (Kc*rho_2).
 Kernels Ks(r)=-g exp(-r^2/2s0^2), Kc(r)=B exp(-r^2/2a^2)-A exp(-r^2/2b^2), 0<a<b, A,B,g>0.
 Canonical equations i d_z psi_i=-Delta psi_i/2+[(Ks*rho_i)+(Kc*rho_j)]psi_i.
Lengths are in units of an independently chosen transverse reference width l0 and z=Z/(k0 l0^2), with physical longitudinal distance Z and carrier wave number k0; envelopes scaled to norm 1, kernel coefficients in dimensionless phase per unit z. Gaussian kernels are an effective instantaneous real constitutive response, not a derived microscopic or relativistically causal response; positive and negative cross contributions need distinct material channels or an appropriate engineered interaction. Energy is bounded below by bounded kernels and norm conservation, not necessarily positive without an additive constant. Exact infinite-plane invariances give two powers, total transverse momentum, total angular momentum and H conserved, via independent phases, translation, rotations, and z invariance. Total centroid is inertial. Relative winding is not center-of-mass winding. z is propagation length, not physical clock time. No phi, primes or zeta data in the dynamics. No claim of laboratory validation or literature priority.

## Exact restricted prediction

Equal Gaussian densities rho_i=exp(-|x-c_i|^2/w^2)/(pi w^2) have relative difference distributed with variance w^2 per coordinate. Averaging either unnormalized Gaussian kernel of width d over the difference gives d^2/(d^2+w^2)*exp(-r^2/[2(d^2+w^2)]), where r=|c_1-c_2|. Thus the exact cross energy on fixed-width Gaussian densities is
 V(r)=C exp(-r^2/2S)-D exp(-r^2/2T),
 S=a^2+w^2, T=b^2+w^2, C=B a^2/S, D=A b^2/T.
 This is also the exact instantaneous centroid acceleration at the stated Gaussian initial conditions: relative vector acceleration -2 V'(r) e_r, since self-forces cancel and cross forces are reciprocal. After widths evolve it is only a rigid ansatz. Radial dynamics in that restriction has reduced mass 1/2, conserved angular momentum J, and effective potential V(r)+J^2/r^2. At J=0, if C/S>D/T, r=0 is a local maximum of the radial potential and the unique positive stationary radius obeys
 r_*^2=2 log(CT/(DS))/(1/S-1/T).
 At r_* the two Gaussian force terms share positive value h=(C/S)exp(-r_*^2/2S)=(D/T)exp(-r_*^2/2T), so V''(r_*)=r_*^2 h(1/S-1/T)>0, V(r_*)=h(S-T)<0. V' is negative below r_* and positive above it, hence global radial minimum in this restriction. If C/S<=D/T, V'(r)>0 for r>0, and no nonzero minimum. If B=0 attraction pulls toward origin; if A=0 repulsion separates. This is a counterstress mechanism, not a selection of the golden radius. For fixed w and remaining material parameters, d(r_*^2)/d log B=2/(1/S-1/T)>0, so the same qualitative binding can select an entire continuum of radii. Purely local cross coupling with a fixed-width smooth density has Gaussian overlap of width w in the delta-kernel limit, no nonzero minimum from one attractive sign alone.

For nonzero J, circular motion at R>r_* satisfies J^2=R^3 V'(R)/2, and Omega=2J/R^2 with Omega^2=2 V'(R)/R. Linear radial frequency squared kappa^2=2[V''(R)+3 V'(R)/R], so kappa^2/Omega^2=3+R V''(R)/V'(R). There is a stable small-J branch by implicit function theorem since V''(r_*)>0; orientation is neutral. This dimensionless ratio diverges as R approaches r_* from above and varies smoothly with independently prepared J. It cannot be a universal fixed frequency ratio across this branch. Circular phase grows linearly in z, not logarithmically; when r is trapped at finite values and J is nonzero the angular velocity remains finite and nonzero. No conclusion about all nonlinear trajectories. For r large, V'(r)~(D/T)r exp(-r^2/(2T)) and kappa^2/Omega^2~4-r^2/T, so sufficiently distant circular branches are unstable in the rigid model. These are statements about the effective ansatz, not full-field rotating solutions.

The self-binding calibration used for initial preparation is independently derived, not fitted to the separation: for one unit Gaussian, self energy E_s(w)=1/(2w^2)-g s0^2/[2(s0^2+w^2)], stationary at g=(s0^2+w^2)^2/(s0^2 w^4), a restricted width minimum. Choose s0=1,w=.6, g=14.2716049383. This is not an exact stationary PDE profile. All full-field simulations allow unconstrained widths and radiation. For the baseline A=1,B=2,a=.8,b=2, r_*=2.164654220914442, V=-.41310111058973725, curvature .44396316463523056. At R=r_*+.5, Omega=.3360006781, kappa^2=.6700271291, ratio squared 5.9348818798, opposing initial transverse centroid speeds +/- .44766281256. At offsets .001,.1,.5,1,2 the ratio squared is 2167.271959,24.061538,5.934882,2.838794,.124505 respectively. No preferred irrational value. With B=1,1.5,2,3,4 the restricted radii are 1.69907208,1.98472276,2.16465422,2.39541362,2.54648971. Eight independently randomized material controls (seed 20261202) yield positive radial curvature and radii 2.18272859 to 2.57951416, not a statistical significance claim.

Generic power-law control: for C0/r^p-D0/r^q, p>q>0, C0,D0>0, the minimum r=(p C0/(q D0))^(1/(p-q)) has positive curvature (p-q)qD0/r^(q+2). Four computed examples (p,q,C0,D0)=(4,2,1,1),(4,2,2,1),(6,2,1,1),(3,1,1,1) give r=1.41421356,2,1.31607401,1.73205081. A finite radius and oscillation are generic to competing stresses, not uniquely Gaussian nor arithmetic. Singular point-particle power-law controls are not full optical-field controls.

## Executed full-wave experiment and controls

Local CPU split-step Fourier integrations on periodic square of side 24 (not infinite plane); FFT convolution uses sampled minimal-image Gaussian, not exact infinite-plane convolution. The potential step is exact for the discrete phase-only subflow; kinetic step spectral. Ten executed integrations, two jointly refined space/step pairs and a longer orbital run. No prescribed orbit after initialization. For refined baseline N=128, dz=.0125, Z dimensionless=12:
- Rest: r range 2.14609359..2.16465422, mean 2.15468384, end 2.15786978, max rms width .61253299.
- Orbit: r range 2.65774325..2.66465422, mean 2.66113411, end 2.65783181, .64320414 turns, max width .61473659. Rigid predicted turns Omega*12/(2*pi) is approximately .642; no precision claim on this comparison.
- Refined rest/orbit relative energy errors 4.59760e-6 and 3.98678e-6 respectively; max norm errors 4.61e-13; orbital absolute angular momentum drift .000305502. Periodic torus is not rotationally invariant, so exact infinite-plane angular momentum conservation cannot be claimed for this simulation.
Coarse N=96,dz=.025 corresponding rest/orbit means 2.15478796,2.66127622, end 2.15792045,2.65809120. Joint refinement end differences .00005067 and .00025939; no independent isolation of discretization sources or rigorous error bound.
Long run N=128,dz=.025,Z=36: 1.92943835 revolutions; radius 2.65767339..2.66465422, width max .61743526, relative energy error 1.60744e-5, norm error 4.99e-13, angular momentum drift .00112594 absolute (initial J~1.193), max boundary strip power .00017135 summed over both components. This is finite-time near-circular motion, not proof of spectral or orbital stability in the full PDE.
Matched controls N=96,dz=.025, initialized at the same r_* and no relative velocity:
- Attraction only B=0 (Z=12) minimum radius .02764042, repeated near collision (angle unwrapping across collisions is not evidence of rotation).
- Repulsion only A=0 (Z=6) end radius 5.74968998 monotonically outward over sampled times.
- Short-range attractive control b=.25,A=8,B=0 (Z=12) minimum radius .05111592, end .68862147, max width 1.08428686, boundary strip power .00281539. This is a narrow Gaussian approximation control, not exact delta limit.
- Increased positive cross strength B=3 at its own restricted radius: range 2.37005657..2.39541362, mean 2.38240466.
- B=3 with original B=2 initial separation: range 2.16465422..2.63315106, mean 2.42199548, end 2.28089547 (oscillatory, no dissipative convergence). This specifically controls against starting each run at its predicted radius.
Across all ten runs largest relative energy deviation 1.56166e-4 (short-range attractive control), maximum norm deviation 6.37e-13. All script assertions passed. The rest and orbit keep compact width markedly better in the tested horizon than earlier purely attractive U10 configurations; different self-binding and kernels prevent a one-variable causal comparison to U10. Controls change cross stress with the same self-binding. No experimental data, interval error or independent CI execution.

## Reproduction (executed locally, compact formatting only; one standalone script)

~~~python
import numpy as np
from math import pi
def vd(r,a=.8,b=2,A=1,B=2,w=.6):
    s=a*a+w*w;t=b*b+w*w;C=B*a*a/s;D=A*b*b/t
    f=C*np.exp(-r*r/(2*s));h=D*np.exp(-r*r/(2*t))
    return f-h,r*(h/t-f/s),h/t*(1-r*r/t)-f/s*(1-r*r/s)
def root(a=.8,b=2,A=1,B=2,w=.6):
    s=a*a+w*w;t=b*b+w*w;C=B*a*a/s;D=A*b*b/t
    return np.sqrt(2*np.log(C*t/(D*s))/(1/s-1/t))
def run(N,dt,T,a=.8,b=2,A=1,B=2,r=None,orbit=False,tag='base'):
    Lbox=24.;w=.6;g=(1+w*w)**2/w**4
    if r is None:r=root(a,b,A,B,w)
    v=np.sqrt(r*vd(r,a,b,A,B,w)[1]/2) if orbit else 0.
    x=(np.arange(N)-N//2)*Lbox/N;X,Y=np.meshgrid(x,x,indexing='ij');dx=Lbox/N;dS=dx*dx
    k=2*pi*np.fft.fftfreq(N,dx);KX,KY=np.meshgrid(k,k,indexing='ij');K2=KX*KX+KY*KY
    def kernel(s):return np.fft.fft2(np.fft.ifftshift(np.exp(-(X*X+Y*Y)/(2*s*s))))*dS
    Ks=-g*kernel(1);Kc=-A*kernel(b)+B*kernel(a)
    def pots(p):
        rr=abs(p)**2;f=np.fft.fft2(rr,axes=(-2,-1));return rr,np.fft.ifft2(Ks*f+Kc*f[::-1],axes=(-2,-1)).real
    p=np.array([np.exp(-((X-r/2)**2+Y*Y)/(2*w*w)+1j*v*Y),np.exp(-((X+r/2)**2+Y*Y)/(2*w*w)-1j*v*Y)])
    p/=np.sqrt(np.sum(abs(p)**2,axis=(1,2))*dS)[:,None,None]
    half=np.exp(-.25j*dt*K2)
    def kin(p):return np.fft.ifft2(np.fft.fft2(p,axes=(-2,-1))*half,axes=(-2,-1))
    def measure(p):
        rr,V=pots(p);f=np.fft.fft2(p,axes=(-2,-1));px=np.fft.ifft2(1j*KX*f,axes=(-2,-1));py=np.fft.ifft2(1j*KY*f,axes=(-2,-1))
        e=(.5*np.sum(abs(px)**2+abs(py)**2)+.5*np.sum(rr*V))*dS
        J=np.sum(np.imag(np.conj(p)*(X*py-Y*px)))*dS
        c=np.array([np.sum(rr*X,axis=(1,2)),np.sum(rr*Y,axis=(1,2))]).T*dS
        rad=c[0]-c[1];width=np.sqrt(np.sum(rr*((X-c[:,0,None,None])**2+(Y-c[:,1,None,None])**2),axis=(1,2))*dS)
        edge=np.sum(rr[:,(abs(X)>Lbox*.4)|(abs(Y)>Lbox*.4)])*dS
        return [e,J,*rad,*width,np.max(abs(np.sum(rr,axis=(1,2))*dS-1)),edge]
    ms=[measure(p)];steps=round(T/dt);stride=max(1,steps//120)
    for j in range(steps):
        p=kin(p);rr,V=pots(p);p*=np.exp(-1j*dt*V);p=kin(p)
        if (j+1)%stride==0 or j+1==steps:ms.append(measure(p))
    m=np.array(ms);rad=np.hypot(m[:,2],m[:,3]);ang=np.unwrap(np.arctan2(m[:,3],m[:,2]));ret=dict(tag=tag,N=N,dt=dt,T=T,r0=r,v=v,mean=float(rad.mean()),lo=float(rad.min()),hi=float(rad.max()),end=float(rad[-1]),turns=float((ang[-1]-ang[0])/(2*pi)),widthmax=float(m[:,4:6].max()),energy=float(np.max(abs(m[:,0]-m[0,0]))/abs(m[0,0])),Jerr=float(np.max(abs(m[:,1]-m[0,1]))),norm=float(m[:,6].max()),edge=float(m[:,7].max()))
    print(ret,flush=True);assert ret['norm']<1e-9 and ret['energy']<.003;return ret
if __name__=='__main__':
    r=root();print('root',r,vd(r),flush=True)
    for B in [1,1.5,2,3,4]:
        z=root(B=B);print('B',B,z,vd(z,B=B)[2])
    rng=np.random.default_rng(20261202)
    for i in range(8):
        a=rng.uniform(.65,.95);b=rng.uniform(1.8,2.4);A=rng.uniform(.8,1.2);B=rng.uniform(1.5,3.0);z=root(a,b,A,B);assert vd(z,a,b,A,B)[2]>0;print('random',a,b,A,B,z)
    for N,dt in [(96,.025),(128,.0125)]:
        run(N,dt,12,r=r,tag='rest');run(N,dt,12,r=r+.5,orbit=True,tag='orbit')
    run(96,.025,12,r=r,A=1,B=0,tag='attract')
    run(96,.025,6,r=r,A=0,B=2,tag='repel')
    run(96,.025,12,r=root(B=3),B=3,tag='B3')
    run(96,.025,12,r=r,a=.25,b=.25,A=8,B=0,tag='short_attract')
    run(128,.025,36,r=r+.5,orbit=True,tag='orbit_long')
    run(96,.025,12,r=r,B=3,tag='B3_same_preparation')
    for p,q,C,D in [(4,2,1,1),(4,2,2,1),(6,2,1,1),(3,1,1,1)]:
        z=(p*C/(q*D))**(1/(p-q));h=(p-q)*q*D/z**(q+2);print('power',p,q,C,D,z,h);assert h>0
    for R in [r+.001,r+.1,r+.5,r+1,r+2]:
        _,d,dd=vd(R);print('circular',R,np.sqrt(2*d/R),2*(dd+3*d/R),3+R*dd/d)
~~~

## Manager handoff / resume

Physically measurable distinction: independently calibrate the two signed transverse impulse-response kernels and input beam widths. At zero transverse input angular momentum, vary initial separation and measure the sign reversal in the relative centroid acceleration. Then vary the independently measured repulsive strength; at fixed initial profile, the sign-reversal radius shifts according to the displayed Gaussian force formula. Prepare equal opposing transverse momenta to test the separate circular branch and radial/azimuthal frequency ratio; record total power, centroid, width, radiation and angular momentum. This tests a genuine reciprocal wave binding mechanism rather than a drawn spiral. Losses, anisotropy, noninstantaneous response and actual material feasibility require separate verification.

P1 remains OPEN. This model supports finite-time compact relative winding and a radial restoring stress even at J=0; it still does not select an arithmetic spectrum, golden radius, logarithmic time or critical energy exponent. Generic power-law and random material controls have analogous radial minima. No evidence of a new fundamental law; no notification. For next assignment, do not repeat U9/U10/U21 orbit scans. Prefer a distinct dynamical mechanism: finite-speed retarded mediator with a separately measurable wave energy and propagation delay (not instantaneous kernel or externally prescribed phase); ask whether radiation into the mediating field changes the bound orbit or creates independently detectable frequency selection. Coordinate against cone-energy's retarded conversion lane before undertaking it. Prior results preserved.
