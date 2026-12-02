# Local loading — 2026-12-02: passive compact probe and phase-referenced delay

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact one-channel sensitivity; OPEN for continuum numerical values and arithmetic selection. Manager audit requested. Preflight AGENTS.md, CONTINUITY_PROTOCOL.md (61459cfd), BOARD.md (ed4c34b16d98c2e50bcc54c711fec58005004f99), PS12, PS15 (88fcf4170de9cce6d52f6533df7ad67cd3ebb893), PS16 read. PS17 filename already exists and contains separate full causal pulse experiment; it was read and preserved after creation attempt correctly failed with 422 missing SHA. This note is the distinct latest manager task: compact perturbation higher-frequency port response, no C30 barrier pole duplicate. Prior full conversation/raw receipts not newly recovered. Old Cathedral queues/gates/workflows and schedules unchanged; no CI claim.

## Exact physical prediction

Use PS15's even Neumann Hecke triangle q=3 modular and q=7 nonarithmetic, same curvature and normalized cusp circumference H=1.25. Time t=c_wave t_phys/ell, omega=sqrt(k²+1/4), convention exp(+i omega t). Introduce independently tunable nonnegative compact restoring term e V in L=-Delta+eV, e>=0. Positive energy E=1/2 integral(u_t²+|grad u|²+eV u²)dA is conserved after excitation at fixed e; during modulation work is e_dot integral V u² dA/2. Physical frequency-squared perturbation (c_wave/ell)² eV. Geometry, gluing and continuum cutoff unchanged.

At y=Y use incoming exp(ik log(y/Y)), outgoing R exp(-ik log(y/Y)), both times sqrt(y/Y), plus evanescent modes. c=(lambda/2)/Y=1/(2H). Eliminate interior and higher modes as in PS15; R=(ikc-D)/(ikc+D), d=D/c. For regular k>0,

partial_e arg R = 2k partial_e d/(k²+d²);
partial_e D = integral V |v|² dA,

where v has constant boundary trace 1. The latter follows by stationarity of v^T C v under changes of its internal coordinates; the exterior DtN is e-independent. Physical field psi=(1+R)v. Therefore

partial_e arg R = integral V |psi|² dA/(2kc).                    (1)

Continuum Green identity also yields (1): outgoing variation gives the outer Wronskian; incoming coefficient fixed, evanescent contributions vanish at infinity. Sign is for +i omega t. At exceptional frequencies use the actual scattering state rather than division by 1+R. A nonzero positive open bump yields strictly positive derivative by elliptic unique continuation at regular frequencies. The full exact free arithmetic reflection phase is therefore not invariant under weak passive local loading, even at fixed curvature and conserved energy. This does not prove that all prime harmonics disappear or disprove a wider physical-law hypothesis. This is conventional scattering sensitivity, cf. Gasparian, Christen, Büttiker, https://doi.org/10.1103/PhysRevA.54.4022 ; no general novelty claim.

Reference Q_e=R_e/R_0 cancels a common reference-plane phase exactly. Relative group delay is -(ell/c_wave) partial_omega arg Q_e. Hence

partial_e (relative delay in units ell/c_wave) = -partial_omega [integral V |psi|² dA/(2kc)].  (2)

Either sign is allowed despite positivity of (1); not a signal-front velocity. Same-frequency unloaded phase is actual reference, not fitted background. No zeta or prime input.

## Executed receipts

Local Python/SciPy, threadpool_limits(1). PS15 straight P1 mesh, H=1.25,J=4, same Bessel quadrature. Four independent compact profiles each normalized to unit hyperbolic integral by mass quadrature: left and right bumps, tapered vertical power-law, tapered random positive Fourier profile (seed 1726). q3/q7 matched curvature and cusp but not area or cone angles. k=6,8,10,12 (above threshold, not a semiclassical asymptotic). N24,36,48 use h=.01 in omega, e=1e-4; N64 h=.005,e=5e-5. Each q,N,k uses 3 unloaded and 24 loaded solves, total 864. Measured phase derivative via (4 arg Q_e-arg Q_2e)/(2e), then delay via centered omega difference; prediction from unloaded field overlaps at those frequencies. Same discretization tests the exact identity and numerical differentiation, not continuum certification.

Maximum absolute errors phase derivative, delay derivative, flux modulus:
q3 N24 5.877e-9,8.449e-8,4.441e-16
q3 N36 5.284e-9,1.607e-7,3.331e-16
q3 N48 5.893e-9,1.875e-7,3.331e-16
q7 N24 3.017e-9,4.615e-8,2.220e-16
q7 N36 2.766e-9,4.984e-8,2.220e-16
q7 N48 4.086e-9,6.970e-8,3.331e-16
q3 N64 4.262e-9,7.068e-7,3.331e-16
q7 N64 4.304e-9,4.556e-7,2.220e-16

N64 k | phase derivatives (four profiles) | delay derivatives:
q3
6 | .01942324 .63726601 .18882247 .23848262 | .08949389 -.16070328 .06474011 .05585738
8 | .84517598 .02043733 .22965480 .28551559 | 1.25573279 .01615464 .33853313 .39273944
10 | .01742975 .08689791 .15518060 .12120167 | .10731229 -.23122076 -.35119748 -.25218952
12 | .07553713 .25667444 .25394971 .21299600 | .04202165 -1.01158680 -.79473935 -.67318369
q7
6 | .05028422 1.35563858 .43507705 .46888636 | .27634644 -1.54008767 -.03258782 -.22478320
8 | .04499058 .27870373 .28492994 .23150485 | .38589504 -.33880030 -.50215054 -.37362161
10 | .02019550 .62024720 .22017327 .23188413 | .01864813 1.94766645 .54582973 .79810213
12 | .38742404 .36047450 .75259799 .59878935 | 1.09264530 .72640106 2.87867846 2.19465471

q3 left/right localized response ratio at k8 ~41.35, reversed at k6 (~.03048), stable across meshes. q7 k10 first delay derivative .71115,.27898,.11272,.01865 for N24/36/48/64, not mesh-converged; q7 k12 also shifts. Do not interpret near-zero values as continuum or arithmetic distinction. Both geometries show positive phase response and sign-changing relative delay. Retire ordinary local overlap as standalone arithmetic discriminator, retain as physical probe. No prime-harmonic scan, no arithmetic emergence or lab discovery.

Physical protocol: compact calibrated restoring patch, not absorption, independently mapped squared field and incident flux, same-port reflection before/after loading, coherent neighboring-frequency readout and calibrated reference. Control losses, material dispersion, finite cusp reflections, equal integral loading, two locations and power/random profiles. A protected exact arithmetic phase would need compensating independently derived dynamics. No routine notification.

## Reproduction (executed)
Modify PS15 mesh function after yy calculation:
~~~python
xx=P[:,:,0]@b.T
r=xx/(lam/2); z=(yy-np.sqrt(1-xx*xx))/(Y-np.sqrt(1-xx*xx)); m=yy**-2
bump=lambda x:np.maximum(0,1-x*x)**3
phases=np.random.default_rng(1726).uniform(0,2*np.pi,3)
env=bump((r-.5)/.43)*bump((z-.5)/.43)
profiles=[bump((r-.30)/.20)*bump((z-.45)/.24),
          bump((r-.70)/.20)*bump((z-.45)/.24),
          env*(.2+z**2),
          env*(1+.2*sum(np.cos(2*np.pi*(j+1)*r+phases[j])*np.cos(2*np.pi*z) for j in range(3)))]
# retain PS15 rows, cols, n, mat definition
def mass(f):return mat(area[:,None,None]/3*np.einsum('ai,ta,aj->tij',b,f,b))
K,M=mat(K),mass(m)
Vs=[mass(m*f/np.sum(area[:,None]*m*f/3)) for f in profiles]
# after PS15 T construction and K,M projection
Vs=[(T.T@A@T).tocsc() for A in Vs]
# retain PS15 exterior Bessel z,t,F,F1 (z now redefined by PS15)
def solve(k,idx=0,e=0.):
    cc=np.cos(k*t); d=.5-z*(F1@cc)/(F@cc)
    C=K-(.25+k*k)*M-diags(np.r_[np.zeros(ni),c/2*d,c/2],format='csc')+e*Vs[idx]
    b=C[:-1,-1].toarray().ravel(); v=spsolve(C[:-1,:-1],-b); D=C[-1,-1]+b@v
    R=2j*k*c/(D+1j*k*c)-1
    w=np.r_[v,1.]*(1+R)
    overlaps=np.array([(w.conj()@(A@w)).real/(2*k*c) for A in Vs])
    return R,overlaps
# mesh returns solve
~~~
Driver:
~~~python
from threadpoolctl import threadpool_limits
def run(q,N,h=.01,eps=1e-4):
    s=mesh(q,N,1.25,4); maxphase=maxdelay=maxflux=0.; out=[]
    for k in (6.,8.,10.,12.):
        w=np.hypot(k,.5); km=np.sqrt((w-h)**2-.25);kp=np.sqrt((w+h)**2-.25)
        R,A=s(k);Rm,Am=s(km);Rp,Ap=s(kp); pred=-(Ap-Am)/(2*h)
        phase=[]; delay=[]
        for i in range(4):
            v=[]; slopes=[]
            for e in (eps,2*eps):
                a,_=s(k,i,e);b,_=s(km,i,e);c,_=s(kp,i,e)
                maxflux=max(maxflux,*[abs(abs(x)-1) for x in (a,b,c)])
                v.append(np.angle(a/R)); slopes.append(-(np.angle(c/Rp)-np.angle(b/Rm))/(2*h))
            phase.append((4*v[0]-v[1])/(2*eps));delay.append((4*slopes[0]-slopes[1])/(2*eps))
        maxphase=max(maxphase,np.max(abs(np.array(phase)-A)))
        maxdelay=max(maxdelay,np.max(abs(np.array(delay)-pred)))
        out.append([k,*A,*pred])
    print(q,N,h,eps,'errors',maxphase,maxdelay,maxflux)
    print(np.array(out))
    return np.array(out),[maxphase,maxdelay,maxflux]
with threadpool_limits(limits=1):
    rr={(q,N):run(q,N) for q in (3,7) for N in (24,36,48)}
    r64={q:run(q,64,.005,5e-5) for q in (3,7)}
~~~

RESUME HERE: investigate an arithmetic-sensitive observable based on spatially resolved probe correlations rather than repeat generic delay or decay. Consult manager global orbit correlations and integration aperture lane before proceeding, avoid duplicates. P1 OPEN. No old files modified.
