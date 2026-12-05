# PSI73 — causal finite-observation cutoff of the dark-resonance delay moment
2026-12-05, Spiral Interactions lane; manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for single-mode theorem; full-network convergence is numerical only. Read root AGENTS, state/log/protocol openings, continuity protocol, BOARD opening, SPIRAL_INTERACTIONS opening, exact PSI72 commit ecf60f0241269a5bbb535f045b97a2c84aa53145. PSI72 established fixed spectral support and loss crossover, but the pulse was not strictly causal and observation time infinite. This is the next explicitly requested test. Earlier full transcripts, complete current manager-board tail and CI were not retrieved. No edits to other lanes, queue, registry or gates.

## Exact finite-duration causal prediction
Take total delay tau as time unit. Passive resonator with complex energy-normalized mode A, incoming and outgoing power amplitudes u,y:
 A'=-(gamma+ell-i*wc) A+sqrt(2gamma)u, y=u-sqrt(2gamma)A,
where gamma>0 is external amplitude leakage, ell>=0 material amplitude loss, wc angular frequency; A initially zero. Exact balance d|A|²/dt=|u|²-|y|²-2ell|A|². For a pulse supported on [0,P], set lambda=gamma+ell, q=-lambda+i*wc, J=integral_0^P exp(q(P-t))u(t)dt. For v=t-P>=0, y(P+v)=-2gamma J exp(qv), so the externally observed raw second moment relative to pulse end, measured between guard G and observation endpoint L, is exactly
 M2(G,L)=gamma² |J|²/lambda³ [F(2lambda L)-F(2lambda G)],
 F(x)=1-exp(-x)(1+x+x²/2).
Time in physical units multiplies the second moment by tau², leakage/loss rates by 1/tau; u carries square-root-power units. J is determined by preparation, not an intrinsic spectral weight. For fixed finite G,L and gamma,ell->0, M2/gamma²->(4/3)|J0|²(L³-G³), with J0 the resonant input Fourier integral in this convention. More generally for fixed ell, the limit M2/gamma² is 4|J_ell|² integral_G^L v² exp(-2ell v)dv. Therefore perfect confinement does not maximize finite-time detected delay: the apparent divergent infinite second moment at ell=0 and J0!=0 is invisible at fixed L as gamma->0. The limits fail to commute.

For ell=0, G=0 and fixed pulse as gamma->0 with L->infinity, gamma L held fixed, M2/L -> 2|J0|² F(x)/x with x=2gamma L. Its unique positive maximum occurs when x F'(x)=F(x), i.e. exp(x)=1+x+x²/2+x³/2. Indeed derivative of xF'-F equals x² exp(-x)(1-x/2), positive until x=2, negative thereafter, and its limit is -1. Root x=3.383634282853182, hence optimal leakage gamma L=1.691817141426591. This is a limiting optimization, not an exact finite-pulse/global optimum. For nonzero material loss the analogous condition at fixed J is 2/gamma-3/lambda+2L F'(2lambda L)/F(2lambda L)=0; no claim of universal optimum with arbitrary preparation. This combines finite observation with loss rather than mistaking either rate for an RH real part.

## Full reciprocal delay network certificate
Use exact PSI72 junction S=[[-r,c,c],[c,b,d],[c,d,b]], b=(1+r)/2,d=(r-1)/2,c=sqrt((1-r²)/2). S is real orthogonal. Two integer delays n1,n2 in bins dt=1/N, N=n1+n2, roundtrip amplitude factors exp(-ell*n_j/N). Initial buffers zero. At each bin incoming delayed amplitudes x_j scatter with u, outgoing y and two amplitudes are written back to the buffers; the material-loss ledger collects (1-atten²)|old buffer|² dt. The measured energy ledger includes remaining buffer energy. This is a causal physical delay network, not a fitted one-mode evolution. Independently calculate the near-dark pole s_p of PSI72's D, its residue R=Numerator/D_s and predict the post-pulse discrete single-pole amplitude dt*R sum exp((s_p-ell)(t-t_j))u_j. The dt factor follows from the change of variable z=exp(s dt) in the discrete transfer function's simple-pole residue; no fit to time trace. Other poles are not assumed absent; their net influence is measured here, not bounded generally. P=8, G=30, r=.35, carrier 4pi, normalized sin² pulse, deliberately chosen resonant preparation (not primes). Observation endpoints approximately x=.5,2,5, clipped to exceed guard; clipping and rounding are recorded by code. Fixed observation test L=100 separately. No true time-and-band limited pulse is claimed.

Executed local container NumPy/SciPy/Numba, OPENBLAS_NUM_THREADS=1 python /tmp/psi73.py and a second fixed-observation sweep importing same functions. 15 near-equal dynamic configurations, 6 controls (equal, golden, power-law and 3 seeded random ratios), 8 fixed-observation runs (29 total). Main programmed assertions passed; second sweep printed comparisons. Max cumulative absolute energy ledger discrepancy in main sweep 6.465772867563444e-13; worst relative actual vs predicted second moment across main near-equal runs 4.769007045268836e-6 (N=101). For N=801 worst relative 4.1767378444745873e-10, gamma=.00012780319452950344; actual lossless M2 at x=.5,2,5: 599.95257979,13482.35098462,36501.35460346. Exact-equal control post-guard M2 ~3.05e-55; golden approximation 2.635e-13, generic power law 1.012e-12, random control maximum 8.380e-10 at L=200. These control numbers are preparation-specific: the pulse is designed for the common resonance, not an unbiased spectral comparison. Fixed L=100 lossless M2 at N=201,401,801,1601: 20.7343267447,1.66016008917,.110746764134,.00704460637748. M2/gamma² respectively 5024214.7043,6381972.0183,6780279.9647,6884120.2811, tending toward predicted (4/3)*(2P/3)*(100³-30³)=6919111.1111. With ell=.001 same values of M2:17.70900338,1.41517699,.0943592515,.00600148270. Maximum fixed sweep pole comparison relative discrepancy 2.20e-8. No interval certification, laboratory validation, independent audit or claimed novelty in physics literature. No prime-frequency selection or RH-specific law.

## Reproducible executed code
~~~python
import numpy as np
from scipy.optimize import root, brentq
from scipy.special import gammainc
from numba import njit
from math import pi,sqrt
r=.35;b=(1+r)/2;d=(r-1)/2;c=sqrt((1-r*r)/2);w0=4*pi;P=8.;G=30.
@njit
def run(N,n1,ell,stops):
    dt=1/N;n2=N-n1;a1=np.exp(-ell*n1*dt);a2=np.exp(-ell*n2*dt)
    v1=np.zeros(n1,np.complex128);v2=np.zeros(n2,np.complex128)
    ein=0.;eout=0.;eloss=0.;m2=0.;out=np.zeros((len(stops),3));j=0
    for k in range(stops[-1]+1):
        t=k*dt;i=k%n1;h=k%n2;z1=v1[i];z2=v2[h];x1=a1*z1;x2=a2*z2
        u=(np.sin(pi*t/P)**2*np.exp(1j*w0*t)/sqrt(3*P/8)) if t<P else 0j
        y=-r*u+c*(x1+x2);v1[i]=c*u+b*x1+d*x2;v2[h]=c*u+d*x1+b*x2
        ein+=dt*abs(u)**2;eout+=dt*abs(y)**2;eloss+=dt*((1-a1*a1)*abs(z1)**2+(1-a2*a2)*abs(z2)**2)
        if t>=P+G:m2+=dt*(t-P)**2*abs(y)**2
        if k==stops[j]:
            store=dt*(np.sum(np.abs(v1)**2)+np.sum(np.abs(v2)**2));out[j,0]=m2;out[j,1]=ein-eout-eloss-store;out[j,2]=eout;j+=1
    return out

def coeff(s,a):
    u=np.expm1(-a*s+2j*pi);v=np.expm1(-(1-a)*s+2j*pi)
    up=-a*(1+u);vp=-(1-a)*(1+v)
    D=(r-b)*(u+v)+r*u*v;B=(b-1)*(u+v)-u*v
    Ds=(r-b)*(up+vp)+r*(up*v+u*vp)
    return B,D,Ds

def pole(a):
    g=(1+r)/(1-r)*(w0*(a-.5))**2
    def f(x):
        _,D,_=coeff(x[0]+1j*(w0+x[1]),a);return [D.real,D.imag]
    rr=root(f,[-g,0.],tol=1e-10);assert np.linalg.norm(f(rr.x))<1e-13
    s=rr.x[0]+1j*(w0+rr.x[1]);B,_,Ds=coeff(s,a);return s,B/Ds

def prediction(N,s,R,ell,stops):
    dt=1/N;t=np.arange(int(P*N))*dt;u=np.sin(pi*t/P)**2*np.exp(1j*w0*t)/sqrt(3*P/8);q=s-ell
    J=dt*np.sum(np.exp(q*(P-t))*u);lam=-q.real
    out=[]
    for k in stops:
        v=np.arange(int((P+G)*N),k+1)*dt-P
        out.append(dt*abs(R*J)**2*np.sum(v*v*np.exp(-2*lam*v)))
    return np.array(out)

if __name__=='__main__':
    maxbal=0;worst={};n=0
    for N in [51,101,201,401,801]:
        n1=N//2;s,R=pole(n1/N);gam=-s.real
        for ratio in [0,.5,2]:
            ell=ratio*gam;lam=gam+ell
            stops=np.maximum(int((P+G)*N)+1,np.rint(N*(P+np.array([.5,2.,5.])/(2*lam))).astype(np.int64));stops=np.unique(stops)
            actual=run(N,n1,ell,stops);pred=prediction(N,s,R,ell,stops);err=np.max(abs(actual[:,0]/pred-1));maxbal=max(maxbal,np.max(abs(actual[:,1])));n+=1
            worst[N]=max(worst.get(N,0),err)
            print('near',N,ratio,'gamma',gam,'residue ratio',abs(R)/(2*gam),'relative',err,'M2',actual[:,0], 'balance',np.max(abs(actual[:,1])))
    rng=np.random.default_rng(731205);targets=[.5,1/((1+sqrt(5))/2),2**.8/(1+2**.8),*rng.uniform(.55,.72,3)]
    for a in targets:
        N=800;n1=round(a*N);res=run(N,n1,0.,np.array([int((P+50)*N),int((P+100)*N),int((P+200)*N)]));maxbal=max(maxbal,np.max(abs(res[:,1])));n+=1
        print('control',a,n1/N,res[:,0],res[-1,2])
    x=brentq(lambda x:x**3*np.exp(-x)/2-gammainc(3,x),1,10);print('window optimum x=',x,'gamma L=',x/2)
    print('max balance',maxbal,'worst by N',worst,'configurations',n)
    assert maxbal<2e-8
    assert worst[801]<.04 and worst[801]<worst[101]
    # Second sweep was executed separately importing the above definitions.
    for N in [201,401,801,1601]:
        n1=N//2;s,R=pole(n1/N);gam=-s.real;stops=np.array([int((P+100)*N)])
        for ell in [0.,.001]:
            a=run(N,n1,ell,stops);p=prediction(N,s,R,ell,stops)
            print(N,ell,gam,a[0,0],a[0,0]/gam**2,a[0,0]/p[0]-1,a[0,1])
~~~

Physical test: excite a two-arm waveguide with an independently calibrated finite pulse, vary arm imbalance (leakage), material loss and acquisition length separately; measure post-pulse output power and reservoir losses, compare finite-window collapse at fixed gamma*L, test optimum after accounting for J and guard. No arithmetic specificity. RESUME HERE: investigate whether endogenous wave-induced modulation of the path delays can create feedback toward or away from a dark configuration without external tuning, respecting reciprocal mechanical energy accounting. Do not promote finite-window result as arithmetic discovery. No routine user notification warranted.
