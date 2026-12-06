# P-I102 — finite-seed nonlinear depletion and escape (2026-12-06)
WORK IN PROGRESS / NOT VERIFIED; P1/G1 OPEN.
Preflight: root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; BOARD M102 audited I101 (source commit 79ab4157c642db5f5d3355c7b0d6c454f5e08da5, blob 0a373067846fc3608d357f1fd7d26c7a46bc2dad); MANUSCRIPT 1d13e5e3. Historical transcripts and auxiliary records not exhaustively recovered. Distinct from M102 mobile bond and I101 tangent gain: test full reciprocal finite-seed depletion against pump-free and frozen tangent references, isolate rail length and timestep. Use positive I100 symmetric quartic Hamiltonian, A=1.2, same contacts and parameters as I101. Measure exact pump energy transfer, exterior energy and two-sided flux; no prime inputs. Preserve previous work and other owners.
RESUME HERE: execute finite-seed trajectories and derive exact nonlinear energy partition; integrate only manager-audited I101 into manuscript. No schedule changes.

## Executed result — full reciprocal depletion, not unlimited linear amplification
Use I101 dimensionless O²=.64, k=.39, c=1.2 and four normalized contacts b, R=b·u. Define Hx=(px²+O²x²)/2+x⁴/8 and Hy=(py²+O²y²+2kR²-2sqrt(2)kyR+sum v²+c² sum (u_next-u)²)/2+y⁴/8+3x²y²/4. These are nonnegative because O²-k=.25 and the y,R stiffness terms complete to .25y²+k(y-sqrt(2)R)². H=Hx+Hy conserved. Full nonlinear equations x''=-O²x-x³/2-3xy²/2, y''=-(O²+3x²/2)y-y³/2+sqrt(2)kR, u''=c² discrete second difference+b(sqrt(2)ky-2kR). Exactly Hx'=-3xx'y²/2, Hy'=+3xx'y²/2. Hence net transfer Hy(T)-Hy(0) <= Hx(0), and exterior energy <= H(0) for all time. Instantaneous transfer need not be one-signed; no irreversible escape theorem. For each fixed finite T,N, smooth dependence and simultaneous inversion of y,u imply x=x_Duffing+O_T(seed²), y,u=seed*tangent+O_T(seed³); exterior/initial seed energy converges to tangent ratio with O_T(seed²) error. This is a finite-time estimate, not uniform in T.

Executed NumPy/Numba/SciPy in container, 56 successful integrations: 8 prescribed tangent/frozen reference runs, 16 nonlinear pump runs, 16 pump-free controls, 16 isolated size/step refinements. A=1.2, y0=.001,.03,.1,.3, zero momenta and rail fields, periodic N=1201, dt=.005, T=120. Controls retain same initial Hy but A=0 (solve y0^4/8+O²y0²/2=Hy0), thus total energies DIFFER; this isolates presence of pump reservoir, not equal-total-energy efficiency. Tangent references use y0=1 as a linear normalization; frozen x=A/sqrt(2), not exact Duffing average. Profiles uniform, 1/j, golden geometric, seed 100 random; all signed sum one. No arithmetic input. Exterior beyond 20 lattice sites, half-bond local energy, independent integrated two-sided flux.

Measured rows in profile order uniform/power/golden/random:
- tangent exterior/seed [13.604128,12.637986,11.891541,11.268157]; frozen [0.669866,0.889085,0.914636,0.930016].
- y0=.001 nonlinear exterior/seed [13.604810,12.638379,11.891963,11.268579]; all agree with tangent within .002 relative guard (actual <.000051).
- y0=.03 exterior/seed [13.521635,12.526666,11.790868,11.177047].
- y0=.1 exterior/seed [12.591334,11.409757,10.794858,10.279774]; pump depletion fractions [.298325,.224687,.206811,.193195].
- y0=.3 exterior/seed [6.135674,6.650762,6.497200,6.304407]; exterior/total [.920066,.997305,.974278,.945368]; pump depletion [.906307,.996919,.969807,.935781]. Pump-free exterior/seed over all 16 controls .9989329–.9999299. Golden not distinguished.
- Max sampled relative total-energy drift 9.04046104e-6; exterior-minus-flux discrepancy 3.25070665e-6 of initial total energy over nonlinear runs; integrated work-minus-Hy change 5.16354351e-6 of total. Max isolated dt refinement (.0025 vs .005, same N=1201) difference in final hx,hy,exterior,flux,work normalized by total 9.19782123e-6; isolated N=2401 vs 1201 same dt all reported differences numerically zero (not an infinite-size theorem). All assertions passed. No failed run this session. No measured frequency-resolved energy, no long-time convergence, finite ring not exact open rail, no laboratory/CI replay. Investigator chose coefficients, seed energy, profile and T; no equal-total-energy spectator control. This shows finite seed saturates tangent gain by actual depletion and escape in a conventional Hamiltonian, not an arithmetic selector. Retire this lane of parity pumping as a candidate arithmetic mechanism unless independent microscopic structure supplies an observable not shared by controls. Next: native hierarchy via independently generated spatial scale interactions, not another parity sweep. Pending manager audit; P1/G1 OPEN. No discovery notification.

### Replay (executed Python)
~~~python
import numpy as np
from numba import njit
from scipy.special import ellipj
from math import sqrt
k=.39;c=1.2;O2=.64
phi=(1+sqrt(5))/2
profiles=[np.ones(4),1/np.arange(1.,5),phi**(-np.arange(4)),np.random.default_rng(100).uniform(.2,1.2,4)]
profiles=[b/b.sum() for b in profiles]
@njit
def run(N,dt,T,A,y0,b,mode,orbit):
    m=N//2; u=np.zeros(N);v=np.zeros(N);f=np.zeros(N);x=A;y=y0;px=py=0.
    def evalf(x,y,u,f):
        R=0.
        for i in range(4):R+=b[i]*u[m-1+i]
        for i in range(N):f[i]=c*c*(u[(i+1)%N]+u[(i-1)%N]-2*u[i])
        for i in range(4):f[m-1+i]+=b[i]*(sqrt(2)*k*y-2*k*R)
        return -O2*x-x**3/2-1.5*x*y*y, -(O2+1.5*x*x)*y-(y**3/2 if mode==0 else 0.)+sqrt(2)*k*R
    def energy(x,y,px,py,u,v):
        R=0.
        for i in range(4):R+=b[i]*u[m-1+i]
        hx=.5*(px*px+O2*x*x)+x**4/8
        hy=.5*(py*py+O2*y*y+2*k*R*R-2*sqrt(2)*k*y*R)+.75*x*x*y*y+(y**4/8 if mode==0 else 0.)
        ext=0.
        for i in range(N):
            d=u[(i+1)%N]-u[i];dm=u[i]-u[(i-1)%N];e=.5*v[i]*v[i]+.25*c*c*(d*d+dm*dm);hy+=e
            if abs(i-m)>20:ext+=e
        return hx,hy,ext
    def flux(u,v):
        l=m-21;r=m+20
        return -.5*c*c*((v[r]+v[r+1])*(u[r+1]-u[r])-(v[l]+v[l+1])*(u[l+1]-u[l]))
    if mode!=0:x=orbit[0]
    fx,fy=evalf(x,y,u,f);hx0,hy0,e0=energy(x,y,px,py,u,v);E0=hx0+hy0
    W=F=0.;prev=1.5*x*px*y*y;J=flux(u,v);err=fe=we=0.;peak=0.
    for n in range(round(T/dt)):
        if mode==0:px+=.5*dt*fx;x+=dt*px
        else:x=orbit[n+1]
        py+=.5*dt*fy;y+=dt*py
        for i in range(N):v[i]+=.5*dt*f[i];u[i]+=dt*v[i]
        fx,fy=evalf(x,y,u,f)
        if mode==0:px+=.5*dt*fx
        py+=.5*dt*fy
        for i in range(N):v[i]+=.5*dt*f[i]
        new=1.5*x*px*y*y;JJ=flux(u,v);W+=.5*dt*(prev+new);F+=.5*dt*(J+JJ);prev=new;J=JJ
        if n%100==0 or n==round(T/dt)-1:
            hx,hy,e=energy(x,y,px,py,u,v)
            if mode==0:
                err=max(err,abs(hx+hy-E0)/E0);we=max(we,abs(hy-hy0-W)/E0)
            fe=max(fe,abs(e-F)/(E0 if mode==0 else hy0));peak=max(peak,e/(E0 if mode==0 else hy0))
    return np.array([hx0,hy0,hx,hy,e,F,W,err,fe,we,peak])
def go(N,dt,T,A,y,b,mode=0):
    ts=np.linspace(0,T,round(T/dt)+1);w=sqrt(O2+A*A/2);m=A*A/(4*w*w)
    orbit=A*ellipj(w*ts,m)[1] if mode==1 else np.full(ts.size,A/sqrt(2)) if mode==2 else np.zeros(1)
    z=run(N,dt,T,A,y,b,mode,orbit)
    assert z[8]<.0003 and (mode!=0 or max(z[7],z[9])<.0003)
    return z
if __name__=='__main__':
    maxerrs=np.zeros(3);rows=[]
    for i,b in enumerate(profiles):
        tan=go(1201,.005,120,1.2,1.,b,1);frozen=go(1201,.005,120,1.2,1.,b,2)
        print('ref',i,tan[4]/tan[1],frozen[4]/frozen[1],flush=True)
        for y in [.001,.03,.1,.3]:
            z=go(1201,.005,120,1.2,y,b);E=z[0]+z[1]
            ymatch=sqrt(8*z[1]/(sqrt(4*O2**2+8*z[1])+2*O2))
            ctrl=go(1201,.005,120,0.,ymatch,b);assert abs(ctrl[1]/z[1]-1)<1e-12
            print('row',i,y,'ext/seed',z[4]/z[1],'ext/total',z[4]/E,'depletion',(z[0]-z[2])/z[0],'control ext/seed',ctrl[4]/ctrl[1],flush=True)
            if y==.001:assert abs(z[4]/z[1]/(tan[4]/tan[1])-1)<.002
            for a in [z,ctrl]:maxerrs=np.maximum(maxerrs,a[7:10])
            rows.append((i,y,z))
        for y in [.1,.3]:
            coarse=next(z for j,yy,z in rows if j==i and yy==y);E=sum(coarse[:2]);tref=go(1201,.0025,120,1.2,y,b);nref=go(2401,.005,120,1.2,y,b)
            et=np.max(abs(tref[2:7]-coarse[2:7]))/E;en=np.max(abs(nref[2:7]-coarse[2:7]))/E
            print('refine',i,y,et,en,flush=True);assert et<.001 and en<1e-8
            for a in [tref,nref]:maxerrs=np.maximum(maxerrs,a[7:10])
    print('max errors',maxerrs,flush=True)
~~~
Mode 1/2 reference does not integrate pump work (px fixed zero); only flux and exterior are used, not its returned pump-energy or work fields. Local executed finite certificate, exact scoped derivation pending independent audit.
