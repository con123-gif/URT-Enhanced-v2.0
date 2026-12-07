# PA145 — conserved modal chirality and its local breaking in reciprocal breathing geometry (2026-12-07)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact result and local executed checks; P1/G1 OPEN. Independent audit lane; manager handoff. No substantial fundamental discovery or broad falsification.

## Preflight and independent audit

Read root AGENTS.md, continuity protocol 61459cfd, BOARD.md 680db8c8 (M145 commit 349ad605dd2828bdd4577bec1ec4f8a7f97609ad), AUDIT.md e667c91f, manuscript 5d2ef71e, I143 c9cf3e06, previous PA144 commit 7cef58c39bb322ed81fc649a9a088e687bd6a2c0 and C148 certification commit 176897ac9a4797c49059844695e65b7105297295. C148 already independently replayed M145's zero-velocity preparations, so do not duplicate those trajectories. Earlier PA138 concerned directional transport in nonlinear chain, not the conserved angular momenta of degenerate linear spatial modes with reciprocal scalar stiffness. Historical full transcripts, all specialist files, old Cathedral state/log/CI not exhaustively recovered. No old files, schedules, physical gates or workflows touched.

M145 ACCEPT scoped Hamiltonian and symmetry, including exact E_geom'=FV=-E_wave'; K>=3/4; global block orthogonal rotations commute with L, preserve H and Q, including arbitrary initial momenta if jointly transformed. Zero initial mode coordinates and momenta imply invariant absence. Q''(0)=-E/M for zero p,Q,V under global coupling, time-reversal even remainder O(t^4). Verlet work expression equals dt*(V_end-dt*b_end/2)*(F_start+F_end)/2, i.e. midpoint drift velocity times trapezoidal force; numerical quadrature not exact discrete work conservation. Bare diagnostic is not a physical modal energy fraction in mixed cases. C148 supplies independent full trajectory replay; no second replay of its experiment here. No inference from finite crossings to exact temporal spectral lines.

I143 ACCEPT scoped embedded linear mode. With L=C-Eb, Vb=(b0/g)(L+2(Eb-d))e0 follows from the bound-state equation at e0 and the contact matrix. L W=-O U, L U+k Vb=-O W imply (O²-L²)U=k L Vb. The continuous strictly positive e0 spectral density in the interior lower channel makes a noncancelled squared simple pole nonintegrable; hence O=2(Eb-d). Substitution of U=k b0/g L/(O-L)e0 and W=-k b0/g O/(O-L)e0 solves both equations and the linear mechanical equation requires w²=O²-2k² chi/M. The polynomial division is L(L+O)/(O-L)=-L-2O+2O²/(O-L), consistent with stated surface resolvent. b^T U=0; bound-state phase in W is permissible. Preload is independently calibrated, not dynamically selected. Excess-energy matching subtracts different rest energies. Finite nonlinear loss includes interference, frozen waveform minimization is diagnostic not a proof of a global minimum or autonomous tuning; nonlinear receipts author-only, no replay. No broad nonlinear no-go.

## New discriminator: independent chirality charges and amplitude floor

Use M145's dimensionless ring Hamiltonian with q,p in R^N, Q,V, m a bond mask, K=1+m(Q+Q²), H=E, L=B^T B, geometry mass M and frequency w. For global m=1, choose orthonormal cosine/sine pair P_k of L at lambda_k>0 and write a=P_k^T q, b=P_k^T p. Then a'=b, b'=-lambda_k(1+Q+Q²)a. The signed modal area J_k=det(a,b) is independently conserved, even while mode energy exchanges with the common geometry. Orthogonal reflection in a modal plane flips J without changing Q(t) or total energy. In particular prepare b perpendicular to a, then flip b -> -b independently for any subset of pairs: reflection fixing a maps the complete trajectory and gives identical Q(t). Local directional field probes may still detect chirality. This strengthens zero-velocity phase invariance to a physical circulating-mode preparation.

For r=||a||>0, r''+lambda_k(1+Q+Q²)r=J_k²/r³ by the two-dimensional Lagrange identity. If J!=0, conservation and positivity imply E >= (J²/r²+(3/4)lambda_k r²)/2, hence for all time
r² >= J²/[E+sqrt(E²-(3/4)lambda_k J²)] >0.
No exact collapse of the standing-wave pair amplitude at any time. This is a conditional mode-amplitude bound, not a lower bound on an arbitrary detector projection, spectral gap, or RH. No new constants beyond mechanical calibration. The charge is an internal mode-space angular momentum, not necessarily total material angular momentum. Also exact for uncoupled K=1 (using the weaker 3/4 lower bound). The bound is valid for global/free only, not local because J changes.

For one modulated bond d=(Bq)_0, v=P_k^T B^T e0, local modal equation b'=-lambda a-(Q+Q²) v d, so J'=-(Q+Q²)d det(a,v). For Q(0)=V(0)=0, Q''(0)=-d0²/(2M), and smooth Taylor expansion yields
J(t)-J(0)=d0³ det(a0,v) t³/(12M)+O(t^4).
Nonzero d0 and determinant guarantee local symmetry breaking at order t³, independent of sign of initial b. This does not imply extensive transfer or ergodicity. At fixed identical q and reversed perpendicular p, local detector geometry also has Q'''(0)=-d0 d'_0/M, so a difference of opposite signs at cubic order whenever d0 d'_0 nonzero. No prime or zeta input.

## Executed physical-model checks

Local container Python SciPy DOP853, 36 trajectories, t=0..40, max step .05, tolerance pairs 1e-9/1e-11, N=16 M=2 w=1.3 E=.8. Three matched-energy profiles pure k=2, inverse-square modal magnitudes, same magnitudes with random orientations seed 145145; b=±sqrt(lambda) rotation(a). For each, global/local/free masks and both chirality signs. All assertions passed in executed /tmp/pa145.py. Sampled max relative H discrepancy 3.3306690738754696e-15; geometry work residual/E 2.4295446026095097e-16. Max global/free J drift 2.6645352591003757e-15. Global paired Q difference <=8.326672684688674e-16, free exactly zero; local fine max differences .0819908578031785 pure, .09653956961417914 power, .09312379405891935 random. Local mode-2 cubic coefficients 9.933686126281009e-05, .0003711483828724761, -3.939009988816251e-05 respectively. At t=.002 ratio of measured J change to predicted cubic term differs from 1 by at most .003046 (0.305%); both signs, all profiles, both tolerances. At t=.016 higher terms visible (random ratio .9727743..1.02627533), no claim of exact finite-time equality. Floor checked at every sampled time for global/free; smallest fine mode-2 margin .11929731020365714. Local J drift up to .007644686570831061 across fine cases; this is not normalized leakage. No fit. Q''' difference derived but not independently quantified in script. Numerical tolerance pair with same max step and one seed, selected preparations and material parameters, finite sample window, no lab or independent CI; ordinary mechanics, not a new fundamental law.

Executed reproduction (Python, OPENBLAS_NUM_THREADS=1):
```python
import numpy as np
from scipy.integrate import solve_ivp
N=16; M=2.; om=1.3; E=.8
j=np.arange(N); B=np.roll(np.eye(N),-1,axis=1)-np.eye(N); L=B.T@B
ks=np.arange(1,8); P=np.array([np.column_stack((np.cos(2*np.pi*k*j/N),np.sin(2*np.pi*k*j/N)))*np.sqrt(2/N) for k in ks]); lam=4*np.sin(np.pi*ks/N)**2
rot=np.array([[0.,-1.],[1.,0.]]); rng=np.random.default_rng(145145)
phase=rng.uniform(0,2*np.pi,len(ks)); v=P[1].T@B[0]; det=lambda a,b:a[...,0]*b[...,1]-a[...,1]*b[...,0]
t=np.unique(np.r_[0.,.002,.004,.008,.016,np.linspace(.02,40,2001)])
def prep(profile,sign):
    angles=np.full(7,.37) if profile!='random' else phase
    weights=np.eye(7)[1] if profile=='pure' else ks.astype(float)**-2
    a=weights[:,None]*np.c_[np.cos(angles),np.sin(angles)]
    b=sign*np.sqrt(lam)[:,None]*(a@rot.T)
    sc=np.sqrt(E/np.sum(lam*np.sum(a*a,axis=1)));a*=sc;b*=sc
    return np.einsum('kni,ki->n',P,a),np.einsum('kni,ki->n',P,b)
def run(kind,profile,sign,tol):
    q,p=prep(profile,sign); z=np.r_[q,p,0.,0.,0.]; m=np.ones(N) if kind=='global' else np.eye(N)[0] if kind=='local' else np.zeros(N)
    def rhs(t,z):
        q,p=z[:N],z[N:2*N];Q,V=z[-3:-1];d=B@q;F=-(1+2*Q)*np.dot(m,d*d)/2
        return np.r_[p,-B.T@((1+m*(Q+Q*Q))*d),V,-om*om*Q+F/M,F*V]
    sol=solve_ivp(rhs,[0,t[-1]],z,t_eval=t,method='DOP853',rtol=tol,atol=tol*.01,max_step=.05);assert sol.success
    q,p=sol.y[:N].T,sol.y[N:2*N].T; Q,V,W=sol.y[-3:];d=q@B.T
    H=(np.sum(p*p+(1+(Q+Q*Q)[:,None]*m)*d*d,axis=1)+M*(V*V+om*om*Q*Q))/2
    errH=np.max(abs(H-E))/E;errW=np.max(abs(M*(V*V+om*om*Q*Q)/2-W))/E
    a=np.einsum('tn,kni->tki',q,P);b=np.einsum('tn,kni->tki',p,P);J=det(a,b);r2=np.sum(a*a,axis=-1)
    drift=np.max(abs(J-J[0]));disc=E*E-.75*lam*J[0]**2
    floor=J[0]**2/(E+np.sqrt(disc))
    if kind!='local':assert drift<2e-9 and np.min(r2-floor)>-2e-9
    a0=a[0,1];d0=d[0,0];coef=d0**3*det(a0,v)/(12*M)
    if kind=='local':
        ratios=(J[1:5,1]-J[0,1])/(t[1:5]**3*coef)
        assert abs(ratios[0]-1)<.005 and abs(coef)>1e-9
    else:ratios=np.zeros(4)
    assert max(errH,errW)<2e-9
    print(kind,profile,sign,tol,'H,W',errH,errW,'Jdrift',drift,'floor margin mode2',min(r2[:,1]-floor[1]),'torque coef',coef,'ratios',ratios,flush=True)
    return Q,J,errH,errW
for tol in [1e-9,1e-11]:
    for profile in ['pure','power','random']:
        for kind in ['global','local','free']:
            a=run(kind,profile,1,tol);b=run(kind,profile,-1,tol)
            diff=np.max(abs(a[0]-b[0]));print('pair Qdiff',profile,kind,tol,diff,flush=True)
            if kind!='local':assert diff<2e-9
            else:assert diff>1e-6
```

Physical bench: ring with independently calibrated globally compliant support, prepare equal-energy opposite circulating standing-mode pairs; measure two orthogonal Fourier projections and their velocities plus support displacement and total work. Global support cannot discriminate chirality and nonzero J prevents simultaneous vanishing of the pair; one reciprocal local bond breaks charge at predicted cubic order. Compare inverse-square and random orientations and uncoupled control. Damping, fabrication asymmetry, transducer calibration, actual boundary continuum law unresolved. Not a logarithmic spectrum or critical-energy law.

RESUME HERE: manager may integrate the scoped chirality invariants and amplitude floor as a constraint on temporal sideband hypotheses. Next audit the manager's independently derived small-energy normal form, especially exact resonance denominators, conserved charges, and distinction between finite frequency estimates and actual long-time spectra. No routine user notification. No old project or schedule changes.
