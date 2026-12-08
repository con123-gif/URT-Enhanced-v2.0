# PCT157 — spatially modulated reciprocal probe and velocity-selective wave excitation
2026-12-08. Manager handoff; P1/G1 OPEN. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact driven response and finite reciprocal-model numerical result. PCT156 (02d5fd613c55542fae0906dcf572b8def8565d88) established subsonic energy–momentum stability in a translation-invariant model. PCT154 investigated discrete lattice aliases, PCT155 the travelling profile. M159 retains the moving-port assignment; this test introduces explicit spatial modulation of the coupling rather than an externally timed modulation or a new saddle clock. Read AGENTS, leading RESEARCH_STATE/log, research protocol, continuity, BOARD head/tail and matching lane entries. Unrelated Cathedral CI 48027811977 PASS, not validation of this certificate. Historical archives/registry incompletely inspected.

Hypothesis: a stationary spatial inhomogeneity can generate subsonic wave excitation even when there is no discrete sampling lattice. Can it select a universal dimensionless velocity or logarithmic spectrum?

Normalize density and reference wave speed to one and length/time to consistent reference units. Use orthonormal Fourier pairs; complex z=q_s-i q_c, p=dz/dt, k=2pi j/L, h=amp exp(ikX), G(X)=g[1+eps sum b_m sin(Q_m X)], Q_m=2pi m/L. Hamiltonian H=MV²/2+sum(|p|²+|kz-Gh|²)/2. Probe force F=Re sum conj(r)(G'h+i k G h), r=kz-Gh. Wave equation z''=-k r. Energy is conserved. P=MV+Re sum conj(p) i k z, and Pdot=G' Re sum conj(r)h by simultaneous translation derivative. For externally maintained V=v, Hdot=-vF and Pdot=G' Re sum conj(r)h-F. Modulation is anchored in space, so this is momentum exchange with a fixed support, not an isolated translationally invariant total system.

Diagnostic constant speed: z''+k²z=g k amp exp(ikvt)[1+eps sum b_m sin(Q_m vt)]. Start unmodulated dressed solution A exp(ikvt), A=g amp/[k(1-v²)], since G(0)=g. Residual is sum g k amp eps b_m [R((k+Q_m)v)-R((k-Q_m)v)]/(2i), where R(w)=(exp(iwt)-cos kt-iw sin(kt)/k)/(k²-w²); at w=±k take removable limit. Residual modal energy (|delta z'|²+k²|delta z|²)/2. Exact at prescribed velocity. Positive sideband resonance v=k/(k+Q_m) gives a secular response in the forced linear wave; negative sideband resonances also possible. For the fifth mode the resonance shifts from 5/8 to 5/12 as the grating index changes from 3 to 7. In autonomous motion the velocity is not imposed, and finite-time backreaction detunes the response; the measured residual relative to initial-v dressing is NOT pure emitted radiation. Experimental prediction: change the grating wavelength at fixed calibrated wave speed and monitor fifth Fourier mode at controlled speed, then release actuator and measure speed drift. This dependence on the grating refutes a universal resonance velocity in this mechanism, not RH-as-physics broadly. No prime/zeta data or target half exponent used. Grating periods chosen to compare resonances with null, detuned, power-law and random controls, including one resonance at one half (not independently selected).

Executed 48 DOP853 integrations locally in the container (24 configurations at two tolerances, 801 sampled times each, duration 160). Max normalized analytical driven mode-energy error 3.841970486867276e-10, max relative energy/work error 6.971680133700053e-12, max relative momentum/impulse error 3.331827869405486e-12. All three assertions passed. Fifth-mode reciprocal residuals at the three predicted resonances: 0.021021396036043208 (m3, v=.625), 0.020652999575465937 (m5, v=.5), 0.02029532062537372 (m7, v=5/12). Driven controls at the same points: 0.021139128079771106, 0.0207822448768525, 0.02058765624011924. At v=.5 uniform, power-law and random reciprocal controls: 5.301270813892267e-29, 0.0005467543675799576, 0.0009654848354771567. Detuned fifth-mode values for m5 at .46 and .54: 1.2358486624323949e-6 and 7.398065737558566e-6. These are finite-window mode energies, not rates; some detuned driven values vanish due to this particular observation window. Do not infer zero off-resonance response at all times. Autonomous final kinetic energy changes at three resonances: -0.025501946874636472, -0.025668907170364186, -0.025292274416246763; energy is redistributed, not lost from the system.

Failure log: preliminary real-coordinate JS Verlet certificate failed even its uniform null, driven response and conservation assertions (max normalized modal error 3139.39; energy/work 0.06695, momentum/impulse 0.06327); discarded, root cause not diagnosed. Reimplemented in complex Fourier coordinates using SciPy adaptive DOP853 and verified all assertions against analytic driven response. Do not treat discarded results as physical data or independent solver confirmation. Replay below is the final executed Python version.

Limitations: investigator-selected model scales, grating harmonics, finite ring and truncated modes, one random profile, matched spatial RMS modulation rather than equal forces, finite observation window, no continuum convergence, no outgoing flux, work/impulse auxiliary variables integrated by same solver, no independent solver/lab/CI. No literature novelty claimed; standard forced-wave resonance mechanism. No universal threshold or independently emergent arithmetic spectrum established. No broad decisive falsification. Preserve earlier findings, gates, schedules and board unchanged. Manager can audit momentum sign, sideband response and scope. Next: localized stationary modulation with open boundaries, measure net outgoing flux separately from changing dressing, avoid repeating velocity sweeps.

Replay final executed script with Python/NumPy/SciPy (writes complete rows to /tmp/pct157.json):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
import json
L,N,M,g,eps,s,T=32,16,20,.15,.12,.65,160
k=2*np.pi*np.arange(1,N+1)/L; amp=np.sqrt(2/L)*np.exp(-s*s*k*k/2)
rng=np.random.default_rng(157); p=np.arange(1,9); normalize=lambda x:x/np.linalg.norm(x)
profiles={'zero':(np.array([1]),np.array([0.])), 'm3':(np.array([3]),np.array([1.])), 'm5':(np.array([5]),np.array([1.])), 'm7':(np.array([7]),np.array([1.])), 'power':(p,normalize(1/p)), 'random':(p,normalize(rng.uniform(-1,1,8)))}
def response(w,t):
    a=w*t;b=k*t;d=k*k-w*w;mask=abs(d)<1e-10
    R=np.empty(N,complex); D=R.copy();j=~mask
    R[j]=(np.exp(1j*a[j])-np.cos(b[j])-1j*w[j]/k[j]*np.sin(b[j]))/d[j]
    D[j]=(1j*w[j]*np.exp(1j*a[j])+k[j]*np.sin(b[j])-1j*w[j]*np.cos(b[j]))/d[j]
    R[mask]=-(1j*t*np.exp(1j*a[mask])-1j*np.sin(b[mask])/k[mask])/(2*w[mask])
    D[mask]=-(1j*np.exp(1j*a[mask])-w[mask]*t*np.exp(1j*a[mask])-1j*np.cos(b[mask]))/(2*w[mask])
    return R,D
def predict(m,b,v):
    z=np.zeros(N,complex); d=z.copy()
    for j,w in zip(m,b):
        q=2*np.pi*j/L; a,c=response((k+q)*v,T); u,f=response((k-q)*v,T); z+=g*k*amp*eps*w*(a-u)/(2j);d+=g*k*amp*eps*w*(c-f)/(2j)
    return (abs(d)**2+k*k*abs(z)**2)/2
def run(m,b,v,driven,tol):
    Q=2*np.pi*m/L; A=g*amp/(k*(1-v*v)); y0=np.r_[0,v,A.astype(complex),1j*k*v*A,0,0].astype(complex)
    def fields(y):
        X,V=y[:2].real;z=y[2:2+N];p=y[2+N:2+2*N]; h=amp*np.exp(1j*k*X);G=g*(1+eps*np.dot(b,np.sin(Q*X)));Gp=g*eps*np.dot(b*Q,np.cos(Q*X)); r=k*z-G*h
        torque=Gp*np.vdot(r,h).real;F=torque+G*np.vdot(r,1j*k*h).real
        H=M*V*V/2+np.sum(abs(p)**2+abs(r)**2)/2;P=M*V+np.sum(np.real(np.conj(p)*1j*k*z));return X,V,z,p,h,G,F,torque,H,P
    def fun(t,y):
        X,V,z,p,h,G,F,torque,H,P=fields(y);return np.r_[V,0 if driven else F/M,p,-k*(k*z-G*h),-v*F if driven else 0,torque-F if driven else torque]
    sol=solve_ivp(fun,[0,T],y0,method='DOP853',rtol=tol,atol=tol/100,t_eval=np.linspace(0,T,801),max_step=.5);assert sol.success
    H0,P0=fields(y0)[-2:];errH=errP=dev=0
    for y in sol.y.T:
        X,V,z,p,h,G,F,torque,H,P=fields(y);errH=max(errH,abs(H-H0-y[-2].real));errP=max(errP,abs(P-P0-y[-1].real));dev=max(dev,abs(V-v))
    ref=A*np.exp(1j*k*X);mode=(abs(p-1j*k*v*ref)**2+k*k*abs(z-ref)**2)/2
    return dict(Herr=errH/max(1,H0),Perr=errP/max(1,abs(P0)),maxV=dev,mode=mode.tolist(),deltaKE=M*(V*V-v*v)/2)
rows=[]
for name,(m,b) in profiles.items():
    velocities={'m3':[5/8,.5],'m7':[5/12,.5],'m5':[.375,.5,2/3,.46,.54]}.get(name,[.5])
    for v in velocities:
        pred=predict(m,b,v)
        for driven in [True,False]:
            a=run(m,b,v,driven,1e-8);f=run(m,b,v,driven,1e-10)
            err=np.max(abs(np.array(f['mode'])-pred))/max(1e-7,np.sum(pred)) if driven else None
            rows.append(dict(name=name,v=v,driven=driven,pred=pred.tolist(),coarse=a,fine=f,predErr=err))
print('max',max(r['predErr'] for r in rows if r['driven']),max(r['fine']['Herr'] for r in rows),max(r['fine']['Perr'] for r in rows))
for r in rows: print(r['name'],r['v'],r['driven'],r['fine']['mode'][4],r['pred'][4],r['fine']['deltaKE'],r['fine']['maxV'])
assert max(r['predErr'] for r in rows if r['driven'])<1e-5
assert max(r['fine']['Herr'] for r in rows)<1e-6
assert max(r['fine']['Perr'] for r in rows)<1e-6
with open('/tmp/pct157.json','w') as f:json.dump(rows,f,indent=2)
~~~

Executed output (name, v, driven, fifth mode residual, exact driven prediction, delta KE, max speed deviation):
~~~
max 3.841970486867276e-10 6.971680133700053e-12 3.331827869405486e-12
zero 0.5 True 3.7106548853731764e-30 0.0 0.0 0
zero 0.5 False 5.301270813892267e-29 0.0 -3.0753177782116836e-13 3.5083047578154947e-14
m3 0.625 True 0.021139128079771106 0.021139128079870007 0.0 0
m3 0.625 False 0.021021396036043208 0.021139128079870007 -0.025501946874636472 0.0020434964521709453
m3 0.5 True 1.8137444660167996e-27 6.012735409144065e-34 0.0 0
m3 0.5 False 1.1742352810943228e-07 6.012735409144065e-34 -0.01418360426577614 0.0014203778999563044
m5 0.375 True 2.7502780730159645e-05 2.7502780730400396e-05 0.0 0
m5 0.375 False 3.0486569025110003e-05 2.7502780730400396e-05 -0.011486934291926598 0.0015347317744160982
m5 0.5 True 0.0207822448768525 0.020782244876888626 0.0 0
m5 0.5 False 0.020652999575465937 0.020782244876888626 -0.025668907170364186 0.0025735136897477306
m5 0.6666666666666666 True 2.3205471241320074e-05 2.3205471241274947e-05 0.0 0
m5 0.6666666666666666 False 1.697232765965263e-05 2.3205471241274947e-05 -0.03347540032103191 0.002551972160896754
m5 0.46 True 1.8381187963887373e-26 2.453629160750155e-32 0.0 0
m5 0.46 False 1.2358486624323949e-06 2.453629160750155e-32 -0.0018908379264223618 0.0006103840293705254
m5 0.54 True 3.9687220308792965e-26 2.878868183410498e-32 0.0 0
m5 0.54 False 7.398065737558566e-06 2.878868183410498e-32 -0.019082374708931926 0.00195000396786138
m7 0.4166666666666667 True 0.02058765624011924 0.020587656240159097 0.0 0
m7 0.4166666666666667 False 0.02029532062537372 0.020587656240159097 -0.025292274416246763 0.0030916102717519767
m7 0.5 True 4.513411636676149e-27 1.0784058197915548e-32 0.0 0
m7 0.5 False 3.5195503969413554e-06 1.0784058197915548e-32 -0.03202524766737852 0.0032128471535700642
power 0.5 True 0.000546195565177263 0.0005461955651790022 0.0 0
power 0.5 False 0.0005467543675799576 0.0005461955651790022 -0.005167207013537789 0.0006427009508645498
random 0.5 True 0.0010318540256862294 0.001031854025686505 0.0 0
random 0.5 False 0.0009654848354771567 0.001031854025686505 -0.014475488377073964 0.002113854139088156
~~~
