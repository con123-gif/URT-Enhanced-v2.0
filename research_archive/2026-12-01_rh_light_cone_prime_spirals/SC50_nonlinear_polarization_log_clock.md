# SC50 — Autonomous nonlinear broadband polarization exchange and logarithmic phase

2026-12-03. Spiral computation lane; scoped analytic derivation and executed numerical certificate, physical identification pending, independent audit pending. P1/G1 OPEN. No claim of literature novelty or arithmetic selection. Preflight: AGENTS.md, CONTINUITY_PROTOCOL.md, BOARD.md (71263b0d07966051706eb082d9add2a59d9f823b), SPIRAL_COMPUTATION.md (b5cf0ec045a5b69b1d94193f72665477940b01a7), SC49 (539d3c30f123418d7e433683ced7cce9c365954f), SC49 strengthening commit 2c442c5cb1ecd522172cb233c7d796911f5a9950. Board requests autonomous broadband interbranch transfer without two-mode beat preparation. SC18 prepared two-mode forcing; SC42 excluded stationary clock conversion; SC43–49 radial/radiation threshold mechanisms were scoped to different systems. Here neither zero-energy radial escape nor imposed material log modulation is required. Board scanned for related polarization and NLS work; full historical conversations, separate peer reports and old CI not exhaustively retrieved. Separate project only: no Cathedral gates, old queue, workflows, board or schedules edited.

## Model and physical predictions

In physical units start with two degenerate polarization envelopes of a dispersive waveguide or two-component matter wave with common quadratic dispersion and local gauge-invariant nonlinear energy. Below use dimensionless units, dispersion coefficient 1/2 (time and spatial scales chosen accordingly). For a spinor Psi=(a,b), H=integral [|Psi_x|²/2+F(rho,S)] dx, rho=Psi†Psi, S=Psi†sigma_x Psi=2Re(a* b), F=g rho^(m+1)/(m+1)+(kappa/2)rho^(m-1)S², m=1 or 2, g,kappa>=0. Physical F coefficients have units making F energy per length and functional derivative energy times field. This is a chosen reciprocal polarization tensor, not a claim all waveguides have it. i Psi_t=-Psi_xx/2+(F_rho Id+F_S sigma_x)Psi. Total energy and norm conserved, as are the separate +/- polarization norms in the eigenbasis of sigma_x. Physical a,b are fixed detector channels; they can exchange population coherently through the nonlinear term, with no linear splitting or linear mixing. This is population transfer, not a claim of separate conserved energy in each detector polarization (the interaction energy cannot be assigned uniquely).

Use expanding ray coordinate y=x/t for t>=1 and exact invertible transformation Psi=t^(-1/2)exp(i x²/(2t))u(log t,y), then rotate u to the +/- basis. Direct differentiation cancels convective and quadratic phase terms. With tau=log t, n±=|u±|², rho=n++n-, S=n+-n-, the exact equations are
i u±,tau = -exp(-tau) u±,yy/2 + exp((1-m)tau)(F_rho ± F_S)u±.
Here F_rho=g rho^m+(kappa/2)(m-1)rho^(m-2)S² (second term zero for m=1), F_S=kappa rho^(m-1)S.
The actual physical Hamiltonian in ray coordinates is
E=integral [|i y u+exp(-tau)u_y|²/2 + exp(-m tau)F(rho,S)]dy,
and is conserved for the exact solution on R with sufficient decay. The physical Hamiltonian is not the time-dependent generator in tau. The transformed separate +/- norm invariants follow directly by integration by parts. No prime input and no logarithmic time in the autonomous original equation.

Let C=conj(u+)u-. Exact cross coherence derivative:
C_tau = i 2 exp((1-m)tau) F_S C + (i/2)exp(-tau)[conj(u+)u-_,yy-conj(u+_,yy)u-].
The measured a-minus-b population density is 2Re(C). The spatially integrated difference Q therefore obeys
Q_tau=-4 exp((1-m)tau) integral F_S Im(C)dy,
because the dispersion integral is a boundary flux and vanishes for decaying data. Thus the transfer is reciprocal and exactly absent for kappa=0 even with strong common-phase nonlinearity. The original physical energy remains conserved during transfer.

Conditional asymptotic statement (not a general PDE global-existence proof): suppose on a ray both u±,yy are bounded by C0(1+tau)^k for all large tau, with a fixed finite k. Since the nonlinear term is real times u±, the derivative of |u±| in absolute value is at most exp(-tau)|u±,yy|/2 (including zero by a Lipschitz argument). Both amplitudes converge with O(exp(-tau)(1+tau)^k) remainder and stay bounded. Hence S converges to S∞. For m=1, the phase-removed coherence C exp(-i2kappa S∞ tau) converges, because its derivative is bounded by an integrable combination of exp(-tau)(1+tau)^k and |S-S∞|. Its limiting modulus is sqrt(n+∞ n-∞); if both are nonzero the relative phase genuinely has a log-time frequency 2kappa S∞, with no zero-energy preparation. For m=2 the nonlinear term itself is integrable, and C converges without a persistent nonzero log phase. These conclusions need only the stated ray bounds, not a fitted exponent. Uniform versions on a compact receiver aperture justify integrating the limiting coherence by dominated convergence. If S∞ is smooth and strictly monotone with derivative bounded away from zero on that aperture, changing variables to S∞ and using the Riemann–Lebesgue lemma gives vanishing oscillatory integrated coherence despite persistent local logarithmic phase. This is a conditional aperture discriminator, not numerically certified asymptotic dephasing or a claim for arbitrary nonmonotone/flat profiles.

More generally a d-dimensional quadratic-dispersion expanding packet has physical density t^(-d), giving the nonlinear prefactor exp((1-dm)tau) for an interaction energy homogeneous of degree m+1 in density. Marginality dm=1 is geometric dilution versus local constitutive degree. This does not establish a universal 1/2 spectral line: amplitude exponent d/2 is kinematic, log frequency depends on local conserved/asymptotic populations and material coupling, and the nonlinear threshold changes with dimension and interaction degree. For d=1 cubic this is consistent with established scalar NLS modified scattering (Kato and Pusateri, https://arxiv.org/abs/1004.0721; contextual source, not relied on for the above vector proof). Our vector statement is conditional and no claim of new NLS theorem in literature. The numerical test below explores its relevance as a native physical mechanism, not an RH criterion.

## Executed local certificate

Python NumPy, 22 split-step Fourier integrations (11 controls x two grids), tau=0..12, physical t=1..exp(12), periodic ray-coordinate approximation on [-12,12), 512/.01 and 1024/.005 grid/time steps. Exact integrated dispersion coefficient per substep and exact local phase evolution per nonlinear substep; no post-hoc fitting. The input packets are localized broad envelopes, not two prepared monochromatic modes. Golden and nongolden refer only to an investigator-selected initial phase modulation; seeded random and scrambled smooth phases are controls, not physical random ensembles. Read out three rays (-.75,0,.75) over tau=8..12. Compare unwrapped C phase slope with independent measured density integral 2 kappa exp((1-m)tau)rho^(m-1)S; not an independent spectral fitting statistic. Actual Q population transfer is separately recorded. Numerical limits: fixed finite ray grid and periodic boundary; nonzero edge amplitudes, no interval error bound or independent solver. Joint grid/time refinement measures combined discretization change, not asymptotic PDE convergence. Initial code emitted a harmless NumPy trapz deprecation warning; no final assertion failed.

Final fine-grid receipts, columns local slopes, maximum physical relative energy error, maximum normalized integrated population-difference change |Q-Q(0)|/total norm (divide by two for fraction of total population transferred between a,b):
plain: [0.3991491752,0.4308097400,0.4402124658], 1.663236952e-6, .9099558003
golden: [0.3618419488,0.4347065490,0.4657547601], 1.752240783e-6, .8671470917
nongolden: [0.3817434398,0.4470030262,0.4513626044], 1.639705144e-6, .8661493924
scrambled: [0.4030225623,0.4204519459,0.4305454541], 1.163491413e-6, .9128013833
random: [0.4249222641,0.4344414409,0.4464484789], 4.096879569e-6, .9079709062
half-amplitude: [0.1226753085,0.1485978094,0.1461070233], 1.829037377e-7, .3915373127
large-amplitude: [0.5507828034,0.5807988060,0.5961913796], 3.172353811e-6, .9126937564
quintic: [1.617787904e-5,1.303685828e-5,1.143428067e-5], 8.889962543e-6, .04110103668
no-exchange: [-1.593569131e-5,-3.882597861e-6,2.856941135e-6], 1.003972032e-6, 4.343139021e-13
linear: [-8.988477759e-6,-4.375624617e-6,-9.009513348e-6], 3.275157923e-13, 3.765249136e-13
weaker-exchange: [0.2085103717,0.2293078364,0.2328748271], 1.307439573e-6, .8201842421

All 22 final runs: max relative energy error 3.557449530822154e-5; max relative separate norm error 1.0809131367750524e-12; max absolute local phase-slope prediction error 9.237738367035009e-5; max joint-refinement slope change 2.654552760494866e-6. For plain fine grid the independent predicted slopes were [.3991021065194287,.43081701995543437,.4402112713328314]. Fine quintic predicted [2.3432918505226347e-5,2.406039624417806e-5,2.3644904306773896e-5]; absolute agreement does not imply good relative accuracy for near-zero rates. Golden not privileged; phase varies across receiver rays; amplitude and coupling changes change slopes. Total measured population exchange survives generic preparations, with control kappa=0 removing integrated transfer. No actual arithmetic frequencies have been generated or tested as a fit. None of this establishes a new fundamental physical law; it is a candidate physical explanation of logarithmic phase distinct from radial critical selection, and an obstruction to treating log phase alone as arithmetic evidence.

## Reproduction (executed source, compact transcription; Python NumPy)

~~~python
import numpy as np
phi=(1+np.sqrt(5))/2
def run(name,m,g,kappa,prep,amp,N,dt,L=24,T=12):
    y=np.arange(N)*L/N-L/2; dy=L/N; k=2*np.pi*np.fft.fftfreq(N,dy)
    rng=np.random.default_rng(501203)
    a=amp*np.exp(-y*y/3)*(1+.12*np.cos(1.7*y))
    b=.58*amp*np.exp(-(y-.4)**2/4)*(1+.1*np.sin(2.3*y))
    if prep=='plain': p=.25*y+.1*y*y
    elif prep=='golden': p=.25*y+.5*np.sin(2*np.pi/phi**2*y)
    elif prep=='nongolden': p=.25*y+.5*np.sin(2*np.pi/2.4*y)
    elif prep=='scrambled': p=.25*y+sum(.17*np.cos(j*y+rng.uniform(0,2*np.pi)) for j in range(1,5))
    elif prep=='random': p=sum(.15*np.cos(j*y+rng.uniform(0,2*np.pi)) for j in range(1,6))
    else: raise ValueError(prep)
    u=np.array([(a+b*np.exp(1j*p))/np.sqrt(2),(a-b*np.exp(1j*p))/np.sqrt(2)],complex)
    def obs(u,tau):
        n=abs(u)**2; rho=n.sum(axis=0); S=n[0]-n[1]
        grad=np.fft.ifft(1j*k*np.fft.fft(u,axis=1),axis=1)
        H=g/(m+1)*rho**(m+1)+kappa/2*rho**(m-1)*S*S
        E=dy*(.5*np.sum(abs(1j*y*u+np.exp(-tau)*grad)**2)+np.exp(-m*tau)*sum(H))
        mass=dy*n.sum(axis=1)
        return E,mass,rho,S
    def D(u,t0,t1):
        return np.fft.ifft(np.fft.fft(u,axis=1)*np.exp(-.5j*k*k*(np.exp(-t0)-np.exp(-t1))),axis=1)
    def NL(u,t0,t1):
        n=abs(u)**2; rho=n.sum(axis=0); S=n[0]-n[1]
        common=g*rho**m
        if m!=1: common=common+kappa*(m-1)/2*rho**(m-2)*S*S
        split=kappa*rho**(m-1)*S
        w=(t1-t0) if m==1 else (np.exp((1-m)*t1)-np.exp((1-m)*t0))/(1-m)
        return u*np.exp(-1j*w*np.array([common+split,common-split]))
    E0,M0,*_=obs(u,0); er=mr=0.; start=None; peak=0.; local=[]; ap=[]
    indices=[int(round((x+L/2)/dy)) for x in [-.75,0,.75]]
    for j in range(1,round(T/dt)+1):
        t=(j-1)*dt; z=j*dt; mid=(t+z)/2
        u=D(u,t,mid); u=NL(u,t,z); u=D(u,mid,z)
        if j%round(.25/dt)==0 or j==round(T/dt):
            E,M,rho,S=obs(u,z); er=max(er,abs(E/E0-1)); mr=max(mr,np.max(abs(M/M0-1)))
            C=np.conj(u[0])*u[1]; diff=2*C.real
            ap.append((z,dy*sum(diff)))
            peak=max(peak,abs(ap[-1][1]-(dy*sum(a*a-b*b))))
            if z>=8-1e-10: local.append((z,C[indices].copy(),rho[indices].copy(),S[indices].copy()))
    ts=np.array([v[0] for v in local]); cs=np.array([v[1] for v in local]); rhos=np.array([v[2] for v in local]); ss=np.array([v[3] for v in local])
    slopes=(np.unwrap(np.angle(cs),axis=0)[-1]-np.unwrap(np.angle(cs),axis=0)[0])/(ts[-1]-ts[0])
    pred=2*kappa*np.trapz(np.exp((1-m)*ts[:,None])*rhos**(m-1)*ss,x=ts,axis=0)/(ts[-1]-ts[0])
    err=max(abs(slopes-pred)); variation=np.max(np.abs(ss[-1]-ss[0]))
    tail=np.max(abs(u[:,np.abs(y)>L/2-2]))
    assert er<2e-3 and mr<1e-9 and err<.015 and tail<.03,(name,N,dt,er,mr,err,tail)
    return dict(name=name,N=N,dt=dt,energy=er,mass=mr,slopes=slopes.tolist(),pred=pred.tolist(),err=err,variation=variation,transfer=peak/(M0.sum()),tail=tail,coherence=abs(cs[-1]).tolist(),endap=ap[-1][1]/M0.sum())
cases=[('plain',1,.7,.4,'plain',1),('golden',1,.7,.4,'golden',1),('nongolden',1,.7,.4,'nongolden',1),('scrambled',1,.7,.4,'scrambled',1),('random',1,.7,.4,'random',1),('half-amplitude',1,.7,.4,'plain',.5),('large-amplitude',1,.7,.4,'plain',1.25),('quintic',2,.7,.4,'plain',1),('no-exchange',1,.7,0,'plain',1),('linear',1,0,0,'plain',1),('weaker-exchange',1,.7,.2,'plain',1)]
if __name__=='__main__':
 import json
 rows=[]
 for case in cases:
    for N,dt in [(512,.01),(1024,.005)]:
        z=run(*case,N,dt);rows.append(z)
    a,b=rows[-2:]; print(b['name'], 'slopes',b['slopes'],'pred',b['pred'],'energy',b['energy'],'transfer',b['transfer'],'tail',b['tail'],flush=True)
    assert max(abs(np.array(a['slopes'])-b['slopes']))<.003
 print('max energy',max(r['energy'] for r in rows),'max mass',max(r['mass'] for r in rows),'max slope err',max(r['err'] for r in rows),'max refinement',max(max(abs(np.array(a['slopes'])-b['slopes'])) for a,b in zip(rows[::2],rows[1::2])))
 with open('/tmp/sc50.json','w') as f:json.dump(rows,f,indent=2)
~~~

## Manager handoff and next test

Independently calibrate the dispersion and nonlinear polarization tensor (not from the log phase), prepare broad localized wave envelopes, measure both local polarization coherences in rays x/t and integrated detector imbalance, repeat at several amplitudes and with cubic suppression/quintic dominance if physically possible. In an optical envelope model t may correspond to propagation distance, not physical elapsed time; distinguish this experimentally. Test log phase coefficient against 2 kappa S∞ measured in rotated basis. Vary aperture: local coherence need not imply a persistent global spectral line. Loss, finite guide, unequal dispersion, saturation, and phase noise are missing. No lab measurement or independent audit. Next: determine whether nonlinear spatial transport can self-select an extended flat nonzero S∞ plateau from smooth unmodulated broadband data, which would evade aperture dephasing; require independent physical coupling and controls, not prescribing a plateau or an arithmetic spectrum. No routine notification warranted.