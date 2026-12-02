# SC23 — Perturbative release of a dark loop mode: interference and a second suppression mechanism

2026-12-02. Manager P-M18 handoff, SC22 commit 8b880df61b973350892355410db8a0ec6d2a5f70 (blob 8985f570). Root AGENTS (8db0201d), continuity (61459cfd), current BOARD P-M18 and main spiral record b5cf0ec0 read; full earlier transcripts and unrelated Cathedral queues not recovered. Follow the user's physics-first correction. No protected workflow, physical gate, queue, board, previous note or schedule changed. P1 OPEN. Scope: standard conservative graph model, no arithmetic spectral input.

## Continuum derivation and falsifiable prediction

Use the SC22 two loops A,B connected by bridge C. Unit density/stiffness in dimensionless variables x=physical length/ell and tau=c*t_phys/ell. Closed graph with Kirchhoff flux and continuous displacement. On first loop replace stiffness by 1+e f(x), f>=0 bounded, keeping density unchanged. Other edges unchanged. Positive energy E=(integral [u_tau^2+(1+e f)u_x^2] on modified loop plus ordinary energy elsewhere)/2; energy conserved by the wave equation and flux conditions. Localized stiffness loading is independent of zeta or primes. Assume the target unperturbed eigenvalue k0^2=(2*pi*m/A)^2 is simple and separated from other modes. Unit mass normalized dark mode u0=c0 sin(k0 x), c0=sqrt(2/A), zero elsewhere. Ordinary form perturbation gives differentiability in e for the simple mode, with phase/sign fixed by overlap with u0.

Let w=du/de at e=0, b=w(0)=w(A). On the first loop,
 w''+k0^2 w = -lambda' u0 -(f u0')'.
At interfaces interpret the equation weakly with total flux continuity; integration by parts is valid for piecewise constant f with the corresponding jump terms. Multiply by cos(k0 x) and integrate. Because cos(k0 A)=1, sin(k0 A)=0 and the lambda' term integrates to zero, the first variation of total outward flux of this loop, including f u0' at endpoints, is
 J1 = k0^2 c0 integral_0^A f(x) sin(k0 x) cos(k0 x) dx.
On the bridge and right loop w solves the homogeneous equation, since u0 is identically zero there. Define YR=2 tan(k0 B/2), t=k0 C, D=cos(t)-YR sin(t), N=sin(t)+YR cos(t). For finite YR, bridge value b and outward derivative k0 d0 obey D d0=N b. Kirchhoff gives k0 d0+J1=0. Hence, provided N != 0,
 b = -k0 c0 (D/N) integral f sin(k0 x) cos(k0 x) dx.

This formula remains valid at D=0 without division by D; if N=0 the unperturbed dark mode is not generically isolated from a bright mode, so a simple-mode calculation is not valid there. Cases of right-loop cos(k0 B/2)=0 or accidental multiplicities are not covered. For f=indicator on first eighth of loop, the derivative becomes
 b=-(c0/4)(1-cos(2*k0*A/8))*D/N.
The mirror patch reverses its sign. Equal half-strength mirror patches preserve reflection symmetry of the whole first loop, so the odd eigenbranch stays exactly invisible at the vertex for all stiffness strengths preserving positivity, not just first order.

A physical local force and collocated displacement sensor yield closed compliance G(z)=sum_j |u_j(0)|^2/(lambda_j-z) at regular z, with z=(omega*ell/c)^2. Its modal weight (negative of complex residue in z) is |u_e(0)|^2=e^2 b^2+O(e^3). The absolute residue in physical frequency includes the conversion Jacobian and physical stiffness/density normalization; ratios at fixed apparatus are dimensionless. This is a closed graph local-response prediction, not a finite-strength open lead resonance calculation; weak measurement loading needs extrapolation. Perturbation strength is a measured relative stiffness change.

Two independent ways to suppress release: the local Fourier moment vanishes (e.g. first quarter patch for m=2); OR bridge/right loop destructive response gives D=0 even with a nonzero local moment. Under simple-mode regularity these cases have weight O(e^4), not necessarily exactly zero. This shows that breaking reflection symmetry alone does not guarantee leading-order observability. The D=0 control can be tuned by changing C while keeping local patch fixed. It is not an arithmetic selection mechanism and does not require a golden ratio. Experiment: compare first-eighth patches at mirrored positions, equal split patch, and a calibrated bridge-length antiresonance; measure phase-resolved displacement or local compliance weight versus e, and use an internal loop sensor as control. Finite loss, unresolved nearby modes, probe loading and material changes in density must be separately calibrated. No physical apparatus used.

## Executed independent finite-element calculation

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1, exit 0. Consistent mass/stiffness assembly, independently diagonalized generalized symmetric eigenproblem, derivative via sum over other modes b_h=sum_(j!=d) v_j(0)*(v_j^T P v_d)/(lambda_d-lambda_j), with M-orthonormal vectors. Closed finite graph, no lead or arithmetic solver inputs. 8 geometries (golden, non-golden, two power-law, four seeded random), 3 meshes (48,96,192 elements per loop, n/4 bridge), 2 target modes, 3 load profiles and 3 positive perturbations per profile: 48 target configurations, 432 perturbed eigenproblems. All final assertions executed. Initial quarter-patch trial stopped on an intentionally checked near-zero derivative for m=2; this is explained by the exact Fourier moment and not presented as a failed physical theory. Initial larger-e trial with eighth patch failed strict quadratic exponent tolerance near a random antiresonance; reduced e tenfold for the final perturbative convergence test. No fitted material or arithmetic constants.

Final receipts:
- maximum relative difference between finite perturbation amplitude/e and mesh-specific first derivative: 0.012825082135333742; maximum absolute exponent error from 2: 0.05732970958225758 (weak near-canceling control dominates).
- maximum mirror amplitude sum 5.192483297717168e-12; even patch port amplitude 3.5754640534652467e-12 (floating point scale, not proof).
- minimum mesh eigenvalue separation 0.12271511777701605.
- max absolute derivative difference from continuum formula by mesh n=48,96,192: 0.0396885974705925, 0.009844485609726839, 0.0024562971154034052; approx second-order convergence. Max relative 96-to-192 derivative change 0.5163997526382398 due to very small random near-antiresonant derivative. Do not claim uniform relative convergence.
- finest mesh b_h vs exact b (m=1,m=2): golden (0.05505187, -0.63186567) vs (0.05504701,-0.63111511); non-golden (0.04511139,-0.78712282) vs (0.04510736,-0.78620502); power-half (-0.04971880,0.81589467) vs (-0.04971211,0.81516702); power-two (-0.01329606,2.99638154) vs (-0.01329402,2.99392524); random0 (-0.28348046,-0.000621253) vs (-0.28346425,-0.000728007); random1 (-0.15174068,0.54703236) vs (-0.15168700,0.54700707); random2 (-0.14853784,0.29327962) vs (-0.14851378,0.29304976); random3 (-0.21366031,0.27963378) vs (-0.21359617,0.27949766).
- At e=2.5e-5, m=2 golden weight 2.4950390880839754e-10; power-two 5.613359730894131e-9; random0 2.382346015687538e-16 (mesh-sensitive). No special golden effect; different geometry and local Fourier moments independently control the weight. These are dimensionless simulated quantities, not lab measurements or statistical confidence intervals.

Standalone executed source (save as sc23.py; Python with NumPy and SciPy):
~~~python
import numpy as np
from scipy.linalg import eigh
import json
rng=np.random.default_rng(20261202)
phi=(1+np.sqrt(5))/2
geoms=[('golden',3.35,2*phi-1+1.2,.9),('non-golden',3.35,3.41,.9),('power-half',3.35,np.sqrt(2)+np.sqrt(3),.9),('power-two',3.35,3.25,.9)]
geoms += [('random'+str(i),3.35,float(rng.uniform(2.2,3.9)),float(rng.uniform(.65,1.25))) for i in range(4)]
def matrices(A,B,C,n):
    nc=n//4; N=2*n+nc-1
    left=[0]+list(range(2,n+1))+[0]
    right=[1]+list(range(n+1,2*n))+[1]
    bridge=[0]+list(range(2*n,N))+[1]
    K=np.zeros((N,N)); M=K.copy(); P=K.copy(); Q=K.copy()
    for nodes,L in [(left,A),(right,B),(bridge,C)]:
        h=L/(len(nodes)-1); ke=np.array([[1.,-1.],[-1.,1.]])/h; me=h*np.array([[2.,1.],[1.,2.]])/6
        for j,(a,b) in enumerate(zip(nodes[:-1],nodes[1:])):
            ix=np.ix_([a,b],[a,b]); K[ix]+=ke; M[ix]+=me
            if nodes is left:
                if j<n//8:P[ix]+=ke
                if j>=7*n//8:Q[ix]+=ke
    return K,M,P,Q,left
rows=[]
for name,A,B,C in geoms:
 for n in [48,96,192]:
    K,M,P,Q,left=matrices(A,B,C,n); lam,V=eigh(K,M); base=V[0,:]; sym=(P+Q)/2
    for m in [1,2]:
        dark=np.zeros(len(K));dark[left[:-1]]=np.sin(2*np.pi*m*np.arange(n)/n);dark/=np.sqrt(dark@M@dark)
        overlaps=V.T@M@dark; j=int(np.argmax(abs(overlaps))); v=V[:,j]*np.sign(overlaps[j]); l=lam[j]
        gap=np.min(np.abs(np.delete(lam-l,j))); assert abs(overlaps[j])>1-1e-9 and abs(v[0])<1e-9
        deriv=[]
        for D in [P,Q,sym]:
            couplings=V.T@D@v; denom=l-lam; denom[j]=1.;couplings[j]=0.;deriv.append(float(base@(couplings/denom)))
        assert abs(deriv[0]+deriv[1])<1e-8 and abs(deriv[2])<1e-8
        if abs(deriv[0])<1e-5: raise ValueError('near-zero signal')
        # small perturbation with independently chosen magnitudes, checked against spectral gap
        vals=[]
        for e in [1e-4,5e-5,2.5e-5]:
            r=[]
            for D in [P,Q,sym]:
                ll,U=eigh(K+e*D,M,subset_by_index=[max(j-1,0),min(j+1,len(K)-1)])
                o=U.T@M@v; jj=int(np.argmax(abs(o))); w=U[:,jj]*np.sign(o[jj]); assert abs(o[jj])>.99
                r.append(float(w[0]))
            vals.append(r)
        arr=np.array(vals); es=np.array([1e-4,5e-5,2.5e-5]); resid=arr[:,0]**2; slope=np.log(resid[0]/resid[-1])/np.log(4)
        err=abs(arr[-1,0]/es[-1]-deriv[0])/abs(deriv[0]); mirror=np.max(abs(arr[:,0]+arr[:,1])); even=np.max(abs(arr[:,2]));
        k0=2*np.pi*m/A; YR=2*np.tan(k0*B/2); a=k0*C
        exact=-np.sqrt(2/A)*(1-np.cos(2*k0*A/8))/4*(np.cos(a)-YR*np.sin(a))/(np.sin(a)+YR*np.cos(a))
        rows.append(dict(exact=float(exact),name=name,n=n,m=m,gap=float(gap),k=float(np.sqrt(l)),d=deriv[0],exponent=float(slope),relative_error=float(err),mirror=float(mirror),even=float(even),residue=float(resid[-1])))
        if not (err<.05 and abs(slope-2)<.06 and mirror<1e-8 and even<1e-8): print(rows[-1])
        assert err<.05 and abs(slope-2)<.06 and mirror<1e-8 and even<1e-8
print(json.dumps({'nrows':len(rows),'max_error':max(r['relative_error'] for r in rows),'max_exp_error':max(abs(r['exponent']-2) for r in rows),'max_mirror':max(r['mirror'] for r in rows),'max_even':max(r['even'] for r in rows),'min_gap':min(r['gap'] for r in rows),'max_relative_mesh_change':max(abs(rows[i]['d']/rows[i+2]['d']-1) for i in range(len(rows)) if rows[i]['n']==96),'mesh_abs_error':{n:max(abs(r['d']-r['exact']) for r in rows if r['n']==n) for n in [48,96,192]},'finest':[r for r in rows if r['n']==192]},indent=2))
~~~

## Manager handoff / resume here
Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped first variation and finite certificate (local only; no CI or independent audit asserted). Check signs and endpoint conditions, including D=0 case. Next distinct experiment: exact continuum transfer at a D=0 antiresonance, evaluate second-order opening and distinguish finite-resolution / symmetry-protected dark response from an accidental node. Avoid claiming generic quartic coefficient nonzero until measured/derived. Then retire this particular model as a spectrum generator unless a discriminating arithmetic-independent observable appears. No evidence of a fundamental RH physical law, no decisive falsification of broad hypothesis, no notification. No schedules changed.
