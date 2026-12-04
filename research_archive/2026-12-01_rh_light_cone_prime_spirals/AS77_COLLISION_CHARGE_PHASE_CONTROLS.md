# AS77 — phase-sensitive charge redistribution in colliding Gaussian waves (2026-12-04)

Manager handoff: resumed AS76 d4b45564 and BOARD M72 arithmetic assignment, also AS75 aa6f3e9 and arithmetic anchor AS41. Root AGENTS, current Cathedral state/log/protocol excerpts, continuity and CI summary 39f9cf5 (unrelated checks) inspected. Independent research directive supersedes unrelated Cathedral queue. Historical auxiliary archive audit incomplete. No changes to board, gates, workflow, registry, schedules or prior files.

Hypothesis: two independently evolving equal-charge packets collide and produce a robust ratio of outgoing charge and internal response frequencies, without a prepared hierarchy. Use Gaussian packets rather than stationary solitons or preselected modes. Initial packets nevertheless deliberately prepared equal, separated and approaching; phase varied. Native physical model in dimensionless calibrated length L0 and time t0: i psi_t=-psi_xx/2-|psi|^(2p) psi+h|psi|^4 psi, h>=0, p=1 if h>0. Norm Q=int |psi|² dx, H=int (|psi_x|²/2-|psi|^(2p+2)/(p+1)+h|psi|^6/3) dx, P=int Im(conj(psi)psi_x) dx conserved. Local continuity rho_t + j_x=0, j=Im(conj(psi)psi_x). No external forcing, prime logs, zeta, golden or arithmetic spectra inserted. Not a relativistic causal theory.

Exact symmetry prediction: initial field f(x)exp(ivx)+exp(i theta) f(-x)exp(-ivx), real f centered at -12. Reflection x->-x followed by overall phase exp(-i theta) maps theta to -theta. PDE preserves both transformations, so every reflection-symmetric charge-window diagnostic satisfies M_R(theta)=M_L(-theta) (subject to tie choice in maximum locator). Consequently M_R-M_L is odd in theta and zero at 0,pi in the unique symmetric evolution. Conservation alone does not fix the partition; reflection does in those special states. This is an exact scoped symmetry consequence, not a new fundamental law. A physical prediction is reversibility of the direction of redistribution when relative phase changes sign, with other initial data held fixed. Cubic integrable control, other focusing powers, competing saturation, four random phase controls and solitary Gaussian control.

Executed 90 local Python trajectories: five material settings x eight phases x two resolutions plus ten isolated packets. Fine energy discrepancy for p=1.25 and some cubic runs exceeded 0.1% (max 1.12994% overall), and mass-window refinement up to 0.1221 charge units for p=1.25. A planned 18-trajectory third refinement at dt=.0025 timed out with no complete output. Six additional targeted third-resolution trajectories (N2048 dt=.005) completed. These are not a full convergence certificate; retain first results and qualify the high-power quantitative conclusions.

Measurement: periodic box L160, T44, Q=4 each, Gaussian amplitude width 2, velocities ±.9. For each side at each t=26..44, find density peak, measure mass within six units of peak restricted to that half, center and RMS width. Two-packet eligibility: each window has mass>1, abs(center)>6 and peak>.1 at every readout; conservative guard against merged or slow packets, not proof of bound state. Window mass is not an exact individual conserved charge and can include radiation; no assignment of distinguishable particles. Mean masses below. Fourier peak of detrended width with Hann taper; bin spacing .34523, suppress bins 0 and 1; low reported peaks at .69046 can be artificial drift, finite window or radiation. Cannot identify true internal modes or fit arithmetic template from these data. Solitary cubic control itself yields width peak 1.38092; matching this in collisions does not establish localized internal oscillation (AS76 found cubic radiation threshold and no qualifying discrete mode). No mode-ratio claim.

Fine grid phase sequence 0,pi/2,pi,3pi/2, four seeded random angles approximately 1.018,5.430,1.577,1.117. R minus L mean window mass:

| p,h | phase sequence (charge units) | eligible both | max energy error | max mass change on refinement |
|---|---|---|---|---|
| .75,0 | 0,.50957,0,-.50957,.50729,-.46727,.50866,.52049 | 8/8 | .00031118 | .00315 |
| 1,0 | 0,.00198,0,-.00198,.00269,-.00273,.00197,.00263 | 8/8 | .00695120 | .00425 |
| 1.25,0 | 0,.20418,0,-.20418,.26819,-.28240,.20282,.25900 | 8/8 | .01129943 | .12211 |
| 1,.5 | 0,2.21506,0,-2.21506,2.82358,-2.97049,2.20776,2.72342 | 1/8 | .0000175571 | .03064 |
| 1,1 | 0,.66771,0,-.66771,1.05413,-.99811,.66746,1.07143 | 0/8 | .00000161034 | .01633 |

All five reflection-pair residuals below 4.7e-12. Fine Q max relative error 8.63e-13; momentum error divided by total initial Q max 4.12e-6. At phase pi/2, p=.75 left/right masses 3.41996,3.92953; cubic 3.72858,3.73056; p=1.25 3.62587,3.83005; h=.5 2.25221,4.46727 (one window fails guard); h=1 1.87187,2.53958 (one fails guard). The apparently large saturation exchange therefore cannot be promoted to stable outgoing charge ratios. For .75 both packets pass guard, but mirror phase reversal and broad phase dependence preclude a unique labeled partition at fixed total input charge.

Third-resolution p=1 phase 0,pi/2,pi: energy errors .00174392,.00057256,.00022659; pi/2 mass imbalance .00058227 (earlier .00198); small cubic redistribution not resolved. Third-resolution p=1.25 energy errors .00262800,.00262800,.00291739; pi/2 window masses 3.6208464,3.8209546, imbalance .2001082 (earlier .20418); symmetric phase zero window mass 3.56990 each versus 3.62839 on previous grid, appreciable discretization error remains. Fine isolated packet mean right window masses 3.81180,3.72824,3.87226,3.98855,3.59881 in table order. No actual internal mode statistics established; width maxima depend on controls and resolution. No independent CI or laboratory validation. Existing soliton-collision physics, no priority claim.

Reproduction: Python NumPy/SciPy. Executed code below, consolidated output and targeted refinement; omitted redundant overwritten initialization and unused imports. Full numerical arrays regenerated by printing rows. Original unsuccessful long refinement not represented as successful. Physical parameters and thresholds investigator choices; no arithmetic mapping. Initial packet overlap exponentially small but not zero. Pseudospectral finite periodic box allows radiation return, and window geometry is not a true outgoing scattering projector. No universal falsification.

~~~python
import numpy as np, json
from scipy.signal import detrend

def run(p,h,phase,N,dt,solo=False):
    L=160.; T=44.; dx=L/N
    x=(np.arange(N)-N//2)*dx; k=2*np.pi*np.fft.fftfreq(N,dx)
    half=np.exp(-.25j*dt*k*k)
    Q=4.; sig=2.; v=.9
    f=np.exp(-((x+12)/sig)**2/2); f*=np.sqrt(Q/(dx*np.sum(f*f)))
    psi=f*np.exp(1j*v*x)
    if not solo:
        g=np.exp(-((x-12)/sig)**2/2); g*=np.sqrt(Q/(dx*np.sum(g*g)))
        psi=f*np.exp(1j*v*x)+g*np.exp(-1j*v*x+1j*phase)
    def energy(z):
        a=abs(z)**2
        return dx*(.5*np.sum(abs(np.fft.ifft(1j*k*np.fft.fft(z)))**2)+np.sum(-a**(p+1)/(p+1)+h*a**3/3))
    q0=dx*np.sum(abs(psi)**2); e0=energy(psi)
    pe0=dx*np.imag(np.vdot(psi,np.fft.ifft(1j*k*np.fft.fft(psi))))
    out=[]; er=qr=pr=0.; step=round(.2/dt)
    for i in range(round(T/dt)+1):
        if i%step==0:
            t=i*dt; a=abs(psi)**2
            er=max(er,abs(energy(psi)-e0)/max(1,abs(e0)))
            qr=max(qr,abs(dx*np.sum(a)-q0)/q0)
            pr=max(pr,abs(dx*np.imag(np.vdot(psi,np.fft.ifft(1j*k*np.fft.fft(psi))))-pe0)/q0)
            row=[t]
            for side in (-1,1):
                mask=side*x>0; j=np.argmax(np.where(mask,a,-1)); c=x[j]
                w=(abs(x-c)<=6)&mask; mass=dx*np.sum(a[w])
                cm=dx*np.sum(a[w]*x[w])/max(mass,1e-15)
                wid=np.sqrt(dx*np.sum(a[w]*(x[w]-cm)**2)/max(mass,1e-15))
                row.extend([mass,cm,wid,float(a[j])])
            out.append(row)
        if i==round(T/dt): break
        psi=np.fft.ifft(half*np.fft.fft(psi)); a=abs(psi)**2
        psi*=np.exp(-1j*dt*(-a**p+h*a*a))
        psi=np.fft.ifft(half*np.fft.fft(psi))
    a=np.array(out); a=a[(a[:,0]>=26)&(a[:,0]<=44)]; result=[]
    for j in (1,5):
        m,c,w,peak=a[:,j:j+4].T
        good=bool(np.min(m)>1 and np.min(abs(c))>6 and np.min(peak)>.1)
        y=detrend(w)*np.hanning(len(w)); power=abs(np.fft.rfft(y))**2
        freq=2*np.pi*np.fft.rfftfreq(len(w),.2); power[0:2]=0
        idx=np.argmax(power); frac=power[idx]/max(np.sum(power),1e-30)
        result.append(dict(m=float(np.mean(m)),mstd=float(np.std(m)),c=float(np.mean(c)),w=float(np.mean(w)),wstd=float(np.std(w)),omega=float(freq[idx]),fraction=float(frac),good=good))
    return dict(p=p,h=h,phase=phase,N=N,dt=dt,solo=solo,sides=result,energy=er,charge=qr,momentum=pr)

if __name__=='__main__':
    rng=np.random.default_rng(771204)
    phases=[0,np.pi/2,np.pi,3*np.pi/2,*rng.uniform(0,2*np.pi,4)]
    cases=[(.75,0),(1,0),(1.25,0),(1,.5),(1,1)]
    rows=[run(p,h,float(ph),N,dt) for p,h in cases for ph in phases for N,dt in [(1024,.02),(1536,.01)]]
    rows += [run(p,h,0,N,dt,True) for p,h in cases for N,dt in [(1024,.02),(1536,.01)]]
    extra=[run(p,0,ph,2048,.005) for p in (1,1.25) for ph in (0,np.pi/2,np.pi)]
    print(json.dumps(dict(rows=rows,extra=extra)))
~~~

RESUME HERE: no substantial physical discovery or broad falsification. Next test a spatially separated third pulse after the first collision, varying incoming phase independently; use true outgoing current across moving surfaces and a free-radiation calibration, longer nonreturning box, refined adaptive integration and no peak-ratio inference until mode identification. Alternatively derive and test a control with a nonintegrable but weakly perturbed cubic model to isolate phase-sensitive transfer against cubic null. Manager can audit this scoped symmetry and guarded numerical result; no user notification warranted.
