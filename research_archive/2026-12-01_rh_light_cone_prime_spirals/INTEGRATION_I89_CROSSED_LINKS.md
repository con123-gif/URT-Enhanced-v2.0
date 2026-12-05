# P-I89 — crossed passive links retain edge coupling after diagonal cancellation (2026-12-05)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytical candidate and executed finite tests; independent audit requested; P1/G1 OPEN. Sources: AGENTS a45bff80; BOARD 75a45667618b9fd9f3d0d49a4c7a99db4d847e44, M89 handoff; I88 d75752b3db5947c5212682003fb3b1a132cae943; manuscript dd1797a5; obligations f1b44be5. State 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd inspected (headings/excerpts); CI summary 637461eb, run 47514556661 at f7a02a4 predates this result. Relevant recovered November/December conversations contain the prime-delay network and previous material-dependent clocks, not this specific crossed-link model; not exhaustive historical retrieval or literature priority.

## Physical model and prediction

Take I88 identical source dimer and full infinite two-rail nearest-neighbor lead, but connect source and receiver with corresponding-rail springs and crossed-rail relative-velocity inerters. All individual spring constants and inertances positive; original physical-coordinate energy is sum of nonnegative squared differences of displacements and velocities plus native mass energy. Translational and rail exchange symmetries retained. Optical projection maps same-rail relative displacement to (e0-ej) and crossed-rail relative velocity to (e0+ej), where e0 is source coordinate and ej lead contact. Define Sminus=sum a_j(e0-ej)(e0-ej)^T and Splus=sum a_j(e0+ej)(e0+ej)^T, fixed finite support, a_j>0, A=sum a_j. Reference units rail mass and nearest-neighbor stiffness; E=omega² in reference units, Delta>0 native rung optical squared frequency, L lead Laplacian with zero source block. M=I+g mu Splus; K=Delta I+L+g kappa Sminus; g>0, mu,kappa>0. Both positive on optical sector. Independently imposed ratio kappa=Delta mu (NOT selected by rail symmetry) cancels all contact diagonal loading at E=Delta while off-diagonal loading adds: (K-Delta M)e0=-2g kappa sum a_j ej. Thus the I88 same-orientation nonradiating conclusion does not extend to all positive reciprocal multi-link geometries. Acoustic sector remains decoupled by rail symmetry. This is source-to-optical-lead radiation, not acoustic-to-optical conversion.

For z=E-Delta, h=g(kappa-E mu), j=g(kappa+E mu), q0=1+g mu A, the pencil P=E M-K has source diagonal z-h A, lead block zI-L-h diag(a), and source-to-lead row +j a^T. Free lead resolvent G=c r^|i-j| with c=1/sqrt(z(z-4)) branch ~1/z, r=(2-z+sqrt(z(z-4)))/2. Q=a^T(I-h G diag(a))^-1 G a. F=z-hA-j²Q. For initially localized source velocity e0, normalized energy spectral measure is that of M^(1/2)e0/sqrt(q0) under the self-adjoint positive H=M^(-1/2)K M^(-1/2). Exact Stieltjes transform m=[g² mu² Q+(q0-g mu j Q)²/F]/q0 (direct block inversion with M e0=(q0,g mu a)). All quantities have the dimensionless reference convention; in physical units shifts of squared frequency are multiplied by reference stiffness/mass.

At ratio match h=-g mu z, j=g(2kappa+mu z). At z=g^(4/3)w with fixed w off positive real axis, c scales as g^(-2/3) times -1/(2sqrt(-w)), with branch positive for negative real w. Since hG=O(g^(5/3)) and G-c11^T=O(1) on finite support, Q=A²c+O(1)+o(1). Set D=(2kappa A)²/2>0 and C=D^(2/3). Then g^(4/3) F^(-1) tends to [w+D/sqrt(-w)]^(-1), and the same limit holds for g^(4/3)m. In particular a below-band pole satisfies z_b/g^(4/3) -> -C by analytic convergence near the simple root, with F'(z_b)->3/2, and physical spectral weight ->2/3. On positive x, sqrt(-(x+i0))=-i sqrt(x). Rescaled absolutely continuous density tends locally uniformly to D sqrt(x)/[pi(x³+D²)]. Integral from zero to infinity is 1/3 by substitution u=x^(3/2). Unit positivity and compact exhaustion imply total continuum mass ->1/3, other possible weights ->0. No need to assume all other finite-g poles absent. This is asymptotic source spectral mass, not by itself a proof of asymptotic spatial flux completeness. For fixed nonzero mismatch b=kappa-Delta mu, hA=g b A+O(g z), so on the proposed g^(4/3) scale first-order diagonal detuning dominates. To retain finite edge-scale detuning requires b=O(g^(1/3)); symmetry does not protect the ratio. Same-orientation matched spring/inertance links instead give exact compact eigenmode as I88. Predicted universal 2/3:1/3 split within this *selected matched band-edge model*, not an arithmetic constant or independently generated RH law. This is ordinary 1D square-root band-edge self-energy physics, no novelty claim.

## Executed local experiment and limitations

OPENBLAS_NUM_THREADS=1 python /tmp/i89.py, final exit 0. Eight profiles: single, uniform, inverse-power, golden, four seeded random, fixed A values as below. 24 bound-pole solves, 120 quadrature segments, 24 independent central finite-difference derivative checks, 16 positive generalized eigendecompositions on 401 coordinates with energy normalization, 32 finite/infinite complex resolvent checks, 16 exact same-orientation controls. Maximum derivative discrepancy 3.26923422e-9, finite-g ledger discrepancy 1.50279789e-12. At smallest g=.00015625 maximum relative pole coefficient error .00445066138 and absolute bound/continuum fraction errors .00142738512. Across profiles at that g, pole coefficient ratios .99554934–.99988454, bound weight .66523928–.66666879, continuum .33333121–.33476072. Initial N=100 independent finite-chain comparison failed tolerance 2e-5; increased to N=400 (not tolerance relaxation), final assertions all passed. No assertion that failure cause was rigorously isolated beyond boundary-length change. Solver explicitly assume_a='gen' per M89 I88 correction. No interval-certified quadrature, actual laboratory test, or CI replay. Detuning scaling analytical only; no detuning sweep this run. Ideal inertances, selected matched ratio, symmetry and fixed lead dimension; no fitted arithmetic quantities or zeta inputs.

Replay (exact final script):
~~~python
import numpy as np
from scipy.linalg import solve, eigh
from scipy.optimize import brentq
from scipy.integrate import quad
rng=np.random.default_rng(891205)
phi=(1+np.sqrt(5))/2
profiles=[np.ones(1),np.ones(4),1/np.arange(1,5),phi**-np.arange(4)]+[rng.uniform(.2,2,4) for _ in range(4)]
profiles=[a/a.sum()*A for a,A in zip(profiles,[1,.8,1.2,1,.7,.9,1.3,1.5])]
Delta=1.25;mu=1.;kappa=Delta*mu
def calc(z,g,a,cross=True,ratio=1):
    A=a.sum(); q0=1+g*mu*A; E=Delta+z; k=kappa*ratio; h=g*(k-E*mu); j=g*(k+E*mu) if cross else h
    z=complex(z); s=np.sqrt(z)*np.sqrt(z-4); c=1/s; r=(2-z+s)/2
    dist=abs(np.arange(len(a))[:,None]-np.arange(len(a))[None,:]);G=c*r**dist
    Q=a@solve(np.eye(len(a))-h*G*a[None,:],G@a,assume_a='gen'); F=z-h*A-j*j*Q
    N=q0-(1 if cross else -1)*g*mu*j*Q
    return F,N,Q,q0
def density(k,g,a,ratio=1):
    z=4*np.sin(k/2)**2; F,N,Q,q=calc(z,g,a,ratio=ratio)
    return -((g*g*mu*mu*Q+N*N/F)/q).imag/np.pi*2*np.sin(k)
err=np.zeros(5); rows=[]; n=0
for a in profiles:
    A=a.sum();D=(2*kappa*A)**2/2; C=D**(2/3)
    for g in [.0025,.000625,.00015625]:
        scale=g**(4/3); z=brentq(lambda z:calc(z,g,a)[0].real,-2*C*scale,-.5*C*scale,xtol=1e-15)
        F,N,Q,q=calc(z,g,a); derivative=calc(z+1e-20j,g,a)[0].imag/1e-20; w=(N*N/(q*derivative)).real
        step=abs(z)*1e-4; fd=(calc(z+step,g,a)[0]-calc(z-step,g,a)[0]).real/(2*step)
        eps=np.sqrt(C*scale);pts=[0,eps/4,eps,4*eps,.5,np.pi]
        ac=sum(quad(lambda k:density(k,g,a),l,r,epsabs=1e-10,epsrel=2e-8,limit=150)[0] for l,r in zip(pts[:-1],pts[1:])); n+=1
        err[0]=max(err[0],abs(fd-derivative));err[1]=max(err[1],abs(w+ac-1))
        if g==.00015625:
            err[2:]=np.maximum(err[2:],[abs(z/(-C*scale)-1),abs(w-2/3),abs(ac-1/3)])
        rows.append((g,z/(-C*scale),w,ac))
    N=400; L=np.zeros((N+1,N+1)); Ssame=L.copy(); Scross=L.copy()
    for i in range(1,N):
        v=np.zeros(N+1);v[i]=1;v[i+1]=-1;L+=np.outer(v,v)
    for j,x in enumerate(a):
        v=np.zeros(N+1);v[0]=1;v[N//2+j]=-1; Ssame+=x*np.outer(v,v)
        v[N//2+j]=1;Scross+=x*np.outer(v,v)
    for g in [.01,.1]:
        M=np.eye(N+1)+g*mu*Scross;K=Delta*np.eye(N+1)+L+g*kappa*Ssame
        H=K-Delta*M; e=np.eye(N+1)[:,0]; assert abs(H[0,0])<1e-14 and np.linalg.norm(H@e)>0
        ev,V=eigh(K,M);weights=(V.T@M@e)**2/M[0,0]; assert min(ev)>0 and abs(weights.sum()-1)<1e-12
        for z in [.03+.03j,-.05+.04j]:
            q=M@e; response=q@solve((Delta+z)*M-K,q,assume_a='gen')/(e@q)
            F,NN,Q,q0=calc(z,g,a); pred=(g*g*mu*mu*Q+NN*NN/F)/q0
            assert abs(response-pred)<2e-5
        Ms=np.eye(N+1)+g*mu*Ssame;Ks=Delta*Ms+L
        assert np.linalg.norm((Ks-Delta*Ms)@e)<1e-14
print('profiles/cases',len(profiles),n,'errors derivative,ledger,root,weight,continuum',err)
for g in [.0025,.000625,.00015625]:
    arr=np.array([r[1:] for r in rows if r[0]==g]);print(g, 'min',arr.min(0),'max',arr.max(0))
assert err[0]<1e-7 and err[1]<2e-6 and max(err[2:])<.03
~~~

Physical discriminator: independently calibrate rung cutoff and both contact elements, excite localized source velocity, measure below-band normal-mode overlap and lead spectral energy, compare same vs crossed orientation at matched and deliberately detuned ratio. Bound spectral weight is not simply instantaneous source energy, as bound mode has a lead tail. Resolve g^(4/3) squared-frequency scale and g-dependent localization length before interpreting finite samples. No arithmetic modes or proof of RH.

RESUME HERE: manager independently audit signed cross pencil, 2/3 residue, continuum exhaustion and ratio sensitivity; next derive cross-sector energy transfer with an acoustic port and no manually tuned ratio, or show scoped obstruction. No user notification warranted; previous research and protected files unchanged.
