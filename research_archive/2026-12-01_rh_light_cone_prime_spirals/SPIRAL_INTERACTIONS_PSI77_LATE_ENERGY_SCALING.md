# PSI77 — 2026-12-05 — actual late escaping energy at near-dark resonances

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for local isolated-pole asymptotics; summed time-domain scaling is numerically supported, not a uniform infinite-spectrum theorem. P1/G1 OPEN. Manager handoff, owned separate supplement. Preflight: AGENTS.md, state/log/protocol/continuity excerpts (91e1c96f,4fccb595,ca67d897,61459cfd), BOARD.md c09c9d52 (M88), SPIRAL_INTERACTIONS.md 63cdcb79, exact PSI76 patch at 106058084f9d0fcc51aa87c093177934e71e61a2. Retrieved historical conversation summaries: Nov 23 RH/golden spiral controls and Dec 1 Golden Tunnel rotation (reported 53.04% residual reduction but middle-ranked; not raw independent evidence); no earlier fixed-pulse late energy scaling identified. Complete historical transcripts and all older lane supplements not exhaustively recovered. Separate RH project per user redirection; no native operator, gate, workflow or CI changes.

## Local prediction, not an arithmetic input
Two identical reciprocal Kirchhoff junctions as in PSI76, flux-normalized S=2vv^T-I, v=(sqrt(a),sqrt(b),sqrt(c)), positive a+b+c=1. Two arms of propagation times tau-delta and tau+delta; choose tau=1 time unit for simulations. Both exterior ports collected after injecting a fixed causal unit-energy smooth pulse f. Uniform amplitude attenuation exp(-ell*t) per propagation duration t; energy lost to material reservoir explicitly accounted. No external driving after the pulse. In symmetry sector s, H=(a+2iy)/(a-2iy) on real frequency, where y is the imaginary part of L_s in PSI76; y is a meromorphic sum of b/2 and c/2 times cot (s=-1) or minus tan (s=+1) of half the respective phase. The individual pole residues are b/tau_1 and c/tau_2. Near a fixed nonzero common resonance omega_j=j*pi/tau at delta=0, its two poles split to omega_1,omega_2 separated by 2*omega_j*delta/tau+O(delta^3). Only one parity sector contains each j. Locally write y=A/(omega-omega_1)+B/(omega-omega_2)+regular, A=b/tau_1,B=c/tau_2. Real zero lies at (A*omega_2+B*omega_1)/(A+B)+O(delta^2), with slope -(A+B)^3/(A*B*(omega_1-omega_2)^2)*(1+O(delta)). In a frequency neighborhood of size O(delta^2) the second derivative is O(delta^-3), so the linearized pole equation y=-ia/2 gives a simple complex pole omega_center+i*kappa (Fourier convention exp(-i omega t)), kappa=delta^2*K_j*(1+O(delta)), K_j=2*a*b*c*omega_j^2/(tau*(b+c)^3). This follows by rescaling frequency about the real zero by delta^2 and using analytic local implicit function theorem; residue modulus is 2*kappa*(1+O(delta)). The inverse Fourier causal impulse contribution therefore has amplitude modulus 2*kappa at leading order. At j=0 the two poles remain coincident and the dark pole cancels exactly, so no j=0 term. Uniform arm attenuation moves the pole up by ell because the path translation multiplier changes exp(-i omega*t) to exp(-i(omega-i ell)*t); the amplitude residue is unchanged. Pulse transform at this pole tends to F(omega_j). All quantities have dimensions: delta in seconds, omega in inverse seconds, K in inverse seconds cubed. F has units sqrt(seconds) for unit-energy normalization.

Take ell=L*delta^2 and observe escaping energy between u/delta^2 and v/delta^2, 0<u<v. Here L has units inverse seconds cubed and u,v seconds cubed. For each fixed finite collection of these pole contributions, the asymptotic window energy divided by delta^2 is

sum_{j>=1 in collection} 2*K_j^2/(K_j+L) * |F(omega_j)|^2 * [exp(-2*(K_j+L)*u)-exp(-2*(K_j+L)*v)].

Both signs of frequency contribute equally for real pulse and the physical joint energy is half the sum of sector energies. Squaring each residue and integrating its exponential yields this prefactor. Cross terms between distinct fixed nonzero frequencies contribute O(delta^4) to unscaled integrated energy by integrating their damped oscillations explicitly (frequency gaps bounded below); opposite sector contributions are separated exactly by the parity transformation. This proves the fixed finite pole-sum claim only. Extending to full physical output requires a uniform bound on other resonances and high-frequency contributions, not proved here. The displayed infinite sum converges for the chosen smooth pulse and u>0, and is used as an independently specified prediction, not an asserted theorem about all modes. No fit, prime spectrum or zeta coefficients used. Positive L reduces late energy, and fixed nonzero ell rather than ell=L*delta^2 suppresses fixed-band poles on the scaled long window. The scaling predicts a small escaping fraction O(delta^2) at a long time O(delta^-2), explaining the finite mean delay defect in PSI76 without identifying it with a conserved trapped energy fraction.

## Executed causal tests
Local Python NumPy/Numba, direct time-bin network propagation, no pole extraction in simulation. Unit tau=1, w=.5 sin^2 pulse, u=.1,v=.4, ell=L*delta^2, four independently specified admittance sets (equal, golden ratio, generic 2^.7, seed-771205 randomized), two losses L=0,1, detuning delta=1/16,1/32,1/64, h=1/128; 24 coherent cases plus two refined h=1/256 and one independently dephased intensity run =27. Prediction uses first 299 positive frequencies. Recorded (weights; L; prediction; measured scaled energies in increasing N; relative last error):
[1,1,1]; 0; 1.4567213691123653; [1.520004900453134,1.4690702896007666,1.4605727284234589]; .0026438544753690785
[1,1,1]; 1; 1.0273086980597517; [1.0756857856746458,1.0365750318467228,1.03025148183893]; .002864556471424917
[1,1,1.618033988749895]; 0; 1.5353847025394052; [1.575506433675218,1.5415073355879239,1.5338554124764567]; .0009960305455819496
same; 1; 1.0828115146066484; [1.115583322398292,1.0884056030772649,1.0820225162387962]; .0007286571644362638
[1,1,1.624504792712471]; 0; 1.5361258751681943; [1.5760633423935775,1.5420081724621326,1.53454093754474]; .001031775877924579
same; 1; 1.0833141960766237; [1.115981174829919,1.0887347895851889,1.082487672585473]; .0007629582388415379
[.6740247942364226,1.4131740079885302,1.570626785209575]; 0; 1.5985482392633894; [1.6438515303135333,1.6076014810642583,1.6011512225010085]; .0016283420003755378
same; 1; 1.1206777435158666; [1.1551151286315808,1.1276122318859216,1.122781190093096]; .0018769415109738397
Refined equal case 1.4605727837851976 and 1.0302515177331693, respectively. Dephased scaled window energy at delta=1/32,L=0 was 9.657793689383353e-24. Maximum energy-accounting residual across all runs 2.6162022038773297e-14; every executed energy assertion passed. Worst final relative prediction error .2865%; no interval certification or numerical proof of limit. Loss is booked at launch into each delay buffer, equivalent for exterior output to distributed uniform attenuation but stored-energy timing is a bookkeeping convention, not true distributed field energy under attenuation. No laboratory execution. Golden ratio is only an admittance control, not an emergent ratio.

Reproduction (executed):
~~~python
import numpy as np
from numba import njit
from math import pi
@njit
def sim(m,S,f,h,ell,start,stop,coh):
    buf=np.zeros((2,2,max(m))); stored=0.;out=0.;loss=0.;inj=0.;late=0.;err=0.
    att=np.exp(-ell*h*m)
    for t in range(stop):
        x0=np.zeros(3);x1=np.zeros(3)
        if t<len(f):
            inj+=f[t]**2;x0[0]=f[t] if coh else f[t]**2
        for i in range(2):
            x0[i+1]=buf[1,i,t%m[i]];x1[i+1]=buf[0,i,t%m[i]]
        y0=S@x0;y1=S@x1
        p=y0[0]**2+y1[0]**2 if coh else y0[0]+y1[0]
        out+=p
        if t>=start:late+=p
        for i in range(2):
            for side in range(2):
                x=x0[i+1] if side==0 else x1[i+1];y=y0[i+1] if side==0 else y1[i+1]
                before=y*y if coh else y;after=before*att[i]**2
                stored+=after-(x*x if coh else x);loss+=before-after
                buf[side,i,t%m[i]]=y*att[i] if coh else y*att[i]**2
        err=max(err,abs(inj-out-stored-loss))
    return late,err,stored
def spec(om,w=.5):
    x=om*w/(2*pi)
    return (np.sqrt(8/(3*w))*w*(.5*np.sinc(x)+.25*(np.sinc(x-1)+np.sinc(x+1))))**2
def pred(weights,L,u,v):
    a,b,c=np.array(weights)/sum(weights);j=np.arange(1,300);K=2*a*b*c*(pi*j)**2/(b+c)**3
    return np.sum(2*K*K/(K+L)*spec(pi*j)*(np.exp(-2*(K+L)*u)-np.exp(-2*(K+L)*v)))
def run(weights,d,L,h,u=.1,v=.4,coh=True):
    f=np.sin(pi*(np.arange(round(.5/h))+.5)/round(.5/h))**2;f/=np.linalg.norm(f)
    z=np.sqrt(np.array(weights)/sum(weights));S=2*np.outer(z,z)-np.eye(3)
    m=np.rint(np.array([1-d,1+d])/h).astype(np.int64)
    val,err,stored=sim(m,S if coh else S*S,f,h,L*d*d,round(u/d**2/h),round(v/d**2/h),coh)
    assert err<1e-9
    return val/d**2,err,stored
rng=np.random.default_rng(771205);phi=(1+np.sqrt(5))/2
profiles=[[1,1,1],[1,1,phi],[1,1,2**.7],list(rng.uniform(.5,2,3))]
errors=[]
for w in profiles:
    for L in [0.,1.]:
        p=pred(w,L,.1,.4);vals=[]
        for n in [16,32,64]:
            q,e,_=run(w,1/n,L,1/128);errors.append(e);vals.append(q)
        print(w,L,p,vals,'relative',abs(vals[-1]/p-1))
for L in [0.,1.]:
    q,e,_=run(profiles[0],1/64,L,1/256);errors.append(e);print('refine',L,q)
q,e,_=run(profiles[0],1/32,0.,1/128,coh=False);errors.append(e);print('dephased',q)
print('max balance',max(errors))
~~~

Lab discriminator: independently calibrate arm delays, junction admittances and uniform attenuation; launch the same normalized pulse, collect both ports, scale the detector window as delta^-2, compare measured escaping energy divided by delta^2 with the prediction without fitting. Change attenuation and compare incoherent transport. Detector sensitivity and delay stability are essential; fixed physical loss limits this scaling. This is ordinary passive wave interference, no autonomous arithmetic spectrum or golden preference, no evidence of a fundamental RH-specific law; independent audit required. No notification-level discovery.

RESUME HERE: stop expanding the prescribed two-arm model without a mechanism for generating its geometry. Manager may audit fixed-band local pole estimate and distinction between summed prediction and theorem. Next distinct lane experiment: autonomous reciprocal many-channel dynamics producing internally selected delay or escape-rate distributions, with independently specified mechanical geometry and actual excitation weights; avoid manager's logarithmic oscillator and duplicate static detuning sweeps. Preserve previous files, gates, workflows and schedules.
