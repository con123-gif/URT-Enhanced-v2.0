# PS3 — Conservative cusp escape channel: a geometric resonance-width plateau
2026-12-01. Scattering/time lane only. Preflight AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972; continuity 61459cfddab270c187cf628ed60b84749d290a0c; BOARD.md 8fea21a49a7ce8627f8ee3a878fa49dfd37a602b latest handoff PS2; MANUSCRIPT.md 06fbd8114cc009cbc8966789e3012c90d6e62b95; PS2 tail in SCATTERING.md read. New separate lane-owned note to preserve prior evidence. Prior full historical conversations not recovered; current explicit directives and board ledger used. Status: exact effective-model equations and locally executed numerical experiment; physical identification OPEN, no laboratory validation, no CI assertion. For manager audit. No arithmetic quantities used in generator, controls, or root seeds.

## Independent dynamics and conservation
Continue PS2 with q=0,1,2 and a star junction G=[[2,-1,-1],[-1,1,0],[-1,0,1]]. Left leads have constant potentials 1/4+q^2, right horn has 1/4+q^2 exp(2x). Dimensionless x is distance / curvature radius ell; tau=ct/ell; Omega=omega ell/c; k=sqrt(Omega^2-1/4). The conjugated wave operator is self-adjoint, with continuous fields and derivative jump Gf at zero. The positive conserved energy is bulk 1/2 integral (|f_tau|^2+|f_x|^2+V|f|^2) plus 1/2 f(0)^*Gf(0); integration by parts cancels its interface flux. This is an effective truncated channel junction, not an exact full modular surface. q=0 on right carries true outgoing flux, q=1,2 turn; q=0 threshold Omega^2=1/4 is distinct from the q=1,2 left thresholds. For k>2 use F=diag(1,K_ik(1),K_ik(2)), D=diag(ik,K'_ik(1),2K'_ik(2)), P=diag(k,sqrt(k^2-1),sqrt(k^2-4)), Q=sqrt(P). Left reflection R=2i QF(D-GF+iPF)^(-1)Q-I. Right output from left incidence is row zero of R plus (1,0,0); reciprocity fixes opposite transmission, right reflection R00 (same q=0 local impedance on both sides). Thus full 4x4 S is symmetric and unitary. Poles on the outgoing sheet solve det(D-GF+iPF)=0. For k<1 left nonzero modes are evanescent: choose p_j=i sqrt(q_j^2-k^2). At k=0 their decaying right logarithmic derivatives are strictly negative. Schur reduction gives effective positive static junction strength 2 - sum_j 1/(1+q_j-m_j(0))>0 (m_j=D_j/F_j); hence the q=0 transmission vanishes quadratically in k in power as k approaches zero, whereas decoupled q=0 transmits perfectly. This is ordinary threshold impedance physics, not a universal decay rate.

For k>2, eliminating turning modes gives r00=2ik/(2ik-2-b^T A^(-1)b)-1, A=diag(m_j+ip_j-1), b=(1,1), m_j real on real axis except simple boundary poles where use the continuous F,D formula. Since |A^(-1)|<=1/p_min, replacing reflecting horns by matched outgoing leads changes r00 by O(k^-2) uniformly at high real k; the calibrated return energy is O(k^-4). This is independent of any arithmetic. Define calibrated return as reflected waveform minus matched-junction waveform, not separately conserved power. Each is from a passive system; total S flux tested separately.

## Distinguishing width from threshold: one turning channel controls
Use q=0 and q=1, G=g[[1,-1],[-1,1]], g>0. General exponential rate a>0 gives V=a^2/4+q^2 exp(2ax), k=sqrt(Omega^2-a^2/4), p=sqrt(k^2-q^2). Curvature radius in these coordinates is ell/a, so do not keep the curvature threshold fixed when changing a. Decaying solution K_(ik/a)(q exp(ax)/a). Eliminating q=0 gives m+ip=g+g^2/(2ik-g). The full-line right reflection gamma ratio is r_inf=Gamma(ik/a)/Gamma(-ik/a)*(q/(2a))^(-2ik/a). At fixed x=0 the two incoming/outgoing Bessel series, after factoring exp(+-ikx), have amplitude 1+O(1/k) and logarithmic derivative corrections O(1/k) as Re k grows with bounded imaginary part: this follows directly from the I-series denominators (1+-ik/a)_j, bounded below in magnitude by (Re k/a)^j, with fixed z=q/a and factorial convergence, including differentiated series. The boundary condition consequently requires r_inf=(2ik/g)(1+O(1/k)). For k=X-iy, y bounded and positive, Stirling gives log|r_inf|=(2y/a)log(2X/q)+O(1/X) uniformly on compact y intervals. Any such large pole sequence therefore satisfies
 y = a log(2X/g)/(2 log(2X/q)) + O(1/(X log X)).
In particular y tends to a/2, if the sequence exists in this strip. The pole balance explains why q=g yields an especially flat plateau (not evidence of exact universal damping). No all-poles theorem or pole-count completeness claimed. Flat length-one hard wall has r=-exp(2ip), so its pole depth instead grows approximately log(2X/g)/2. This mechanism is the competition between round trip delay ~2log(k)/a and interface amplitude reflection ~g/(2k), not the opening threshold. In a true modular cusp the conventional scattering coefficient is Lambda(2s-1)/Lambda(2s), Lambda(z)=pi^(-z/2)Gamma(z/2)zeta(z); poles due to rho/2 would lie at Im k=-(1-beta)/2 in the outgoing convention s=1/2-ik (opposite signs of real frequencies are immaterial). RH would require depth 1/4 in curvature units, not this model's depth 1/2 for a=1. Changing a to 1/2 yields depth 1/4 only in the original coordinate units, changes the continuum threshold to 1/16, and leaves curvature-normalized depth 1/2. Therefore the resemblance of a horizontal pole line cannot alone select RH. No zeta modes or prime statistics derived. PS2 exponential delay is retained, now with an independent observable of leakage.

## Executed receipt
Local container Python, OPENBLAS_NUM_THREADS=1, NumPy/SciPy/mpmath, exit 0 for both scripts. No remote CI. Pulse centered at Omega=8,16,32,64, compact cosine-squared spectral amplitude on +-4, flux normalization, FFT convention exp(-i Omega tau). Matched reference is a second passive system with outgoing nonzero modes on both sides. Flat control has hard wall at x=1 (same integrated area per circumference at a=1); decoupled G=0 is exact zero-return control. Mesh 6000/12000 and frequency step .025/.0125 jointly varied. Pole search uses analytic Bessel at complex k and gamma phase seeds, no zeta inputs. Numerical residuals are not certified enclosing disks or a complete search.

Pulse output (center, cusp calibrated echo power / incident power, largest return peak tau in (0.5,30), flat echo power, flat peak tau, mean left conversion into q=1,2):
8, 2.851393289e-5, 5.55301045, 7.060948208e-5, 2.11689349, .01638717561
16, 1.539013789e-6, 5.39961237, 3.9662909998e-6, 2.02485464, .00395109715
32, 1.517166023e-7, 7.54718548, 2.405187259e-7, 2.00951483, .00097923138
64, 9.073670154e-9, 8.75136039, 1.492692010e-8, 2.00184493, .00024430773
Refined cusp powers: 2.851393344e-5,1.539013752e-6,1.517165995e-7,9.073668416e-9. Refined peak times unchanged except 64 ->8.74369049. All pulse echo power refinements within .01 relative, full S flux defect <=2.443e-15, decoupled |r|<=3.331e-16. >.99990 cusp calibrated spectral residual power in positive time window 0.5..30 by discrete FFT. Finite-band pulse is not strictly causal; this fraction is only diagnostic. Peak time not monotone at low centers because two returns interfere; don't mistake peak for mean group delay.

3-mode complex roots (target, seed channel, complex root):
12,1,12.18338951253-.5004576232948i
12,2,11.76356100544-.642454395563i
24,1,23.64908561367-.5001077600245i
24,2,23.85531916557-.6095846639485i
48,1,48.02901239125-.5000199692725i
48,2,47.69761494991-.5897393747122i
96,1,96.23968550693-.5000046858214i
96,2,95.64207175908-.5000061037218i
Last q=2 seed evidently lands in a q=1-like depth family; no channel assignment inferred from seed alone. All normalized determinant residuals <=3.4e-24.

Independent 2-channel controls: depths at target 24,48,96:
a=1,g=.5: .59001767261,.57595090745,.56589518773
a=1,g=1: .50005801412,.50001187341,.50000256593
a=1,g=2: .41039803265,.42413282721,.43412269620
a=.5,g=1: .25002843812,.25000598346,.25000128729
a=2,g=1: 1.00012056123,1.00002336870,1.00000509690
flat a=1,g=1: 1.94113492738,2.29692995500,2.63177024607.
All normalized control determinant residuals <3e-27. The single-turning-channel prediction agrees with measured depths to <.003 at these targets, including flat. Values are not fitted; a,g selected before root solving. Physical time amplitude decay rate of an isolated pole is (c/ell)*(-Im sqrt(a^2/4+k^2)); energy rate twice it; a broadband response need not be a single exponential (threshold branch cuts, interference and residues). These are distinct from pole-depth statistics and from spectral gap. Model-specific, known-type scattering mechanism; novelty and universal physics unsupported, no user notification.

## Reproduction
Code below retains the actual numerical operations and thresholds (omits only duplicated print formatting). Requires numpy, scipy, mpmath. Run locally. The phase convention and controls are explicit.
```python
import numpy as np
from scipy.fft import fft,fftfreq
from scipy.special import loggamma
from scipy.optimize import brentq
import mpmath as mp
q=np.array([1.,2.]);G=np.array([[2.,-1.,-1.],[-1.,1.,0.],[-1.,0.,1.]])
def cusp(k,N=6000,margin=3.):
    k=k[:,None]; X=np.log(margin*k/q); dx=X/N
    f=np.zeros_like(X); d=np.ones_like(X)
    for j in range(N):
        V=q*q*np.exp(2*(X-(j+.5)*dx))-k*k
        b=np.sqrt(abs(V)); a=b*dx
        co=np.where(V>=0,np.cosh(a),np.cos(a))
        si=dx*np.where(V>=0,np.sinc(a/(1j*np.pi)).real,np.sinc(a/np.pi))
        f,d=co*f-si*d,co*d-V*si*f
        scale=np.maximum(abs(f),abs(d)/k);f/=scale;d/=scale
    return f,d
def scatter(k,f,d,g):
    p=np.sqrt(k[:,None]**2-np.array([0.,1.,4.]));Q=np.eye(3)*np.sqrt(p)[:,None,:]
    f=np.column_stack([np.ones(len(k)),f]);d=np.column_stack([1j*k,d])
    F=np.eye(3)*f[:,None,:];D=np.eye(3)*d[:,None,:];P=np.eye(3)*p[:,None,:]
    R=2j*Q@F@np.linalg.solve(D-g@F+1j*P@F,Q)-np.eye(3)
    tr=R[:,0,:].copy();tr[:,0]+=1
    S=np.empty((len(k),4,4),complex);S[:,:3,:3]=R;S[:,3,:3]=tr;S[:,:3,3]=tr;S[:,3,3]=R[:,0,0]
    err=np.max(abs(S.conj().transpose(0,2,1)@S-np.eye(4)));assert err<1e-10
    return S,err
def pulse(c,N=6000,step=.025):
    om=c+np.arange(-160,161)*step if step==.025 else c+np.arange(-320,321)*step
    k=np.sqrt(om*om-.25);p=np.sqrt(k[:,None]**2-q*q);w=np.cos(np.pi*(om-c)/8)**2
    f,d=cusp(k,N);S,e=scatter(k,f,d,G);flat,ef=scatter(k,np.sin(p),-p*np.cos(p),G)
    A=2j*k[:,None,None]*np.eye(3)-G[None,:,:]
    A[:,1,1]=2j*p[:,0]-1;A[:,2,2]=2j*p[:,1]-1
    r_match=2j*k*np.linalg.inv(A)[:,0,0]-1
    dec,ec=scatter(k,f,d,np.zeros((3,3)))
    def echo(r):
        z=w*(r-r_match);nfft=32768;t=2*np.pi*fftfreq(nfft,step)
        y=abs(fft(z,nfft))**2;idx=(t>0.5)&(t<30)
        peak=t[np.flatnonzero(idx)[np.argmax(y[idx])]]
        return np.sum(abs(z)**2)/np.sum(w*w),peak,np.sum(y[idx])/np.sum(y)
    conv=np.sum(w*w*np.sum(abs(S[:,1:3,0])**2,axis=1))/np.sum(w*w)
    print(c,N,step,max(e,ef,ec),echo(S[:,0,0]),echo(flat[:,0,0]),conv,max(abs(dec[:,0,0])))
    return np.array(echo(S[:,0,0]))
for c in (8.,16.,32.,64.):
    a=pulse(c);b=pulse(c,12000,.0125);assert abs(a[0]/b[0]-1)<.01
mp.mp.dps=26
def data(k,q):
    f=mp.besselk(1j*k,q);d=-q/2*(mp.besselk(1j*k-1,q)+mp.besselk(1j*k+1,q));return f,d
def det(k):
    f,d=data(k,1);h,e=data(k,2)
    sc=mp.exp(mp.pi*k/2)*mp.sqrt(k);f*=sc;d*=sc;h*=sc;e*=sc
    a=d+(1j*mp.sqrt(k*k-1)-1)*f;b=e+(1j*mp.sqrt(k*k-4)-1)*h
    return ((2j*k-2)*a*b-f*b-h*a)/(k*k)
def phase(k,q):
    return 2*np.imag(loggamma(1j*k))-2*k*np.log(q/2)
for target in (12,24,48,96):
    for a in (1,2):
        n=round((phase(target,a)-np.pi/2)/(2*np.pi))
        x=brentq(lambda k:phase(k,a)-np.pi/2-2*np.pi*n,target-3,target+3)
        guess=x-.5j
        r=mp.findroot(det,(guess,guess+.015+.02j),tol=mp.mpf('1e-19'),maxsteps=40)
        assert abs(det(r))<mp.mpf('1e-12');print(target,a,x,mp.nstr(r,13),mp.nstr(abs(det(r)),4))
mp.mp.dps=30
for a,g in [(1,.5),(1,1),(1,2),(.5,1),(2,1)]:
    def ddet(k):
        v=1j*k/a;z=1/a
        f=mp.besselk(v,z);d=-(mp.besselk(v-1,z)+mp.besselk(v+1,z))/2
        fac=mp.exp(mp.pi*k/(2*a))*mp.sqrt(k)
        return ((2j*k-g)*(d+(1j*mp.sqrt(k*k-1)-g)*f)-g*g*f)*fac/k
    def phase(k):return 2*np.imag(loggamma(1j*k/a))-2*k/a*np.log(1/(2*a))
    for k0 in [24,48,96]:
        n=round((phase(k0)-np.pi/2)/(2*np.pi))
        x=brentq(lambda x:phase(x)-np.pi/2-2*np.pi*n,k0-3,k0+3)
        y=a*np.log(2*x/g)/(2*np.log(2*x))
        r=mp.findroot(ddet,(x-1j*y,x+.01-1j*(y+.01)),tol=mp.mpf('1e-23'))
        assert abs(ddet(r))<mp.mpf('1e-16')
        print(a,g,k0,mp.nstr(r,14),y,mp.nstr(abs(ddet(r)),4))
for k0 in [24,48,96]:
    p0=np.pi*round((np.sqrt(k0*k0-1)+np.pi/4)/np.pi)-np.pi/4
    x=np.sqrt(p0*p0+1);y=np.log(2*x)/2
    def dflat(k):
        p=mp.sqrt(k*k-1);f=mp.sin(p);d=-p*mp.cos(p)
        return ((2j*k-1)*(d+(1j*p-1)*f)-f)/k
    r=mp.findroot(dflat,(x-1j*y,x+.01-1j*(y+.01)),tol=mp.mpf('1e-23'))
    assert abs(dflat(r))<mp.mpf('1e-16');print('flat',k0,mp.nstr(r,14),y,mp.nstr(abs(dflat(r)),4))
```

## Limitations and resume
P1 still OPEN. The pole-line resemblance and logarithmic delay are physically generated but generic geometric effects; no arithmetic structure, measured physical constants or RH evidence. Model has only three channels, local delta coupling and ideal nondispersive wave dynamics. No claim of full complex spectrum, numerical pole enclosure or experiment in material. Literature context only: Hunsicker, Roidos, Strohmaier, J Spectr Theory 4 (2014) 177–209, DOI 10.4171/JST/66 (generalized polynomial cusps, not this specific exponential junction). Next action: replace singular delta coupling by smooth finite-width conservative interface with independently fixed profile and test the resonance-depth scaling against its reflection order; determine whether the plateau survives physical regularization and threshold tail. Manager can audit this note; no edits to board, existing files, protected workflows, gates or schedules.
