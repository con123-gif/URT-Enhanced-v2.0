# P-Z93 — material detuning changes the instability exponent
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for local asymptotic derivation, not interval-certified. Manager: audit this new owned note; no fundamental arithmetic discovery. P1/G1 remain open.

Continuity: read AGENTS.md (a45bff80c17a9ffcfe344ffd61366806e726226d), BOARD.md opening, ZERO_EXCLUSION.md opening (9dcabf1ba040d76f45dab7bf44ae760000c9a525), RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL and CONTINUITY_PROTOCOL openings; Cathedral summary PASS 2026-12-05 17:18:17Z run 47544896652 at 7486a7f, unrelated to this experiment. Exact P-Z92 source commit d9d61ddc7c0c3d515c6d8c99683778d87f45b7a5 read, including model, derivation and receipts. P-Z90–92 are antecedents, not rerun in full; full historical conversations, other ledgers and board tail not exhaustively recovered. No old physical gates, manager board, schedules, registry or workflows changed. One new note, no overwrite.

## Exact model and detuning crossover
Use P-Z92 energy density (|v_t|²+(1+gz)²|v_x|²+M z_t²+c² z_x²+κ² z²)/2, periodic complex v and real zero-mean mediator z, projected force, normalized receiver speed one; carrier v=B exp(i(kx+kt)), e=gB>0. Let k,c,κ>0, M0=c²+κ²/k², q=k+δ, ω0=k−δ. With λ=iω, A=(k+q)²−(ω+k)², Bpoly=(k−q)²−(ω−k)², D=c²q²+κ²+e²k²−Mω², exact characteristic polynomial A Bpoly D−2e²k²[(k+q)² Bpoly+(k−q)² A]=0. Near the lower daughter at positive δ eliminate A; D_eff=D−2e²k²(k+q)²/A. Dressed crossing F(δ)=D_eff(ω0)=c²(k+δ)²+κ²+e²k²−M(k−δ)²−e² k(2k+δ)²/(4δ)=0. At crossing Bpoly'=2δ and J=−D_eff'(ω0)=2M(k−δ)+4e²k²(2k+δ)²(2k−δ)/(8kδ)². For 0<δ<k, J>0; leading local growth r=e k sqrt(δ/J) whenever the expansion is uniform over the splitting scale. Below we justify this in three regimes.

1. Scaled material detuning M=M0+e m, fixed finite real m. Set δ=e d, a=2k(M0+c²), b=m k². F(e d)/e→a d−b−k³/d. Positive root d=(b+sqrt(b²+4ak³))/(2a) is simple, giving δ=e d+O(e²). J→J0=2M0 k+k³/(2d²)>0. With ω=ω0+e^(3/2)w, dividing Bpoly D_eff−2e²k²δ² by e⁴ yields −2d J0 w²−2k²d². Simple complex roots give r/e^(3/2)→C=k sqrt(d/J0). As A=O(e), inverse Taylor expansion has relative error O(sqrt(e)) on this frequency scale. Relative dressed frequency slope S=(a+k³/d²)/J0. The local pair's normalized growth at q=k+δ+2Ce^(3/2)x/S converges to sqrt(max(0,1−x²)) away from |x|=1, by the same quadratic expansion with linear detuning. Thus the 3/2 law survives O(e) material errors but its coefficients vary with m.

2. Fixed M<M0: δ=e² a0+O(e⁴), a0=k/(M0−M), by F(e² a)/1→k²(M0−M)−k³/a and simple positive root. Here A=O(e²), J~e^(−2) k³/(2a0²), hence r~sqrt(2) k e³/(M0−M)^(3/2). For rigor set ω=ω0+e³ w; A inverse Taylor is uniform since e³/e²→0; Bpoly~2a0 e⁵ w, D_eff~−e k³ w/(2a0²), and the exact reduced polynomial divided by e⁶ tends to −k³ w²/a0−2k² a0². Its two simple imaginary roots give the claimed growth. Other roots not globally classified. This unusually weak instability persists even below bare resonance. It is a local branch, not a claim of global maximum.

3. Fixed M>M0: F at e=0 is strictly increasing for 0<δ<k, with opposite endpoint signs, hence unique δ* in (0,k). δ=δ*+O(e²). A remains nonzero, J→2M(k−δ*); the frequency splitting is O(e). The same simple-root expansion gives r~e k sqrt(δ*/[2M(k−δ*)]). No universal exponent: crossing the bare threshold changes local growth from cubic to 3/2 to linear, as a function of coupling-amplitude e. Neither the growth law nor the absolute wavenumber is material-independent. Rates are inverse time in normalized speed units, multiply by receiver speed for physical units; the amplitude e is dimensionless in this normalization. This is a measurable prediction of the chosen Hamiltonian, not arithmetic. At fixed material, scan q at several amplitudes; resolve q spacing much smaller than the local bandwidth O(r) (S stays nonzero). Below threshold, long observation times O(e^-3) and finite-size resolution are severe limitations.

## Executed receipt
Local container, OPENBLAS_NUM_THREADS=1 python /tmp/pz93.py, and python /tmp/pz93mp.py, exit 0. All programmed assertions passed. k=1,c=.5,κ=.2, M0=.29. 25 scaled-detuning crossing eigenvalue evaluations, 25 band evaluations, 16 fixed-detuning crossing evaluations, 3 additional center rates and 729 matrix propagations of independently seeded q blocks. At e=.00025 scaled growth ratios to theory for m=-3,-1,0,1,3: 1.0002792,1.0002812,1.0000281,.9995349,.9984149. At e=.0005 fixed M=.16,.22,.36,.5 ratios: .9871256,.9978407,1.00000366,1.00000095. Double precision loses accuracy for cubic splitting of near-degenerate roots. Independent 65-digit polynomial root evaluations (six, mpmath) at e=.00002: ratios .99999996254438064 and .99999984755105249 for M=.16,.22, respectively; residuals <7e-88. At e=.0005 high precision ratios .99997659099671143,.99990473191956853. These are numerical roots, not interval certification.

Finite-time spectral competition control: M=.22,.29,.36, e=.003, 81 offsets within ±2 normalized local half-widths, flat/inverse-offset power/random amplitudes, independent random phases, same unit seed norm. After eight local inverse growth times, lower daughter displacement power fraction inside nominal |x|<1 was >.9999706 in all nine preparations; peak |x|≤.25. Unlike P-Z92 per-mode normalization, this compares total output spectral power, but only in a deliberately narrow window and linear independent blocks, not nonlinear broadband competition. Absolute peak scales remain material-dependent. Very long propagation below threshold may accumulate numerical conditioning error; no independent integrator or full nonlinear run this cycle. The analytic asymptotics and high precision polynomial checks are the primary evidence. Model, materials and seed window investigator-selected; no laboratory or arithmetic spectrum. The cubic law falsifies universal 3/2 scaling for this mechanism, not RH-as-physics in general.

## Replay (double precision)
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import expm
k=1.; c=.5; kap=.2; M0=c*c+kap*kap
def block(q,e,M):
    P,R=k+q,k-q
    L=np.zeros((6,6),complex);L[:3,3:]=np.eye(3)
    L[3,0]=k*k-P*P;L[4,1]=k*k-R*R;L[3,3]=-2j*k;L[4,4]=2j*k
    L[3,2]=-2*e*k*P;L[4,2]=-2*e*k*R
    L[5,0]=-e*k*P/M;L[5,1]=-e*k*R/M;L[5,2]=-(c*c*q*q+kap*kap+e*e*k*k)/M
    return L
def F(d,e,M):
    return c*c*(k+d)**2+kap*kap+e*e*k*k-M*(k-d)**2-e*e*k*(2*k+d)**2/(4*d)
def center(e,M):return brentq(lambda d:F(d,e,M),1e-14,k,xtol=1e-15)
def rate(q,e,M):return max(np.linalg.eigvals(block(q,e,M)).real)
def coeff(m):
    a=2*k*(M0+c*c);b=m*k*k
    d=(b+np.sqrt(b*b+4*a*k**3))/(2*a)
    J=2*M0*k+k**3/(2*d*d)
    return d,np.sqrt(k*k*d/J),(a+k**3/d**2)/J
for m in [-3,-1,0,1,3]:
    d0,C,S=coeff(m)
    for e in [.004,.002,.001,.0005,.00025]:
        M=M0+e*m; d=center(e,M); rr=rate(k+d,e,M)
        print('scaled',m,e,d/e/d0,rr/(C*e**1.5))
    assert abs(d/e/d0-1)<.015 and abs(rr/(C*e**1.5)-1)<.015
    for x in [-1.5,-.75,0,.75,1.5]:
        rr=rate(k+d+2*C*e**1.5*x/S,e,M)/(C*e**1.5)
        assert abs(rr-np.sqrt(max(0,1-x*x)))<.15,(m,x,rr)
for M in [.16,.22,.36,.5]:
    if M<M0:
        alpha=3; C=np.sqrt(2)*k/(M0-M)**1.5
    else:
        ds=brentq(lambda d:F(d,0,M),1e-12,k)
        alpha=1; C=k*np.sqrt(ds/(2*M*(k-ds)))
    for e in [.004,.002,.001,.0005]:
        d=center(e,M); r=rate(k+d,e,M)
        print('fixed',M,e,d,r,r/(C*e**alpha))
    assert abs(r/(C*e**alpha)-1)<.035
rng=np.random.default_rng(931205)
e=.003
for M in [.22,.29,.36]:
    d=center(e,M); q0=k+d; r=rate(q0,e,M)
    A=8*k*d; P=2*k+d; w0=k-d
    J=2*M*w0+4*e*e*k*k*P*P*(w0+k)/A**2
    slope=(2*c*c*(k+d)+2*M*(k-d)+e*e*k**3/d**2-e*e*k/4)/J
    xs=np.linspace(-2,2,81); qs=q0+2*r*xs/slope
    for kind in ['flat','power','random']:
        a={'flat':np.ones(len(qs)),'power':(np.abs(xs)+.25)**-1,'random':rng.uniform(.1,1,len(qs))}[kind];a/=np.linalg.norm(a)
        phase=rng.uniform(0,2*np.pi,len(qs)); out=[]; ini=[]
        for q,amp,ph in zip(qs,a,phase):
            v=np.array([0,0,amp*np.exp(1j*ph),0,0,1j*amp*np.exp(1j*ph)])
            v1=expm(block(q,e,M)*(8/r))@v
            out.append(abs(v1[1])**2);ini.append(abs(v[2])**2)
        out=np.array(out); frac=out[np.abs(xs)<1].sum()/out.sum(); peak=xs[np.argmax(out)]
        print('control',M,kind,'peak',peak,'band fraction',frac)
        assert frac>.80 and abs(peak)<.8
print('all assertions passed')
~~~

## Replay (65 digit polynomial)
~~~python
import mpmath as mp
mp.mp.dps=65
k=mp.mpf(1);c=mp.mpf('.5');kap=mp.mpf('.2');M0=c*c+kap*kap
for M in [mp.mpf('.16'),mp.mpf('.22')]:
  C=mp.sqrt(2)*k/(M0-M)**mp.mpf('1.5');a=k/(M0-M)
  for e in map(mp.mpf,['.0005','.0001','.00002']):
    def F(d):return c*c*(k+d)**2+kap*kap+e*e*k*k-M*(k-d)**2-e*e*k*(2*k+d)**2/(4*d)
    d=mp.findroot(F,(a*e**2*.99,a*e**2*1.01));q=k+d;w0=k-d
    def f(w):
      A=(k+q)**2-(w+k)**2; B=(k-q)**2-(w-k)**2; D=c*c*q*q+kap*kap+e*e*k*k-M*w*w
      return A*B*D-2*e*e*k*k*((k+q)**2*B+(k-q)**2*A)
    w=mp.findroot(f,(w0+1j*C*e**3,w0+1.01j*C*e**3),tol=mp.mpf('1e-60'));ratio=abs(w.imag)/(C*e**3)
    print(str(M),str(e),mp.nstr(ratio,17),mp.nstr(abs(f(w)),5));assert abs(ratio-1)<mp.mpf('.0001')
~~~

RESUME HERE: do not further optimize material-dependent acoustic resonance; its local scale is not universal. Next test independently specified dilation-invariant wave geometry (e.g. energy-conserving radial wave on a metric cone with scale-free boundary), derive its logarithmic-coordinate dynamics and measure whether any discrete spectrum arises without introducing boundary scales. Compare ordinary flat and generic power-law radial controls; distinguish dimensional logarithmic coordinate from physical time. Manager audit requested here; no user-facing milestone claimed.
