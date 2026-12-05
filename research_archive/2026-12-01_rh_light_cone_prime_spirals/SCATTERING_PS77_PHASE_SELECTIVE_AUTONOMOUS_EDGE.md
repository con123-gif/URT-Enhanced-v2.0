# PS77 — phase-selective autonomous edge crossing at identical conserved energy and initial density
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite experiment and exact finite Hamiltonian identities; continuum dynamics OPEN. No arithmetic-specific discovery. Manager audit requested; no routine notification.

Preflight: AGENTS.md; BOARD.md opening and recovered handoffs (full board output truncated); PS76 at 3393405181926fa0af8b4be0395cd2374b8b6e0f full note; excerpts of research state/log/protocol and continuity. Recovered historical conversation search: 30 Nov all-pass prime resonator tests, 1 Dec cone and echo, golden tunnel control rank 101/201, 2 Dec manager modular scattering phase distinctions P-M17/P-M20, and later P-M25–28 phase/gauge distinctions without autonomous selector. These are assistant-reported summaries not fresh execution receipts. PS75 phase conjugation with external ramp and PS76 energy trapping are not the present autonomous equal-energy experiment. Full historical transcripts/receipts and latest CI not recovered here. User's independent RH lane overrides old queue/registry; no old project, protected files, board, schedules or gates changed. Contextual literature, not a novelty claim: https://doi.org/10.1103/PhysRevA.93.063862 (classical optomechanical phase effects); https://doi.org/10.1103/PhysRevB.96.184106 (conservative nonlinear optical spring). No results imported.

## Exact finite Hamiltonian phase discrimination
Retain PS76 finite, real symmetric tridiagonal H(q)=H0+g q e0 e0^T, g=2/h, mechanical M=K=1,B=4, Hamiltonian E=p²/(2M)+Kq²/2+Bq⁴/4+y*H(q)y. i ydot=H(q)y, M qddot=-Kq-Bq³-g|y0|². Norm and E conserved exactly in continuous finite dynamics. Carrier 1/4 remains inherited and subtracted, not derived.

At q0=-.35 let b be normalized real negative-energy eigenvector, H(q0)b=epsilon_b b; w a real normalized vector in the orthogonal positive spectral subspace. For A= sqrt(.8), C=sqrt(.2), y_phi=A b+C exp(i phi)w, all spectral populations, norm and wave energy are exactly phi independent, because <b,Hw>=epsilon_b<b,w>=0. Set the same positive initial p within each geometry for common E=.25; p differs across geometries to match energy. Force =-Kq0-Bq0³-g(A² b0²+C²w0²+2AC b0w0 cos phi). More stringent conjugate pair phi=+/-pi/2 has identical pointwise density at every site, identical acceleration, momentum, geometry, spectral populations and total energy. But d|y0|²/dt = 2 Im(conj(y0)(Hy)_0)=+/-2AC b0[(Hw)_0-epsilon_b w0]. Therefore the initial q jerk difference is
M[q'''_+(0)-q'''_-(0)] = -4gAC b0[(Hw)_0-epsilon_b w0].
Unless the bracket or b0 vanishes, these otherwise matched states have different mechanical responses even without a phase drive. For the bandlimited cusp pair, independently evaluated half-difference in q jerk is .782127690 (h=.25,L=160), .782610379 (h=.125,L=160), .782301608 (h=.25,L=320). The common jerk term -[K+3Bq0²]p/M cancels. Not time reversal violation: full time reversal conjugates y AND reverses p; p is kept positive here.

For the bulk Cayley step, let m=(y_old+y_new)/2, and o_j be the real off-diagonal entry between sites j,j+1. Exact one-step norm continuity on right subchain is delta N_right=dt*(-2 o_j Im(conj(m_j)m_(j+1))). Boundary phase kicks do not affect the detector region. Thus cumulative signed net outward action at x=10 is measured directly and has an exact discrete balance, unlike PS76's far action alone. Final spectral action measured by projection onto positive eigenvalues of the instantaneous finite H(q_final); report mean positive energy, not frequency-resolved outgoing flux or irreversible escape. Unit conventions are slow-envelope dimensionless units; all choices are controls, not fitted. No prime/zeta frequencies input.

## Executed experiment
40 local Python trajectories: 20 initial unsmoothed projected Gaussian trials and 20 revised bandlimited trials (12 base + 8 cusp refinements per version). In the initial version w was orthogonalized against b but not filtered; all programmed assertions passed and phase effect was visible. HOWEVER the boundary density derivative did not decrease proportionally to h: -0.45627,-0.45509 at h=.25,.125 for +pi/2, hence its physical force jerk grew with 2/h. Initial Gaussian is not necessarily compatible with continuum Robin operator domain. This is a concrete reason to revise, not a failed conservation assertion. The bandlimited version uses orthogonal projection onto [0,4] of H(q0), then renormalizes, avoiding this high-frequency initial layer; finite box discrete cutoff introduces its own finite-volume dependence. This was an exploratory revision after the initial run; no independent preregistration or continuum convergence theorem. No assertion that phase thresholds are universal.

Final version: base h=.25,L=160,dt=.01,T=30; cusp refinements h=.125,dt=.005,L=160 and h=.25,dt=.005,L=320, all four phases. N=1, M=K=1,B=4, target excess E=.25. Controls power-law and seeded random block potentials from PS76. Base p by geometry cusp .345764505, power .403497372, random .377204302, invariant across four phases within numerical 1e-12. Rows below: kind,phi/pi; qmax; crossing count; net action flux x=10; final positive spectral action; mean positive spectral energy.
cusp,0: .120254122,2,.216768746,.219162826,1.229019218
cusp,.5: .097770711,2,.301446471,.301393859,.861718009
cusp,1: -.104388120,0,.223950254,.230424459,1.162664586
cusp,1.5: -.182618550,0,.214284574,.217128598,1.242384262
power,0: .151894282,2,.240667085,.242112664,1.170047421
power,.5: .095146421,2,.329909844,.333600674,.804428406
power,1: -.147442982,0,.230692761,.233884684,1.217680911
power,1.5: -.194660718,0,.218060526,.218981634,1.314267137
random,0: .138595212,2,.227567713,.229899777,1.206694497
random,.5: .097625818,2,.315334778,.318239606,.832387325
random,1: -.130749467,0,.227587846,.232120852,1.193463948
random,1.5: -.202975194,0,.215582313,.217138441,1.287518453
Refined cusp h=.125: qmax .117198837,.095270400,-.106405000,-.184512177; flux .216449887,.300199723,.223276177,.214169748. Larger box cusp L=320: qmax .120221748,.097791065,-.104333353,-.182453156; flux .216744784,.301452586,.223974631,.214298968. All preserve 2,2,0,0 crossing pattern. Base cusp conjugate pair identical initial force -.169806236; crossing/noncrossing and approx .08716 absolute difference in net outward action. Power/random controls give same qualitative effect, stronger flux contrast. Largest final-version energy residual .0001701514172, norm residual 7.1898044e-13, flux balance residual 3.370082e-13, wave/mechanical work residual about 2.831e-5. All final programmed assertions passed (conservation, spectral sum rules, matched p for base families); crossing pattern is observed, not a programmed assertion. No CI claim. Initial unfiltered base cusp qmax for +/-pi/2 .035094562,-.210700404, flux .272755004,.217022531; refinement preserved signs. The exact combined script below merges two separately executed variants into a reproduction convenience; merged script itself not separately executed. Raw initial and revised code variants use the same operations as their respective branches below.

## Physical interpretation and next step
An autonomous mechanical threshold cannot be predicted solely from initial spectral intensities, energy, position density and instantaneous force. Phase/current matters even when these are all identical. Test experimentally by preparing conjugate wave envelopes with identical mechanical initial momentum, measuring early force derivative, q(t), current at a detector, and final wave spectrum. Positive E necessary for crossing by PS76 but not sufficient over the sampled duration. The observation is generic Hamiltonian phase-dependent backaction; power-law and randomized controls reproduce it, hence it is not a distinctive arithmetic physical law. No laboratory data or independent audit, no rigorous infinite-time escape/continuum claim, no independently generated logarithmic or zeta spectrum. Finite Dirichlet box, nonlocal spectral filtering and prescribed material coefficients remain limitations; detector records signed flux rather than irreversible outward-only radiation. Larger box has small but nonzero initial bandlimited tails. A new phase protocol alone does not pay an arithmetic discriminant. Manager: audit exact equal-density counterexample and flux identity; avoid promoting it to fundamental discovery. RESUME HERE: leave generic scalar threshold models; test autonomous geometric/topological generation of closed geodesic length ratios, with independent topology controls and no arithmetic labels, checking overlap with P-M17/P-M20/P-M25–28 first.

## Reproduction
Save as ps77.py and run OPENBLAS_NUM_THREADS=1 python ps77.py. Uses NumPy/SciPy. 
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal, solve_banded

def model(kind,h,L):
    n=round(L/h); x=np.arange(n)*h
    d=np.full(n,2/h**2); o=np.full(n-1,-1/h**2); o[0]*=np.sqrt(2)
    if kind=='power': d[1:]+=.06/(1+x[1:])**2*(x[1:]<20)
    if kind=='random':
        a=np.random.default_rng(20261205).permutation(np.array([-.012,-.008,-.004,0,.004,.008,.012,.016]))
        d[1:]+=np.where(x[1:]<8,a[np.minimum(x[1:].astype(int),7)],0)
    u=np.ones(n)
    for i in range(n-2,0,-1):u[i-1]=-(d[i]*u[i]+o[i]*u[i+1])/o[i-1]
    assert min(u)>0
    d[0]=-o[0]*u[1]/u[0]
    assert eigh_tridiagonal(d,o,select='i',select_range=(0,0))[0][0]>0
    return x,d,o

 
def run(kind,phase,h=.25,L=160,dt=.01,T=30,Etarget=.25,bandlimit=True):
    x,d,o=model(kind,h,L); q=-.35; g=2/h; K=1.; B=4.; M=1.
    def diag(q):
        a=d.copy(); a[0]+=g*q; return a
    def wave(y,q):return np.sum(diag(q)*abs(y)**2)+2*np.sum(o*(y[:-1].conj()*y[1:]).real)
    def mech(q,p):return p*p/(2*M)+K*q*q/2+B*q**4/4
    if bandlimit:
        e,v=eigh_tridiagonal(diag(q),o); b=v[:,0]; b*=np.sign(b[0]); assert e[0]<0
    else:
        e,v=eigh_tridiagonal(diag(q),o,select='i',select_range=(0,0)); b=v[:,0]; assert e[0]<0
    w=np.exp(-((x-2)/1.5)**2/2)*np.sqrt(h); w[0]/=np.sqrt(2)
    if bandlimit:
        band=(e>=0)&(e<=4); w=v[:,band]@(v[:,band].T@w)
    else:
        w-=b*np.dot(b,w)
    w/=np.linalg.norm(w)
    y=np.sqrt(.8)*b+np.sqrt(.2)*np.exp(1j*phase)*w
    p=np.sqrt(2*M*(Etarget-wave(y,q)-mech(q,0)))
    assert np.isfinite(p)
    E0=wave(y,q)+mech(q,p); assert abs(E0-Etarget)<1e-12
    initp=p; force=-K*q-B*q**3-g*abs(y[0])**2
    z=.5j*dt; ab=np.zeros((3,len(d)),complex); ab[0,1:]=z*o;ab[2,:-1]=z*o;ab[1]=1+z*d
    jdet=np.searchsorted(x,10)-1; flux=0.; initfar=np.sum(abs(y[jdet+1:])**2); qmax=q; qmin=q; cross=0; eerr=nerr=ferr=0.; work=0.; ew0=wave(y,q)
    for j in range(round(T/dt)):
        a0=abs(y[0])**2; p-=dt/2*(K*q+B*q**3+g*a0); y[0]*=np.exp(-.5j*dt*g*q)
        oldq=q; q+=dt*p/M
        rhs=(1-z*d)*y;rhs[:-1]-=z*o*y[1:];rhs[1:]-=z*o*y[:-1]; yn=solve_banded((1,1),ab,rhs,check_finite=False)
        m=(y[jdet:jdet+2]+yn[jdet:jdet+2])/2
        flux+=dt*(-2*o[jdet]*np.imag(m[0].conjugate()*m[1])); y=yn
        a1=abs(y[0])**2; y[0]*=np.exp(-.5j*dt*g*q);p-=dt/2*(K*q+B*q**3+g*a1)
        work+=g*(q-oldq)*(a0+a1)/2
        qmax=max(qmax,q);qmin=min(qmin,q);cross+=int(oldq<0<=q or q<0<=oldq)
        E=wave(y,q)+mech(q,p);eerr=max(eerr,abs(E-E0));nerr=max(nerr,abs(np.vdot(y,y).real-1));ferr=max(ferr,abs(np.sum(abs(y[jdet+1:])**2)-initfar-flux))
    lam,V=eigh_tridiagonal(diag(q),o); pop=abs(V.T@y)**2; pos=lam>=0; cont=pop[pos].sum(); mean=np.dot(lam[pos],pop[pos])/cont
    low=pop[pos & (lam<.25)].sum(); outer=np.sum(abs(y[x>.8*L])**2); werr=wave(y,q)-ew0-work
    assert eerr<.001 and nerr<1e-9 and ferr<1e-9 and abs(werr)<.001 and abs(pop.sum()-1)<1e-9 and abs(np.dot(lam,pop)-wave(y,q))<1e-9
    print(kind,round(phase/np.pi,2),h,L,dt,'p',round(initp,9),'force',round(force,9),'qrange',round(qmin,9),round(qmax,9),'cross',cross,'flux',round(flux,9),'cont',round(cont,9),'mean',round(mean,9),'low',round(low,9),'outer',outer,'err',eerr,nerr,ferr,werr,flush=True)
    return (initp,force,qmax,flux,cont,mean,eerr)

if __name__=='__main__':
    for bandlimit in [False,True]:
        for kind in ['cusp','power','random']:
            a=[run(kind,phase,bandlimit=bandlimit) for phase in [0,np.pi/2,np.pi,3*np.pi/2]]
            assert np.ptp([r[0] for r in a])<1e-12
        for phase in [0,np.pi/2,np.pi,3*np.pi/2]:run('cusp',phase,h=.125,dt=.005,bandlimit=bandlimit)
        for phase in [0,np.pi/2,np.pi,3*np.pi/2]:run('cusp',phase,L=320,dt=.005,bandlimit=bandlimit)

~~~
