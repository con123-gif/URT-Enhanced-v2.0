# C120 — nonlinear local detector: cancellation-free early-time certificate
2026-12-06 | Exact Certification | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped coefficient and executed numerical check. P1/G1 OPEN.
Preflight AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD M115, OBLIGATIONS e8600f2c, CERTIFICATION 70b71074, C119 and AUDIT_PA115 12269ac6 read. CI summary 145b1c7c run 47655490713 PASS at 13:57:57 UTC predates this result. M115 establishes phase independence of translated quadratic mean; PA115 shows phase-dependent variance. M114 nonlinear field and C119 discrete work are distinct. This certificate addresses numerical cancellation and a specific asymptotic coefficient for a nonlinear detector, not a duplicate broadband trajectory sweep. Historical recovery incomplete; no Cathedral gates, workflows, prior records or schedules edited.

## Hypothesis and independent prediction
M115 linear ring L=3I-S-S^T, positive coupled stiffness K (contact spring kappa), detector Omega=1.4, add calibrated detector potential lambda*d^4/4 with lambda>=0, leave wave medium linear. Mass and stiffness units as M115; lambda dimensionless after dividing physical quartic stiffness by K0/a^2. Initially q=d=u=0, field velocity p, ||p||=1. Full autonomous Hamiltonian H=(||velocity||^2+Q^T K Q)/2+lambda*d^4/4 is conserved. Bare detector energy D_lambda=(u^2+Omega^2*d^2)/2+lambda*d^4/4 has rate kappa*(q_j-d)*u. Thus measured energy includes its nonlinear storage, not merely kinetic or quadratic energy. No primes/zeta inputs.

At any translated contact j, let a=kappa*p_j/6. Linear detector d0=a*t^3+O(t^5), u0=3*a*t^2+O(t^4). Subtract the lambda=0 exact dynamics at identical preparation: delta Q''=-K delta Q-lambda*e_d*(d0+delta d)^3. Analytic solutions (finite polynomial vector field) give delta d''=-lambda*a^3*t^9+O(t^11), delta d=-lambda*a^3*t^11/110+O(t^13), delta u=-lambda*a^3*t^10/10+O(t^12). The feedback into the linear wave is retained in K. Consequently delta D = u0*delta u + lambda*d0^4/4 + O(t^14) = -lambda*a^4*t^12/20+O(t^14). The quadratic detector potential change starts at t^14. The observable is
mean_j(D_lambda-D_0) = -lambda*kappa^4*t^12*mean_j(p_j^4)/25920 + O(t^14).
Time parity follows from even potential and zero initial displacement. This is a negative leading correction for hardening; it is not negative detector energy. The linear translated mean is phase-independent (M115), so matched spectral preparations differ in nonlinear mean at order t^12 when their fourth moments differ. The coefficient is fourth order in preparation amplitude and linear in independently calibrated lambda. No generic universal exponent claim. Two-mode matched magnitudes at k=1,3 with relative phase 0 versus pi give fourth-moment ratio 11/7 for N=16,32 (also follows from PA115 variance limits). Zero coupling and zero nonlinearity give exact zero difference.

## Numerical method and result
Direct subtraction of energies at t=.04 loses significant digits (leading nonlinear difference can be ~1e-23, much below the linear energy). Instead rescale Q0=h*x, velocity0=v, delta Q=h^11*Y, delta velocity=h^10*Z, tau=t/h. Integrate the exact coupled difference system x'=v, v'=-h^2*K*x, Y'=Z, Z'=-h^2*K*Y-lambda*e_d*(x_d/h^2+h^8*Y_d)^3. Reconstruct delta D/h^12 by the exact expanded products, not subtraction. All translations solved together but as independent preparations. 192 DOP853 integrations in local container Python, including three time windows h=.16,.08,.04 and a tighter tolerance repeat at .04, for N=16,32, two-mode/inverse-frequency/random magnitude, two phases, two positive coupling/nonlinearity pairs and zero lambda/zero coupling controls. 4608 translated integrations counting the independent columns. All assertions passed. Max normalized full energy drift over nine snapshots 1.66065e-11; max tolerance-refinement discrepancy divided by peak predicted coefficient 1.73851e-7; max fine-time coefficient error 0.00256263, reducing by >3.70 on each halving. Two-mode phase contrast predicted 1.57142857; power-law ratios 2.40709708 and 2.72977728; seeded random ratios 4.58883955 and 9.12069385 for N=16 and 32. Example N=16,kappa=1,lambda=2: measured scaled mean -8.27309960e-7 vs -5.26443325e-7; predicted -8.28872492e-7 vs -5.27464313e-7. Zero controls exactly zero within asserted 1e-25 scaled tolerance. This shows a real phase-dependent response in the ordinary Hamiltonian, and the need to use cancellation-free computations for early-time nonlinear detector calibration.

Limitations: finite ring, quartic hardening, investigator-selected parameters, normalized initial energy, seed and windows; not laboratory data, not interval arithmetic, no independent integration or CI replay. Full energy measured at nine times, not continuously; no direct small-amplitude sweep (analytic prediction only). Relative coefficient uncertainty quoted against peak, not every near-zero contact. This is not an emergent arithmetic spectrum, fundamental RH law or decisive broad falsification.

## Executed replay
~~~python
import numpy as np
from scipy.integrate import solve_ivp

def prep(n,kind,phase):
    k=np.arange(1,n//2); rng=np.random.default_rng(120)
    amp={'two':np.where((k==1)|(k==3),1.,0.),'power':k.astype(float)**-1.,'random':rng.uniform(.4,1.6,len(k))}[kind]
    ang=np.zeros(len(k)) if phase==0 else (np.where(k==3,np.pi,0.) if kind=='two' else rng.uniform(-np.pi,np.pi,len(k)))
    p=np.cos(2*np.pi*np.outer(np.arange(n),k)/n+ang)@amp
    return p/np.linalg.norm(p)

def run(n,kappa,lam,p,h,tol):
    m=n+1; K=np.zeros((m,m)); I=np.eye(n); K[:n,:n]=3*I-np.roll(I,1,0)-np.roll(I,-1,0)
    K[-1,-1]=1.4**2; w=np.zeros(m);w[0]=1;w[-1]=-1;K+=kappa*np.outer(w,w)
    V=np.zeros((m,n));V[:n]=np.stack([np.roll(p,-j) for j in range(n)],axis=1)
    init=np.stack([np.zeros_like(V),V,np.zeros_like(V),np.zeros_like(V)])
    def rhs(t,y):
        x,v,Y,Z=y.reshape(4,m,n)
        f=-h*h*(K@Y); f[-1]-=lam*(x[-1]/h**2+h**8*Y[-1])**3
        return np.stack([v,-h*h*(K@x),Z,f]).ravel()
    sol=solve_ivp(rhs,(0,1),init.ravel(),rtol=tol,atol=tol*.01,method='DOP853',t_eval=np.linspace(0,1,9));assert sol.success
    err=0.
    for a in sol.y.T:
        x,v,Y,Z=a.reshape(4,m,n);q=h*x+h**11*Y;u=v+h**10*Z
        E=np.sum(u*u+q*(K@q),axis=0)+lam*q[-1]**4/2
        err=max(err,np.max(abs(E-1)))
    x,v,Y,Z=sol.y[:,-1].reshape(4,m,n)
    a=x[-1]/h**2; b=v[-1]/h**2
    D=b*Z[-1]+h**8*Z[-1]**2/2+1.4**2*(h**2*a*Y[-1]+h**10*Y[-1]**2/2)+lam*(a+h**8*Y[-1])**4/4
    target=-lam*kappa**4*p**4/25920
    scale=max(np.max(abs(target)),1e-30)
    return D,target,err,np.max(abs(D-target))/scale

def main():
    maxE=maxRef=maxFine=0.; count=0
    for n in [16,32]:
      for kind in ['two','power','random']:
       p0,p1=[prep(n,kind,phase) for phase in [0,1]]
       assert np.max(abs(abs(np.fft.fft(p0))-abs(np.fft.fft(p1))))<1e-12
       for kappa,lam in [(1,2),(.5,.5),(1,0),(0,2)]:
        ratios=[]
        for p in [p0,p1]:
         rows=[run(n,kappa,lam,p,h,1e-11) for h in [.16,.08,.04]]; tight=run(n,kappa,lam,p,.04,2e-13);count+=4
         maxE=max(maxE,tight[2],*(r[2] for r in rows)); scale=max(np.max(abs(tight[1])),1e-30)
         maxRef=max(maxRef,np.max(abs(rows[-1][0]-tight[0]))/scale)
         if kappa*lam:
          assert rows[-1][3]<.01 and rows[-1][3]<.27*rows[-2][3] and rows[-2][3]<.27*rows[0][3]
          maxFine=max(maxFine,rows[-1][3]);ratios.append([tight[0].mean(),tight[1].mean(),rows[-1][3]])
         else: assert np.max(abs(tight[0]))<1e-25
        if kappa*lam: print(n,kind,kappa,lam,ratios, 'pred phase ratio',ratios[0][1]/ratios[1][1])
    assert maxE<1e-10 and maxRef<1e-5
    print('count',count,'energy',maxE,'ref',maxRef,'fine',maxFine)
if __name__=='__main__':main()
~~~

Manager handoff: M115 extension now has exact first nonlinear mean correction, signed and with reciprocal dynamics. Use the scaled difference system to avoid cancellation in early-time comparisons; do not misidentify generic fourth-moment sensitivity as arithmetic. PA115 variance is complementary, not the same observable. Independent audit should check t^12 coefficient and scope. Next certification: wait for a distinct manager candidate; no additional phase sweeps needed. Prior evidence preserved. P1/G1 OPEN. No notification.
