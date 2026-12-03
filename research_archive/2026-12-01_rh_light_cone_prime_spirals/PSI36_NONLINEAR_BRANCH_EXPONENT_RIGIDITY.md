# PSI36 — 2026-12-03 — nonlinear conservative branching: weak-field exponent rigidity

Manager handoff / independent audit requested. Preflight AGENTS 8db0201d; state f6d32134; research log 4124ec61; protocol ca67d897; continuity 61459cfd; current BOARD ca3a1292 (M42 assignment many-channel escape/return); SPIRAL_INTERACTIONS 63cdcb79; actual PSI35 diff at 049c669082f36a8c4e8fc26341215ff6525995de. Board and lane searched for Mach-Zehnder, bounded distortion, weak-field exponent and Kerr branching; no exact match. PSI33/34 deal with central-return identifiability, PSI35 static path-resolved branching. Here the splits respond to the local propagated field, not externally set for each path. Full old conversations and every peer auxiliary file were not recovered; no old Cathedral operator/gate evaluation or CI run. Prior static branch proof is used only under its stated assumptions.

## Exact result: action-dependent branching cannot select a new asymptotic exponent in this passive tree

Take a fixed carrier, matched distinct output ports and an oriented tree of junctions (no return or coherent recombination between paths). I is pulse action in fixed reference units, or monochromatic power in reference units for a fixed observation duration. At type i, incident action I splits into an escaping part q_i(I)I and child actions w_ij(I)I with q_i+sum_j w_ij=1, all nonnegative. No absorption or external feedback. This is an ideal local envelope model. The field evolves along the tree; nonlinear splitting is not assumed independent of the past. Suppose q_i(I)>=q_min>0, q_i(I)<1 on 0<I<=I0, and a finite number of types and children. Assume weak-field fractions q_i(0),w_ij(0)>0 and that for 0<I<=eps the absolute log-ratios to their weak-field limits are <=L I (more generally <=L I^a with a>0). No need for positivity of every child at larger I. These are independent material hypotheses, not consequences of RH or conservation.

Along every path, I_n<=I0 r^n, r=1-q_min<1. If I0<=eps, compare to the static weak-field tree on the same path labels. Its escaped fraction p0=q_j(0) product w_e(0); nonlinear fraction p=q_j(I_n) product w_e(I_k). Thus

  |log(p/p0)| <= B = L I0/(1-r)

by summing the log deviations, including the terminal escape fraction. For Holder exponent a use B=L I0^a/(1-r^a). Exact pathwise bound, independent of depth. It neither assumes random phases nor uses a fitted exponent. Both sets of output fractions sum to one by geometric decay of remaining action. For the output-action-weighted tail F(x)=sum_{p<=exp(-x)} p, F0 similarly,

  exp(-B) F0(x+B) <= F(x) <= exp(B) F0(x-B).

This follows by inclusion of the shifted threshold events and the pointwise weight bound. Consequently the static exponent s*=lim -log F0(x)/x is exactly preserved. In the finite-type positive case PSI35's Perron result gives rho([w_ij(0)^(1-s*)])=1 when each row has at least two positive children. In the one-type case the same result follows directly by tilting the two branch weights to probabilities w_j(0)^(1-s*), stopping the positive log-action sum at the desired threshold, and bounding the overshoot by max_j(-log w_j(0)); terminal q contributes only a constant shift. This yields two positive exponential bounds of rate s*.

For arbitrary finite I0, choose a finite N with I0 r^N<=eps. The first N levels contain finitely many output paths, whose positive fractions are eventually above the tail cutoff. The remaining tree is a finite mixture of subtrees rooted at positive surviving actions I_v. At least one survives because q_i(I)<1 at every positive input and conservation. Zero-action branches are dropped. A subtree's normalized fraction p' contributes absolute fraction (I_v/I0)p'; its tail argument is x+log(I_v/I0), and its weight is I_v/I0. Each surviving weak-field subtree has the same s* (strictly positive finite-type weak-field matrix). Finite positive mixtures and finite shifts preserve the exponential rate. Thus even exact high-power switching of branches to dark ports, or arbitrarily strong but finite Kerr response, cannot change the asymptotic exponent under these hypotheses. It can change finite tail counts and prefactors substantially. For the model this closes the mechanism of selecting a universal half exponent by smooth nonlinear response at finite input action: the exponent is set by the independently calibrated weak-field fractions. Does not establish an exact asymptotic prefactor or a spectral zero theorem. Physical time of flight and Fourier dual of log action are distinct.

## Physical realization and controls

At each junction first tap fraction q into a matched output using a real orthogonal coupler. For the remaining amplitude sqrt(1-q)*a, feed a two-arm ideal Mach-Zehnder. C=1/sqrt(2)[[1,1],[1,-1]] is real orthogonal. u=C(sqrt(1-q)*a,0); D(u) multiplies first arm by exp(i[d+2g|u_1|^2/(1-q)]), second arm unchanged; y=C D(u)u. Nonlinear phase is the exact Hamiltonian Kerr phase flow at fixed magnitude (plus fixed bias), dimensionless d and g in inverse reference action units if I is dimensional. This is ideal monochromatic propagation without absorption, dispersion, frequency conversion or memory. Norm conserved. Reverse traverse with conjugated outputs through C, the same phase map, then C, recovers the conjugated input; to reverse the entire network also reinject the escaped tap and all outgoing branches. No claim that a nonlinear scattering matrix is a linear reciprocal S matrix or that the forward map is symmetric for simultaneous inputs. For single incoming field, w_1(I)=(1-q)cos^2((d+gI)/2), w_2=(1-q)sin^2((d+gI)/2). This optical switching law is established physics (e.g. https://doi.org/10.1109/CLEOE-IQEC.2013.6800886, intensity-dependent MZI arm phase). The tail invariance is the scoped result here; no novelty priority claimed.

If d+gI stays in [lo,hi] subset (0,pi), log derivatives bounded by L=|g| max(cot(lo/2),tan(hi/2)), B=L I0/q. At q=.5, d=pi/2 gives weak-field weights .25,.25 and exponent .5. Changing d to 1.05 yields .524734866957; strong Kerr response cannot restore .5. Golden-control ratio w1/w2=phi and generic power control ratio 3^1.3 are deliberately calibrated controls, not predictions. Golden exponent .505133263, power .540023459. Random controls span .459832805 to .598836723, with varying q. The depth distribution q(1-q)^n is unchanged by any Kerr response when q is fixed. Flight-time distributions also unchanged if equal edge delays are imposed. No prime-log frequency or universal arithmetic structure generated.

## Executed numerical certificate

Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 13 independently specified parameter sets x 2 launch actions (.2,1), 26 forward amplitude tree experiments each with 32767 resolved exits (depth 0..14), plus 78 finite tail-bracket checks against all-depth weak-field tails obtained by finite stopping-prefix enumeration. Maximum absolute squared-amplitude formula residual 3.33066907e-16; reverse conjugation 3.35371896e-16; local flux 4.44089210e-16; total action including unresolved depth 9.99200722e-16; depth-law 1.94289029e-16. All assertions passed. Maximum absolute cumulative log-action distortion 1.490124293757, bounded by 2.93498111 for that case. At x=6, q=.5 balanced input I0=1, resolved tail .0624694824 without nonlinearity vs .0466948275 for g=.65 (unresolved action .0000305175781). Detuned .0367751916 vs .0441645429 for g=.85, same weak-field exponent .524734867. Largest omitted action in random controls .000990121959; no finite tail extrapolation asserted. Three additional strong switching controls through four initial levels followed by 40 descendant simulations (8,16,16; each 2047 resolved exits). All three retain .0625 total surviving action after four levels, maximum checked descendant residual 5.55111512e-16. Dark-root analytical zero appears as 2.34337466e-34 cumulative tiny branch mass in floating arithmetic; omitted in descendant check, not counted as numerical exact zero. Strong controls d=1.05, g=pi-d,4.8,9; common weak-field root .524734867. All assertions passed; no failed runs. No laboratory measurement, native CI or interval-certified simulation.

Reproduction (executed code, Python 3):
~~~python
import numpy as np
from scipy.optimize import brentq
rng=np.random.default_rng(361203)
phi=(1+np.sqrt(5))/2
models=[('balanced',.5,np.pi/2,0.),('balanced Kerr',.5,np.pi/2,.65),('balanced reverse',.5,np.pi/2,-.65),('detuned',.5,1.05,0.),('detuned Kerr',.5,1.05,.85),('golden control',.5,2*np.arctan(phi**(-.5)),.7),('power control',.5,2*np.arctan(3**(-.65)),.6)]
models += [('random'+str(k),rng.uniform(.35,.65),rng.uniform(.7,2.4),rng.uniform(-.35,.35)) for k in range(6)]
C=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
def run(q,d,g,I0,N):
    a=np.array([np.sqrt(I0)+0j]); b=np.array([I0]); out=[];base=[];mx=rev=flux=0.;worst=0.
    w=(1-q)*np.array([np.cos(d/2)**2,np.sin(d/2)**2]);lo,hi=sorted([d,d+g*I0]);assert 0<lo<=hi<np.pi
    B=abs(g)*max(1/np.tan(lo/2),np.tan(hi/2))*I0/q
    for n in range(N+1):
        I=abs(a)**2;out.append(q*I/I0);base.append(q*b/I0)
        worst=max(worst,np.max(abs(np.log(I/b))))
        u=C@np.array([np.sqrt(1-q)*a,np.zeros_like(a)])
        v=u.copy();phase=d+2*g/(1-q)*abs(u[0])**2;v[0]*=np.exp(1j*phase)
        y=C@v
        r=C@y.conj();r[0]*=np.exp(1j*(d+2*g/(1-q)*abs(r[0])**2));rr=C@r
        rev=max(rev,np.max(abs(rr-np.array([np.sqrt(1-q)*a.conj(),np.zeros_like(a)]))))
        expected=(1-q)*I*np.array([np.cos((d+g*I)/2)**2,np.sin((d+g*I)/2)**2]);mx=max(mx,np.max(abs(abs(y)**2-expected)))
        flux=max(flux,np.max(abs(np.sum(abs(y)**2,axis=0)+q*I-I)))
        a=y.T.ravel();b=(b[:,None]*w).ravel()
    p=np.concatenate(out);p0=np.concatenate(base);rem=np.sum(abs(a)**2)/I0;rem0=b.sum()/I0
    cons=max(abs(p.sum()+rem-1),abs(p0.sum()+rem0-1));depth=max(abs(np.array([v.sum() for v in out])-q*(1-q)**np.arange(N+1)))
    assert max(mx,rev,flux,cons,depth)<1e-12 and worst<=B+1e-11
    def tail(x):
        if x<=0:return 1.
        a=np.ones(1);ans=0.
        while len(a):
            hit=a<=np.exp(-x);ans+=a[hit].sum();a=a[~hit];ans+=q*a[q*a<=np.exp(-x)].sum();a=(a[:,None]*w).ravel()
        return ans
    for x in [2.,4.,6.]:
        actual=p[p<=np.exp(-x)].sum();lower=np.exp(-B)*tail(x+B);upper=min(1.,np.exp(B)*tail(x-B))
        assert actual<=upper+1e-12 and actual+rem>=lower-1e-12
    s=brentq(lambda s:np.sum(w**(1-s))-1,0,1)
    return np.array([mx,rev,flux,cons,depth,worst,B,s,rem,p[p<=np.exp(-6)].sum()])
rows=[]
for name,q,d,g in models:
    for I0 in [.2,1.]:
        r=run(q,d,g,I0,14);rows.append(r);print(name,I0,r)
print('cases',len(rows),'max residuals',np.max(np.array(rows)[:,:5],axis=0),'max distortion',max(r[5] for r in rows))
for name,d,g in [('dark root',1.05,np.pi-1.05),('crossed dark',1.05,4.8),('multiple phase turns',1.05,9.)]:
    q=.5;I=np.ones(1);escaped=0.;N0=4
    for n in range(N0):
        escaped+=q*I.sum();ang=d+g*I;I=(I[:,None]*(1-q)*np.stack([np.cos(ang/2)**2,np.sin(ang/2)**2],axis=1)).ravel()
    assert abs(escaped+I.sum()-1)<1e-14 and max(I)<= (1-q)**N0+1e-14
    rows2=[run(q,d,g,float(i),10) for i in I if i>1e-20]
    print('strong',name,'escape',escaped,'survive',I.sum(),'largest',max(I),'checked descendants',len(rows2),'tiny residual mass',I[I<=1e-20].sum(),'max residual',np.max(np.array(rows2)[:,:5]),'root',rows2[0][7])
~~~

## Measurement and remaining obstruction

Independently calibrate q,d,g at individual optical junctions (including low-power split), then inject two launch powers in the same matched tree. Record absolute outgoing energies by path and depth, retaining unresolved action as a rigorous finite-tail error bound under the ideal model. Compare measured path log-ratios to B and shifted empirical weak-field tails; vary bias d at fixed q as a discriminator against universal half threshold. Avoid extrapolating finite depth to an asymptotic exponent. A coherent recombiner, dynamic memory or gain breaks the assumptions, and material absorption, dispersion, bandwidth, pulse shape and quantum fluctuations limit the simple model. No true dynamical backreaction with persistent internal memory, no arithmetic data generated. Choosing instantaneous Kerr phase and a tree rather than full time-dependent bidirectional field was a deliberate model restriction to isolate an independently measurable nonlinear action response. It is not a solution to P1/G1.

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic theorem and local certificate; independent audit requested. P1/G1 OPEN. No broad falsification of RH-as-physics and no substantial new fundamental discovery; no user notification. Preserve all previous records, board ownership, old gates, workflows and schedules. RESUME HERE: do not repeat static or smooth feedforward branching sweeps. After checking latest board, investigate a conservative junction with a persistent internal oscillator retaining phase between incident packets; measure joint escape/return and test which bounded-distortion hypothesis fails if energy can return from the internal mode. Do not merely fit a new critical exponent.
