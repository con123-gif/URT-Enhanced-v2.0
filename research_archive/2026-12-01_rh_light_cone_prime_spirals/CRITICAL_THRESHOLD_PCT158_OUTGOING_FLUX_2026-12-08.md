# PCT158 — outgoing radiation of a reciprocal probe crossing a localized coupling modulation
2026-12-08. Manager handoff, P1/G1 OPEN. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for driven continuum pulse formula and finite numerical result. Read AGENTS, leading research state/log, protocol, continuity, BOARD head/tail (M160), predecessor PCT157 449784592d2782e3ba028b8d2d6b51244300aa19. PCT154 lattice aliases, PCT155 dressed travelling solution, PCT156 subsonic stability, PCT157 periodic modulation: this test replaces ring with outgoing boundary and separate flux detectors. Latest unrelated Cathedral CI run 48037674685 passed; does not validate this certificate. Archive/registry and historical specialist notes incompletely inspected; no novelty claim. Manager M160 requested distinct threshold moving-port contact work. This is the localized version of that lane, not manager planar binding.

Hypothesis: an autonomous subsonic probe crossing a stationary local change of coupling can emit actual outgoing waves even without periodic resonances, and the directionality may depend on geometry rather than a universal critical velocity. Derive without primes or target exponent.

Use consistent reference units c=rho=1, x and t in reference length and transit time, M normalized by reference line mass. f(x,X)=G(X)h(x-X), h a unit-integral Gaussian of width s. H=M V²/2+integral (p²+r²)/2 dx, r=u_x-f, p=u_t. Equations p_t=r_x, r_t=p_x-f_t, Xdot=V, M Vdot=F=integral r f_X dx. Total energy balance dH/dt=[pr] at boundaries; externally fixed velocity adds actuator power -VF. With R=p+r, L=p-r, R_t-R_x=-f_t and L_t+L_x=f_t. Energy density (R²+L²)/4, rightward flux (L²-R²)/4. Thus escaping flux can be directly measured without subtracting a moving dressing. Initial uniform medium travelling state R=-v f/(1+v), L=-v f/(1-v); f follows probe and initial condition is exact continuum for uniform coupling. Detectors stay clear of dressing up to exponentially small tails. G=g times (1+eps times compact smooth profile); the modulation is anchored, not an isolated total-momentum system.

For prescribed constant 0<v<1, X=x0+vt, write dG/dt=v G'(X). After leaving modulation, integrate characteristics by parts (endpoint variation vanishes). Left-moving free pulse in y=x+t is -1/(1+v) integral Gdot(t) h(y-x0-(1+v)t)dt; right-moving pulse in y=x-t is +1/(1-v) integral Gdot(t) h(y-x0+(1-v)t)dt. Their outgoing energies are integrals of the squared pulses divided by four. Equivalently convolve h with rescaled vG'(x0±v(y-x0)/(1±v))/(1±v)^2 (sign immaterial for energy). In the zero-width unit-integral source limit E_left/right=v/(4(1±v)^3) integral G'(X)^2 dX, hence ratio E_right/E_left=((1+v)/(1-v))^3. For any nonconstant compact modulation and any strictly subsonic v>0 finite Gaussian convolution is injective (Fourier multiplier nonzero), both pulse energies positive; there is no strictly positive onset velocity in this prescribed-motion mechanism. This is not a claim about arbitrary autonomous initial conditions. The point-width limit is ordered at fixed subsonic v; not uniform near sonic speed, and the point source's dressing energy diverges. Finite source width regularizes pulse spectrum; do not infer infinite physical power. Testable: independently calibrate c, vary probe width and speed and integrate left/right outgoing acoustic power while traversing a smooth stationary coupling variation. No zeta/prime input or output. This is ordinary linear wave physics with reciprocal moving source, not a new fundamental law.

Executed local Python NumPy SciPy: 18 profile/velocity/width configurations, driven and autonomous, each at dx=dt=.1,.05 (72 simulations). Uniform, compact bump, random and generic inverse-index power profile controls, spatial RMS matched for nonzero profiles. Max fine driven relative L1 energy error .0030251231777475253 vs coarse .010807516876553461, max autonomous discrepancy relative to driven prediction .01801090615770555. Max absolute energy/work balance 4.343392312933583e-5 (coarse 1.5838117606546687e-4), max relative to initial probe KE 1.0280218492150492e-5. Max detector/outside energy discrepancy 3.1172980863303223e-15, uniform net outgoing max 4.18483182632087e-9, minimum modulated total outgoing .0003308958196029161. All final assertions passed. Initial run with detectors ±30 and observation ending too close to right detector failed flux assertion (2.2153857931816534e-6) due to dressing tail source beyond detector; moved detector to +36, left to -28, and lengthened observation by 5 reference time units; reran ALL configurations, retained failure here. Detector equality is algebraically dependent on transport step plus negligible source beyond detector, not independent PDE validation; driven characteristic continuum formula is separate. At v=.65 bump widths .25,.65,1: measured right/left 82.0958762208,31.5665471171,13.9195624318; point-limit prediction 104.7725947522. At v=.3 ratios 6.3399337007,5.9904111915,5.5009561844; point prediction 6.4052478134. At v=.45 ratios 17.5237091065,13.9015243182,10.2436118642; point prediction 18.3238166792. Total driven bump energies at v=.65: .00472860315235,.00173092180990,.00071396496509. Unlike periodic-mode residual, these pulses have crossed independent detector locations. Outgoing wave energy is not thermodynamic dissipation; globally it is conserved. Finite observation and weak backreaction; no proof of autonomous positivity for all v. Investigator-selected widths, mass, modulation scales, velocities, one random profile, matched profile RMS not derivative RMS, finite domain, no independent solver/lab/CI, no emergent logarithmic or arithmetic spectrum. No broad decisive falsification. Next: derive and test radiation-reaction net velocity shift from the outgoing energy and the velocity-dependent dressed energy, including independent momentum impulse and mass scaling, rather than repeat velocity sweep. Preserve board, gates, existing schedules and earlier work.

Replay (executed final Python, writes complete rows to pct158.json):
~~~python
import numpy as np
from scipy.ndimage import gaussian_filter1d
import json
# c=rho=1; H=M V^2/2+int (R^2+L^2)/4 dx.
M,g,eps,x0=20.,.15,.12,-12.
rng=np.random.default_rng(158)
coeff={'uniform':np.zeros(4),'bump':np.array([1.,0,0,0]),'power':1/np.arange(1,5,dtype=float),'random':rng.normal(size=4)}
# envelope and derivative; coefficient RMS matched for nonzero profiles
def raw(X,b):
    X=np.asarray(X); z=np.pi*X/10; m=np.arange(1,5); w=np.pi*m/5
    a=np.expand_dims(X,-1)*w
    S=np.cos(a)@b; D=-np.sin(a)@(b*w)
    e=np.cos(z)**4; ep=-4*np.pi/10*np.cos(z)**3*np.sin(z)
    return np.where(abs(X)<5,e*S,0),np.where(abs(X)<5,ep*S+e*D,0)
xx=np.linspace(-5,5,20001)
for name,b in coeff.items():
    rms=np.sqrt(np.mean(raw(xx,b)[0]**2))
    if rms: coeff[name]=b/rms
def G(X,b):
    a,d=raw(X,b);return g*(1+eps*a),g*eps*d
def source(x,X,b,s):
    a,d=G(X,b);h=np.exp(-.5*((x-X)/s)**2)/(np.sqrt(2*np.pi)*s)
    return a*h,(d+a*(x-X)/s**2)*h
def exact(v,b,s):
    # For prescribed motion, final free pulse along x+t (left) and x-t (right).
    dx=.005;y=np.arange(-100,100+dx/2,dx);out=[];point=[]
    for a,sign in [(1+v,1),(1-v,-1)]:
        X=x0+sign*v*(y-x0)/a
        D=G(X,b)[1];A=v*D/a**2
        out.append(float(dx*np.sum(gaussian_filter1d(A,s/dx,mode='constant',truncate=8)**2)/4))
        point.append(float(dx*np.sum(A*A)/4))
    return out,point
def run(v,b,s,dx,driven):
    x=np.arange(-50,50+dx/2,dx); i=int(round(22/dx));j=int(round(86/dx));
    T=(5-x0)/v+40; n=int(np.ceil(T/dx)); X=x0;V=v;f,fx=source(x,X,b,s)
    R=-v*f/(1+v);L=-v*f/(1-v)
    def energy(R,L,V):return M*V*V/2+dx*np.sum(R*R+L*L)/4
    H0=energy(R,L,V);P0=M*V;F=dx*np.dot((R-L)/2,fx)
    left=right=escape=work=err=0.;max_dev=0.
    for step in range(n):
        Xn=X+dx*V+(0 if driven else dx*dx*F/(2*M))
        fn,fxn=source(x,Xn,b,s);df=fn-f
        # symmetric source kick around exact characteristic transport (CFL=1)
        R-=df/2;L+=df/2
        left+=dx*(R[i]**2-L[i-1]**2)/4;right+=dx*(L[j-1]**2-R[j]**2)/4
        escape+=dx*(R[0]**2+L[-1]**2)/4
        R[:-1]=R[1:];R[-1]=0.;L[1:]=L[:-1];L[0]=0.
        R-=df/2;L+=df/2
        Fn=dx*np.dot((R-L)/2,fxn)
        Vn=v if driven else V+dx*(F+Fn)/(2*M)
        if driven:work-=(F+Fn)*(Xn-X)/2
        X,V,f,fx,F=Xn,Vn,fn,fxn,Fn
        err=max(err,abs(energy(R,L,V)+escape-H0-work));max_dev=max(max_dev,abs(V-v))
    outside=dx*(np.sum(R[:i]**2+L[:i]**2)+np.sum(R[j:]**2+L[j:]**2))/4+escape
    # Integrated net detector flux and outside energy equality, initial tails negligible.
    return dict(left=float(left),right=float(right),outside=float(outside),balance=float(err),flux_error=float(abs(left+right-outside)),final_X=float(X),deltaKE=float(M*(V*V-v*v)/2),work=float(work),max_dev=float(max_dev))
if __name__=='__main__':
    rows=[]
    for name,b in coeff.items():
        for v in [.3,.45,.65]:
            for s in ([.25,.65,1.] if name=='bump' else [.65]):
                pred,point=exact(v,b,s)
                for driven in [True,False]:
                    a=run(v,b,s,.1,driven);f=run(v,b,s,.05,driven)
                    rows.append(dict(name=name,v=v,width=s,driven=driven,pred=pred,point=point,coarse=a,fine=f))
                    print(name,v,s,driven,'pred',pred,'meas',f['left'],f['right'],'balance',f['balance'],'KE',f['deltaKE'],flush=True)
    print('max flux',max(r['fine']['flux_error'] for r in rows),'max balance',max(r['fine']['balance'] for r in rows))
    err=lambda r,key:sum(abs(r[key][d]-p) for d,p in zip(['left','right'],r['pred']))/max(1e-7,sum(r['pred']))
    driven=[r for r in rows if r['driven'] and r['name']!='uniform']; print('max relative driven',max(err(r,'fine') for r in driven),'coarse',max(err(r,'coarse') for r in driven))
    print('uniform',max(abs(r['fine']['left'])+abs(r['fine']['right']) for r in rows if r['name']=='uniform'))
    with open('pct158.json','w') as f:json.dump(rows,f,indent=2)
    assert max(r['fine']['flux_error'] for r in rows)<1e-7
    assert max(r['fine']['balance'] for r in rows)<.005
    assert max(err(r,'fine') for r in driven)<.06
~~~

Final executed stdout summary:
~~~
max flux 3.1172980863303223e-15 max balance 4.343392312933583e-05
max relative driven 0.0030251231777475253 coarse 0.010807516876553461
uniform 4.18483182632087e-09
~~~
