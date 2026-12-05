# P-Z92 — degenerate threshold: amplitude-induced sideband instability

2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the local asymptotic result, numerical checks not interval certified. Manager: independently audit this owned note; no fundamental arithmetic discovery or broad falsification established. P1/G1 remain open.

Continuity: retrieved AGENTS.md, beginnings of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, ZERO_EXCLUSION.md (Z1/Z2), BOARD.md, and exact preceding P-Z91 commit 6719188944a5768673959adcffc2cac360975c03. Latest Cathedral summary PASS at 2026-12-05 16:19:48Z, run 47538916732, b9c9e06, predates this computation. Prior P-Z90 and P-Z91 model definitions/receipt available from P-Z91; prior current-conversation summaries P-Z82–91 not independently rerun. Full historical transcripts, board tail, other auxiliary ledgers and native Cathedral registry not exhaustively recovered. No change to old gates, registry, schedules, workflows or manager board.

## New local theorem and physical prediction

Continue the P-Z91 autonomous energy density (|v_t|²+(1+gz)²|v_x|²+M z_t²+c²z_x²+κ²z²)/2, periodic complex receiver v, real zero-mean mediator z; projected mediator force, receiver speed normalized to one. Carrier v=B exp(i(kx+kt)), k>0, epsilon=gB>0. All material coefficients are inputs, no arithmetic frequencies. P-Z91 isolated resonance asymptotics breaks down at M=c²+(κ/k)² (q*=k). Here derive the dressed crossing instead.

Use frequency ω with λ=iω and δ=q-k. At ω0=k-δ the daughter factor Bpoly=δ²-(ω-k)² vanishes. Eliminate upper acoustic mode via A=(k+q)²-(ω+k)², nonzero near ω0 for δ≠0. Write D_eff=c²q²+κ²+epsilon²k²-Mω²-2epsilon² k²(k+q)²/A. Exact dispersion for the remaining modes is Bpoly D_eff-2epsilon²k²δ²=0. At ω0, A=8kδ. Thus at the bare threshold M=c²+κ²/k² the dressed crossing solves

F(δ)=2k(M+c²)δ+(c²-M)δ²+epsilon²k²-epsilon² k(2k+δ)²/(4δ)=0.

Set δ=epsilon d. F(epsilon d)/epsilon = 2k(M+c²)d-k³/d+O(epsilon), analytic near either nonzero simple root. IFT gives δ_±=±epsilon d0+O(epsilon²), d0=k/sqrt(2(M+c²)). At either crossing, derivative of D_eff with respect to ω at ω0 tends to -k(3M+c²), since A'= -2(ω+k). Bpoly'=2δ. Their product is negative for δ_+, positive for δ_-. At δ_+, use ω=ω0+epsilon^(3/2)w. Divide dispersion by epsilon^4: leading equation -2 d0 k(3M+c²)w²-2k²d0²=0. Its simple imaginary roots give a real exponential growth rate

Re λ_+=epsilon^(3/2) C + O(epsilon²), C=sqrt(k d0/(3M+c²)).

At δ_- the local pair splits in real frequency instead. This is a local spectral statement, not global stability. At q=k exactly the zero-wavenumber daughter decouples; its constant-displacement equation has a repeated zero physical frequency (free translation), not exponential instability. The coupled A,D subsystem has a real-frequency avoided crossing for sufficiently small epsilon: expanding about ω=k gives leading (ω-k)²=epsilon² k²/M, and the other two roots are isolated real roots. No uniform matrix-eigenvalue accuracy is asserted at a defective free mode.

Along ω0(q), F'(δ_+) tends to 4k(M+c²). The dressed root's frequency relative to the daughter thus varies with slope S=4(M+c²)/(3M+c²). On q=k+δ_+ + 2 epsilon^(3/2) C x/S for fixed |x|≠1, repeating the scaled expansion gives limiting growth divided by epsilon^(3/2) C = sqrt(max(0,1-x²)) for this pair, with frequency error O(epsilon²) away from band edges. Justification: A is O(epsilon) and nonzero in this scaling, its inverse Taylor expansion has relative remainder O(sqrt(epsilon)); D_eff curvature O(1/epsilon) gives O(epsilon²) error on frequency excursions O(epsilon^(3/2)); the scaled quadratic has simple roots away from edges. Other modes: exact dark root at iq, two remaining isolated real-frequency roots away from the crossing neighborhood and one further split mode at O(epsilon) separation, simple real by the real polynomial/continuity argument. This is a nonuniform boundary layer, not the original P-Z91 O(epsilon) growth law. A nonzero-amplitude instability survives at the *bare* material threshold, although coupling vanishes at the exact zero-wavevector daughter. No universal golden or prime scale: d0,C,S depend explicitly on measurable material parameters.

Prediction: tune M to c²+(κ/k)² using independently measured receiver and mediator dispersion, vary B at fixed g, scan offset. Expect q_peak-k proportional to gB and peak growth and width proportional to (gB)^(3/2), not gB. Negative-offset dressed crossing has no corresponding exponential pair. Receiver speed one means k and q inverse length and rate expressed in inverse-length time units. For physical receiver speed v0 multiply rates by v0. Test in long periodic rings or continuum/Bloch geometry; spacing in q must be much smaller than band width. Exact bare-threshold tuning and finite-size resolution are limitations, not free fits.

## Executed receipt

Local container, OPENBLAS_NUM_THREADS=1 python /tmp/pz92.py and /tmp/pz92nl.py, both exit 0, all programmed assertions passed. Three material pairs (c,κ)=(.5,.2),(.8,.4),(.2,.9), k=1; M fixed by bare threshold. 21 positive and 21 negative crossing eigenvalue evaluations plus 21 at q=k, 15 band evaluations, 162 uncoupled evaluations including repeated assertion, 243 matrix exponentials, one eigenvector computation and two full nonlinear integrations. For epsilon=.0003125 positive-center growth ratios relative to asymptotic: 1.00003493335,1.00002413235,1.00009089772. Maximum negative-center real part 3.7e-13 (roundoff); q=k defective eigenvalue calculations returned spurious real parts up to 3.19e-8, not used as a stability certificate. Max difference from leading normalized band on five test offsets across three materials <.019. Flat, inverse-square-offset and randomized amplitudes/phases propagated with independent q blocks: normalized peak growth 1.00044252713 at x=.05 in all three. These per-mode norm ratios necessarily cancel the seed amplitude/phase; they test measured growth rather than spectral power competition, not broadband nonlinear selection. Uncoupled max real part 2.70e-13.

Nonlinear check: full 256-point Fourier collocation periodic autonomous system (period 48π, k=1, q=25/24), skew spectral derivative with zero Nyquist derivative; exact discrete energy by skew adjointness, no de-aliasing, no spatial refinement. Carrier amplitude 1, epsilon=0.043258459147087 chosen from F=0 for commensurate q (not fitted to observed growth). Linear eigenvalue 0.0083840874263+0.9581310811194i. Eigenmode seed norm 1e-7, full state integrated to four inverse growth times. DOP853 tolerances 2e-9 and 2e-10, 12011 and 16019 RHS evaluations. Daughter amplitudes at 0,2,4 inverse growth times for refined run: 7.05081805e-8,5.20988817e-7,3.84961479e-6. Growth ratios 0.99999882865 and 0.99999989569; max energy errors 2.846e-8 and 2.115e-9. These are near-linear finite-time nonlinear integrations, not saturation or generic seed tests. Model and experiment parameters investigator-selected; no laboratory, interval-certified or fundamental RH result. No zeta or arithmetic frequency was encoded or detected.

## Replay (linear), save as pz92.py
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import expm
k=1.
def block(q,e,M,c,kap):
    P,R=k+q,k-q
    L=np.zeros((6,6),complex);L[:3,3:]=np.eye(3)
    L[3,0]=k*k-P*P;L[4,1]=k*k-R*R;L[3,3]=-2j*k;L[4,4]=2j*k
    L[3,2]=-2*e*k*P;L[4,2]=-2*e*k*R
    L[5,0]=-e*k*P/M;L[5,1]=-e*k*R/M;L[5,2]=-(c*c*q*q+kap*kap+e*e*k*k)/M
    return L
def rate(q,e,M,c,kap):return max(np.linalg.eigvals(block(q,e,M,c,kap)).real)
def center(e,M,c,kap,sign=1):
    d0=k/np.sqrt(2*(M+c*c))
    def F(d):
        q=k+d
        return c*c*q*q+kap*kap+e*e*k*k-M*(k-d)**2-e*e*k*(2*k+d)**2/(4*d)
    a,b=sorted([sign*.5*e*d0,sign*1.5*e*d0]);return brentq(F,a,b,xtol=1e-15)
for c,kap in [(.5,.2),(.8,.4),(.2,.9)]:
    M=c*c+kap*kap/k**2;d0=k/np.sqrt(2*(M+c*c));C=np.sqrt(k*d0/(3*M+c*c));S=4*(M+c*c)/(3*M+c*c)
    print('material',M,c,kap,'d0,C,S',d0,C,S)
    for e in [.02,.01,.005,.0025,.00125,.000625,.0003125]:
        d=center(e,M,c,kap);dm=center(e,M,c,kap,-1);r=rate(k+d,e,M,c,kap);rn=rate(k+dm,e,M,c,kap)
        print('e',e,'d/e',d/e,'growth ratio',r/(e**1.5*C),'negative',rn,'q=k',rate(k,e,M,c,kap))
        assert rn<1e-8
    assert abs(d/e/d0-1)<.01 and abs(r/(e**1.5*C)-1)<.01
    for x in [-1.5,-.75,0,.75,1.5]:
        q=k+d+x*2*e**1.5*C/S; rr=rate(q,e,M,c,kap)/(e**1.5*C); pred=np.sqrt(max(0,1-x*x));print('band',x,rr,pred);assert abs(rr-pred)<.08
c,kap=.5,.2;M=c*c+kap*kap;d0=1/np.sqrt(2*(M+c*c));C=np.sqrt(d0/(3*M+c*c));S=4*(M+c*c)/(3*M+c*c);e=.00125;d=center(e,M,c,kap);xs=np.linspace(-2,2,81);qs=1+d+xs*2*e**1.5*C/S;rng=np.random.default_rng(921205)
for label in ['flat','power','random']:
    a={'flat':np.ones(len(qs)),'power':(qs-1)**-2,'random':rng.uniform(.2,1,len(qs))}[label];a/=np.linalg.norm(a);phase=rng.uniform(0,2*np.pi,len(qs));growth=[]
    for q,amp,p in zip(qs,a,phase):
        v=np.array([0,0,amp*np.exp(1j*p),0,0,1j*amp*np.exp(1j*p)])
        L=block(q,e,M,c,kap);P=expm(L*(6/(e**1.5*C)));v1=P@v;v2=P@v1;growth.append(np.log(np.linalg.norm(v2)/np.linalg.norm(v1))/6)
    j=np.argmax(growth);print('control',label,'peak',xs[j],'growth normalized',growth[j]);assert abs(xs[j])<=.3 and abs(growth[j]-1)<.15
print('uncoupled',max(rate(q,0,M,c,kap) for q in qs));assert max(rate(q,0,M,c,kap) for q in qs)<1e-9
print('ALL ASSERTIONS PASSED')
~~~

## Replay (nonlinear), save next to pz92.py as pz92nl.py
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eig
from pathlib import Path
exec(Path(__file__).with_name('pz92.py').read_text().split('for c,kap in')[0])
c,kap=.5,.2;M=c*c+kap*kap
m=24; j=m+1; q=j/m; d=q-1; N=256
e=np.sqrt((c*c*q*q+kap*kap-M*(1-d)**2)/( (2+d)**2/(4*d)-1 ))
L=block(q,e,M,c,kap); vals,vecs=eig(L);i=np.argmax(vals.real);lam=vals[i];w=vecs[:,i];w*=1e-7/np.linalg.norm(w)
x=np.arange(N)*2*np.pi*m/N; freq=np.fft.fftfreq(N,d=m/N);freq[N//2]=0
D=lambda a:np.fft.ifft(1j*freq*np.fft.fft(a))
carrier=np.exp(1j*x);plus=np.exp(1j*(1+q)*x);minus=np.exp(1j*(1-q)*x);med=np.exp(1j*q*x)
v=carrier+w[0]*plus+w[1].conjugate()*minus
p=1j*carrier+(w[3]+1j*w[0])*plus+(w[4]-1j*w[1]).conjugate()*minus
z=2*np.real(w[2]*med);r=2*np.real(w[5]*med)
y0=np.concatenate([v.real,v.imag,p.real,p.imag,z,r])
def unpack(y):
    a,b,c0,d0,z,r=y.reshape(6,N);return a+1j*b,c0+1j*d0,z,r
def rhs(t,y):
    v,p,z,r=unpack(y);dv=D(v);f=(1+e*z);dp=D(f*f*dv);force=-e*f*abs(dv)**2;dr=(c*c*D(D(z)).real-kap*kap*z+force-force.mean())/M
    return np.concatenate([p.real,p.imag,dp.real,dp.imag,r,dr])
def E(y):
    v,p,z,r=unpack(y);return np.mean(abs(p)**2+(1+e*z)**2*abs(D(v))**2+M*r*r+c*c*D(z).real**2+kap*kap*z*z)/2
def get(y,t):
    v,p,z,r=unpack(y);return abs(np.fft.fft(v)[(m-j)%N]/N)
print('nonlinear e,q,rate',e,q,lam)
for tol in [2e-9,2e-10]:
    times=np.array([0,2,4])/lam.real;sol=solve_ivp(rhs,(0,times[-1]),y0,method='DOP853',rtol=tol,atol=tol*.01,t_eval=times);assert sol.success
    a=np.array([get(y,t) for y,t in zip(sol.y.T,times)]);er=max(abs(E(y)/E(y0)-1) for y in sol.y.T);ratio=np.log(a[-1]/a[1])/2
    print('tol',tol,'nfev',sol.nfev,'amplitudes',a,'rate ratio',ratio,'energy err',er);assert abs(ratio-1)<.015 and er<1e-6
~~~

RESUME HERE: derive detuning robustness of the new boundary layer when M deviates from bare threshold by O(epsilon), then test whether any instability-selection ratio persists without tuning the material to resonance; if not, return to independently generated scale-invariant wave geometries rather than extending a parameter-dependent resonance indefinitely.
