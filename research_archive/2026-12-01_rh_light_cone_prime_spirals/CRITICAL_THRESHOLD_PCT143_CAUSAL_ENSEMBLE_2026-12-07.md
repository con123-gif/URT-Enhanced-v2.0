# PCT143 — collective mechanical propagation breaks the independent-pair relaxation law

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the passive finite-network identity and numerical model. Manager handoff via shared note; independent audit requested. No new fundamental law or RH identification.

Preflight: read AGENTS, leading RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, BOARD, latest unrelated CI PASS run 47886457440, PCT142 commit c3584a619e4e8a407e5bf5c0956b68995c2fc2df. PCT142 independently randomized isolated bright/dark pairs showed t^(-1/2) in an ensemble limit; PCT141 found exact dark interference in a finite waveguide. Default branch search for subradiance/collective radiation found PSI91 (quadratic linewidth, two-lead routing), U30 (quadratic separation leakage), PS98 (collective cusp rank), PSI80 (shared capture), PG52 (nonradial radiation); no PCT143 match. These results are not claimed novel. Full archive/branch coverage incomplete. This is the separate RH physical-discovery lane, not a synthetic substitute for a native Cathedral operator. No changes to schedules, board, gates, workflows, queue or registry. One final checkpoint for this bounded run.

Hypothesis: attaching randomly generated oscillator pairs to a shared local wave-propagation medium may preserve the prior square-root relaxation or generate a robust new critical scaling. Test a pinned nearest-neighbor mechanical chain, two side oscillators per cell, with damping only at the two ends. No arithmetic inputs, no imposed critical exponent, no zeta spectrum. Compare local independent baths (same total damping coefficient but no intercell coupling), uniform damping on all masses (same total damping coefficient), generic power-law frequency transform, regular frequency spacing, exact equal-pair dark control and varying backbone stiffness. These controls do not all match local impedance; no inference of topology alone from local-bath control.

All masses one. H=(v^T v + q^T K q)/2, K diagonal positive on-site terms plus spring Laplacian. q''+Cq'+Kq=0, C diagonal nonnegative. H'=-v^T C v and H+integrated loss=initial energy. Coupling is local reciprocal spring force, finite discrete lattice (not an exact strict relativistic light cone), finite reflecting chain terminated by viscous loss. Units: mass and reference time chosen; K has inverse time squared and C inverse time after mass normalization. All initial energy preparations are unit-energy equal/opposite side-mass velocities at one cell, averaged incoherently over all cells (not a simultaneous coherent preparation).

Independent physical identity: if z is an oscillatory eigenvalue with displacement u, then (z²I+z C+K)u=0. Multiply by u† and take imaginary parts; Im(z)≠0 gives EXACTLY -2 Re(z)=u† C u/(u†u). Thus a modal energy exponential rate equals its damping-weighted displacement participation, even outside weak damping. Total energy for arbitrary superpositions is not the unweighted sum of these exponentials (nonorthogonal eigenvectors); full state propagation used. For endpoint-only damping C, slow linewidth can arise from tiny boundary overlap, not just small pair detuning. Equal side frequencies give exact dark antisymmetric motion at each cell, which is an engineered positive control. Uniform damping C=cI gives identical linewidth c for every underdamped mode. Neither result needs a critical half.

Executed 33 network configurations (12 random size/seed configurations plus 21 controls), full eigenstate propagation at six times, and two independent DOP853 integrations with energy ledger. At common observation time 100000, mean retained energy for 12/24/48-cell random chains is 0.04408385/0.15470681/0.41190293. Late-decade individual slopes range 0.24963–2.08728, 0.21376–0.42886, and 0.09971–0.16741 respectively. For 24 cells and common bath, power transform mean 0.40373120, regular 0.06114447, equal-pair control 1, local random bath 0.04049795; changing backbone stiffness from 0.15 to 1.2 changes mean retention 0.66572059 to 0.05126363. Local control uses same total damping but changes network and per-site damping. At 48 cells 41–49 of 144 modes have rate below 1e-5, versus 0–2 of 36 at 12 cells. All-damped control rates exactly 0.00833333 in exact theory. Very small computed rates near machine roundoff cannot be classified as positive, zero or negative; do not treat them as exact dark modes. Initial diagnostic clipped underflow to 1e-300 and yielded a spurious late slope in the all-damped control; fixed by marking slope null if either sampled energy below 1e-250 and reran. Equal-pair control retained 1 to numerical precision. Maximum eigen residual 4.52213e-14, linewidth identity error 6.39842e-15, eigenvector condition number max 13.4299. Independent ledger error coarse 1.28407e-7, refined 7.81770e-10; refined energy 0.7846263750477339 vs spectral 0.7846263755587674. All final assertions passed in Python/SciPy container, not independent CI.

Discriminator for laboratory: independently measure mode shapes and losses at ends of pinned resonator chain, compare linewidth to boundary participation; change length and backbone spring stiffness at fixed individual oscillator frequency distribution and equal input energy. If square-root relaxation were universal across these geometries it would be robust to these perturbations, whereas finite-time measured slopes here are not. This rejects a universal *finite-time* square-root relaxation prediction for these tested preparations; does not rule out a particular scaling limit, all physical RH hypotheses, or establish an arithmetic correspondence. No new fundamental discovery; no user notification requested. Limitations: investigator-selected parameters, linear time-invariant geometry, finite sizes and observation times, four seeds for size sweep and three for other controls, no independent lab/CI, no emitted temporal spectrum, numerical floor in linewidths, local baths not impedance-matched. Power law is frequency transform control, not emergent gap distribution. Localization proxy IPR is not proof of Anderson localization. No claim of an asymptotic exponent or causal continuum limit. Next: distinguish spatial trapping from near-degeneracy by holding bulk frequency realization fixed and adding an independently measured dilute local loss or boundary relocation; compare matched mode participation and weak-loss order-of-limits, including extended regular controls.

## Executable Python certificate

Replay: OPENBLAS_NUM_THREADS=1 python pct143.py (extract block). Prints full numerical JSON.

~~~python
import numpy as np
from scipy.linalg import eig, solve
from scipy.integrate import solve_ivp
import json

def model(n,seed,kind='random',bath='shared',k=.6):
    rng=np.random.default_rng(seed); u=rng.random((n,2))
    if kind=='random': w=1.05+.4*u
    elif kind=='power': w=1.05+.4*u**3
    elif kind=='regular': w=np.linspace(1.05,1.45,2*n).reshape(n,2)
    elif kind=='equal': w=np.repeat(1.05+.4*u[:,:1],2,axis=1)
    m=3*n; K=np.diag(np.r_[np.ones(n)*.8**2,w.ravel()**2]); C=np.zeros(m)
    def edge(i,j,s):
        K[i,i]+=s; K[j,j]+=s; K[i,j]-=s; K[j,i]-=s
    for i in range(n):
        for j in range(2): edge(i,n+2*i+j,.22)
    if bath!='local':
        for i in range(n-1): edge(i,i+1,k)
        C[[0,n-1]]=.3
        if bath=='all': C[:]=.6/m
    else: C[:n]=.6/n
    A=np.block([[np.zeros((m,m)),np.eye(m)],[-K,-np.diag(C)]])
    B=np.zeros((2*m,n))
    for i in range(n): B[m+n+2*i,i]=1; B[m+n+2*i+1,i]=-1
    return K,C,A,B,w

def run(n,seed,kind='random',bath='shared',k=.6):
    K,C,A,B,w=model(n,seed,kind,bath,k); m=len(C)
    z,V=eig(A); coeff=solve(V,B); sel=z.imag>0; Z=z[sel]; U=V[:m,sel]; raw=-2*Z.real; part=np.sum(C[:,None]*abs(U)**2,axis=0)/np.sum(abs(U)**2,axis=0); rates=np.sort(raw); identity=float(np.max(abs(raw-part))); ipr=np.sum(abs(U)**4,axis=0)/np.sum(abs(U)**2,axis=0)**2; slow_ipr=float(np.median(ipr[np.argsort(raw)[:max(1,m//10)]]))
    ts=np.array([0,10,100,1000,10000,100000.]); E=[]; imag=0
    for t in ts:
        Q=V@(np.exp(z*t)[:,None]*coeff); imag=max(imag,np.max(abs(Q.imag))); q,v=Q.real[:m],Q.real[m:]; E.append(float((np.sum(q*(K@q))+np.sum(v*v))/(2*n)))
    E=np.array(E); residual=np.linalg.norm(A@V-V*z,ord=np.inf)/np.linalg.norm(A,ord=np.inf)
    assert residual<1e-10 and imag<1e-7 and abs(E[0]-1)<1e-10 and np.max(np.diff(E))<1e-7 and min(rates)>-1e-10 and identity<1e-10 and len(rates)==m
    slope=[float(-np.log(b/a)/np.log(t2/t1)) if b>1e-250 and a>1e-250 else None for a,b,t1,t2 in zip(E[1:-1],E[2:],ts[1:-1],ts[2:])]
    return dict(n=n,seed=seed,kind=kind,bath=bath,k=k,energy=E.tolist(),slopes=slope,identity=identity,slow_ipr=slow_ipr,rate_quantiles=np.quantile(rates,[0,.1,.25,.5,.9,1]).tolist(),slow_count=int(np.sum(rates<1e-5)),residual=float(residual),cond=float(np.linalg.cond(V)),min_gap=float(np.min(abs(w[:,0]-w[:,1]))))

def check():
    K,C,A,B,w=model(12,17); m=len(C); x=B[:,5]; y0=np.r_[x,0.]
    def f(t,y): return np.r_[A@y[:-1],np.dot(C,y[m:2*m]**2)]
    def evaluate(tol):
        sol=solve_ivp(f,[0,300],y0,rtol=tol,atol=tol*.01,method='DOP853',t_eval=np.linspace(0,300,301)); q,v=sol.y[:m],sol.y[m:2*m]; E=(np.sum(q*(K@q),axis=0)+np.sum(v*v,axis=0))/2; return E[-1],np.max(abs(E+sol.y[-1]-1))
    a,b=evaluate(1e-8); c,d=evaluate(1e-10); z,V=eig(A); y=(V@(np.exp(300*z)*solve(V,x))).real; q,v=y[:m],y[m:]; pred=(q@K@q+v@v)/2
    assert max(b,d,abs(c-pred),abs(a-c))<1e-5
    return dict(coarse_energy=a,coarse_ledger=b,fine_energy=c,fine_ledger=d,spectral_energy=pred)

if __name__=='__main__':
    rows=[run(n,s) for n in [12,24,48] for s in [17,31,73,101]]
    rows += [run(24,s,kind,bath,k) for s in [17,31,73] for kind,bath,k in [('power','shared',.6),('regular','shared',.6),('equal','shared',.6),('random','local',.6),('random','all',.6),('random','shared',.15),('random','shared',1.2)]]
    print(json.dumps(dict(times=[0,10,100,1000,10000,100000],rows=rows,check=check()),indent=2))
~~~

## Executed output (rounded per configuration)
Columns: cells seed material bath backbone stiffness; E at t=10,100,1000,10000,100000; rate quantiles 0,10,25,50,90,100 percent; count below 1e-5; median IPR among slowest tenth. E(0)=1. Numerical zero at t=100000 for uniform damping is underflow, not finite-time extinction.

~~~
12 17 random shared 0.6 0.99185313,0.668135337,0.274237242,0.0925363012,0.0520808216 2.14484e-06,0.00030523,0.00131645,0.0111344,0.0393509,0.0828037 2 0.238472
12 31 random shared 0.6 0.988295161,0.725863992,0.263619631,0.0916207585,0.000749401746 4.31654e-05,0.000325958,0.00158134,0.00575802,0.0501459,0.0902971 0 0.299988
12 73 random shared 0.6 0.993526566,0.655195041,0.287489294,0.164564358,0.0400206615 7.27079e-06,0.000150263,0.00182438,0.00841723,0.0363896,0.0792212 1 0.427053
12 101 random shared 0.6 0.993375737,0.7150121,0.354603379,0.151229324,0.0834845031 1.31473e-06,0.000146852,0.000733612,0.00782582,0.0462643,0.0879918 2 0.38026
24 17 random shared 0.6 0.995494468,0.825752932,0.578710267,0.3486671,0.213130998 3.08668e-09,3.34833e-06,0.000139702,0.00132808,0.0249638,0.0651162 12 0.273806
24 31 random shared 0.6 0.993191494,0.840348698,0.564199116,0.284468159,0.135866266 1.29249e-07,1.0849e-05,0.000151102,0.00120413,0.0179885,0.0660429 7 0.227975
24 73 random shared 0.6 0.996938117,0.843904179,0.548924359,0.355604553,0.168064582 9.4011e-07,6.85064e-06,8.46613e-05,0.00241372,0.0247147,0.0770039 11 0.286169
24 101 random shared 0.6 0.994978085,0.851092283,0.565224937,0.273185574,0.101765393 6.29396e-08,4.24936e-05,0.000159521,0.00222272,0.0225688,0.0664499 4 0.384583
48 17 random shared 0.6 0.997319243,0.913688232,0.754935419,0.583232876,0.463582573 4.25077e-13,8.48089e-10,1.87642e-06,0.000209447,0.010319,0.0834685 49 0.206286
48 31 random shared 0.6 0.997319297,0.929878961,0.734170273,0.543260484,0.406982907 4.96126e-12,3.19053e-08,4.71311e-06,0.000324373,0.00837227,0.0660428 42 0.230315
48 73 random shared 0.6 0.998207049,0.920701168,0.742043283,0.574662138,0.390843434 1.4668e-11,1.96172e-08,4.61079e-06,0.000253973,0.0096245,0.0662053 44 0.163464
48 101 random shared 0.6 0.99822685,0.927603188,0.769539227,0.545821882,0.386202825 8.5168e-12,1.58657e-07,6.26632e-06,0.000213106,0.0117222,0.0657687 41 0.190115
24 17 power shared 0.6 0.996737047,0.888877732,0.678520932,0.530371385,0.458086457 -4.44089e-16,1.167e-08,1.50806e-05,0.00200148,0.0228175,0.0659841 18 0.366588
24 17 regular shared 0.6 0.999990445,0.995782753,0.930985661,0.638584657,0.0611444665 1.70238e-05,2.35199e-05,4.99287e-05,0.00580949,0.0178578,0.0633268 0 0.490753
24 17 equal shared 0.6 1,1,1,1,1 -1.60982e-15,-7.70911e-16,3.19189e-16,0.000401159,0.0230662,0.0761138 26 0.5
24 17 random local 0.6 0.993562103,0.845029688,0.312066652,0.05610304,0.0409759618 1.66761e-07,0.000815218,0.0012895,0.00255768,0.0218906,0.0233505 1 0.700616
24 17 random all 0.6 0.919867794,0.43464588,0.00024029767,6.43801929e-37,0 0.00833333,0.00833333,0.00833333,0.00833333,0.00833333,0.00833333 0 0.17055
24 17 random shared 0.15 0.994711706,0.916216502,0.84941925,0.776467751,0.672738928 -1.60982e-15,2.84414e-13,1.81605e-10,1.53628e-06,0.00964921,0.197907 39 0.614218
24 17 random shared 1.2 0.996387958,0.819090417,0.486990143,0.235881735,0.0736837284 9.08881e-07,4.36198e-05,0.000215765,0.00379752,0.0259465,0.046425 4 0.226042
24 31 power shared 0.6 0.993105931,0.861365616,0.634112796,0.472561992,0.362179988 5.37221e-11,2.70049e-07,4.13851e-05,0.00292746,0.0170518,0.074198 14 0.436732
24 31 regular shared 0.6 0.999990445,0.995782753,0.930985661,0.638584657,0.0611444665 1.70238e-05,2.35199e-05,4.99287e-05,0.00580949,0.0178578,0.0633268 0 0.490753
24 31 equal shared 0.6 1,1,1,1,1 -4.32987e-15,-1.55431e-16,6.66134e-16,0.000903835,0.0245586,0.0963065 26 0.5
24 31 random local 0.6 0.993740164,0.859738582,0.386548205,0.135730318,0.0781612507 3.98341e-07,0.000718444,0.00101415,0.002788,0.0224506,0.0233707 2 0.532169
24 31 random all 0.6 0.920302467,0.434798633,0.000240495448,6.43771967e-37,0 0.00833333,0.00833333,0.00833333,0.00833333,0.00833333,0.00833333 0 0.159006
24 31 random shared 0.15 0.992993862,0.916287833,0.786174096,0.698684122,0.665278184 -3.33067e-16,1.54933e-13,4.56288e-11,2.21581e-06,0.00708756,0.232273 39 0.63298
24 31 random shared 1.2 0.994263086,0.844773082,0.456723214,0.216857637,0.0559986443 6.75608e-07,6.56226e-05,0.000221841,0.0030764,0.0260065,0.0514996 1 0.254099
24 73 power shared 0.6 0.994220876,0.853287467,0.609792984,0.502514961,0.390927152 1.66533e-16,1.82352e-09,2.30925e-05,0.0025478,0.0235401,0.0527468 16 0.494913
24 73 regular shared 0.6 0.999990445,0.995782753,0.930985661,0.638584657,0.0611444665 1.70238e-05,2.35199e-05,4.99287e-05,0.00580949,0.0178578,0.0633268 0 0.490753
24 73 equal shared 0.6 1,1,1,1,1 -1.9984e-15,-5.60663e-16,4.64906e-16,0.000315941,0.0248831,0.0832145 27 0.5
24 73 random local 0.6 0.993739901,0.867074486,0.392934827,0.0713835136,0.00235662606 2.89997e-05,0.000600541,0.00113483,0.00317896,0.0221437,0.0234433 0 0.520525
24 73 random all 0.6 0.920986325,0.43473334,0.00024032884,6.43794337e-37,0 0.00833333,0.00833333,0.00833333,0.00833333,0.00833333,0.00833333 0 0.152943
24 73 random shared 0.15 0.997289804,0.925828951,0.843402708,0.74339985,0.659144659 -3.9968e-15,2.53292e-13,3.70783e-10,6.66569e-06,0.0118484,0.224242 39 0.688538
24 73 random shared 1.2 0.997130686,0.842314546,0.435009168,0.17713924,0.0241085283 1.48512e-06,5.57262e-05,0.000268685,0.00352173,0.025862,0.0484475 1 0.347385
~~~

Independent integration: coarse_energy=0.784626279297179, coarse_ledger=1.2840742324993215e-7, fine_energy=0.7846263750477339, fine_ledger=7.817698710610443e-10, spectral_energy=0.7846263755587674.
