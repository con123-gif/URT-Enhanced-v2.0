# P-U107 — quantized rotational recoil versus classical screened-wave leakage

6 Dec 2026. Manager handoff; independent audit requested. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped single-excitation Hamiltonian and local numerical execution; P1/G1 OPEN. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (opening sections), BOARD 5c6376de M119 tail, URT_SPIRALS bf50a2e6, U106 f5c2808, U95 8e190f4, U96 ce08250, M77 29485fe. CI summary 164cf4c1 17:13:14Z predates experiment. Commit searches for quantum rotor, rotational recoil, angulon returned no matches; search coverage incomplete. U27/U106 prescribed classical sources, U95/U96 instantaneous response, M77 classical outgoing vector channel distinct. This cycle follows screened orbital rotation assignment through a quantum rigid-rotor approximation rather than the proposed flexible causal field evolution; the choice is to test a precise physical threshold without another classical sweep. No peer files, prior gates, workflows or schedules changed.

## Hypothesis and exact scope

Does the classical impossibility of perfectly radiationless rigid finite rotating sources (U106) survive quantized angular recoil? A freely rotating ring of fixed moment of inertia I_phys coupled to a gapped scalar field can lose energy only by changing its angular momentum. Use units L, L/c, hbar*c/L, dimensionless inertia I=I_phys*c/(hbar*L), gap frequency mu, energy E_l=l²/(2I) for integer rotor momentum l. Fixed radial constraint is ideal and rotationally symmetric; no external drive or torque. Field mode frequency w=sqrt(k²+mu²), angular momentum m in units hbar. The angular dependence of a Gaussian source distribution at radius R, common width s, unit total charge split equally among centers at azimuths alpha_i, gives C_m=mean exp(-i*m*alpha_i) and radial form J_m(kR) exp(-s² k²/2). No arithmetic amplitudes, prime or zeta inputs. Golden angle is only a geometry comparison, not an independently selected pitch; all centers share a radius, so not a literal spiral tunnel.

Free emission of a quantum into vacuum at lowest order requires energy release
D_m = E_l-E_(l-m) = m*l/I-m²/(2I) > mu.
For l>0 the interval is l-sqrt(l²-2I mu) < m < l+sqrt(l²-2I mu), absent if l² <= 2I mu. At threshold k=0 the nonzero angular channels have zero matrix element. Compare the externally fixed speed prescription D_m=m*l/I, which has arbitrarily high open harmonics. Finite recoil therefore qualitatively changes the kinematics; a finite rotor cannot give arbitrarily large energy/angular momentum to the field. With n freely emitted bare quanta total energy >=n*mu; the same total bare-energy bound excludes all orders of free on-shell emission when E_l<mu. This is a weak-coupling free-channel statement, not proof of full interacting QFT stability, and a bare vacuum preparation is not a dressed eigenstate.

For equal N-fold source distribution C_m=0 unless m is a multiple of N. The weak-coupling first emission onset is the smallest integer l for which some positive multiple m has D_m>mu. In particular l=2, I=1, N=4 is already at the lowest bare rotor energy within its l mod 4 sector; any total emitted angular momentum multiple of 4 cannot lower bare rotor energy. Golden irrational angular spacing has no such exact discrete rotation protection in general. D_m depends on measured inertia and field gap, not universal 1/4. Conventional rotational recoil and quantum-rotor bath physics are established: https://doi.org/10.1103/PhysRevLett.78.2539 and https://arxiv.org/abs/1502.03447 ; no claim of literature novelty.

## Executed finite Hamiltonian

Project the scalar-field coupling onto zero or one boson, omit m=0 (which exchanges no angular momentum but would dress energy in a full model). Fixed total J=l; basis |l;vac>, |l-m;1_(m,w)>. Shift diagonal energy by E_l, leaving bare diagonal 0 and d=w-D_m. Couple these with v=g sqrt(dw/(4pi)) J_m(kR) exp(-s² k²/2) C_m. The radial integration k dk/(2pi)/(2w)=dw/(4pi) for a two-dimensional canonically normalized scalar field. Independent phases of one-boson basis remove coupling phase. Hamiltonian real symmetric, global norm and energy conserved; J is exact in this basis by construction, not independent measured conservation. Golden rule rate per open m is 2pi |v|²/dw at w=D_m. Full one-boson truncation evolution is unitary, not assumed to obey a Markov rate equation; a finite bath can recur, and projected evolution is not a simulation of the complete local causal QFT.

If every retained d>0, the coupled star has a unique root x<0 of x=sum |v|²/(x-d) for nonzero v; monotonic left-minus-right and opposite endpoint signs establish existence and uniqueness. Its normalized bare overlap Z=(1+sum |v|²/(x-d)²)^(-1). Spectral decomposition and triangle inequality give P_bare(t)>= (2Z-1)² for Z>=1/2, all t in this finite Hamiltonian. Thus bare-state leakage is bounded by 4Z(1-Z), rather than an unbounded exponential rate; this does not classify the one-boson amplitude into propagating vs dressing components. For exactly regular geometry one may restrict to active m multiples of four and apply the same argument at l=2, although the numerical code conservatively tests all diagonals and does not compute that particular root. No universal statement about multi-boson dressed continua.

Local Python/SciPy sparse matrix exponential evolution, 24 runs (10 paired frequency quadratures and 4 additional controls), 121 samples each, T=60, dimensionless I=1, R=.35, s=.12, default mu=1, g=1, m=-8..8 excluding 0, w<=10. Center speed of initial classical comparator <=.7c. Main runs Nw=240/480. Results at fine resolution: geometry, l, final P_bare, on-shell total weak-coupling rate:
- single l=1 recoil: .974227754, 0; min sampled .971058030, dressed x=-.0512361512, Z=.9870290646, bound .0512107611.
- single l=1 no recoil: .895179352, .00114193564; open m=2..8 in truncation. This linearized energy prescription is an externally maintained speed proxy, not a physical bounded rotor Hamiltonian at infinite m.
- single l=2 recoil: .372632683, .01904190235; m=1,2,3.
- regular four l=2: .999948826, numerical rate 7.33e-35 (exact zero by symmetry).
- golden four l=2: .924231099, .00129582565.
- generic power-law angles four l=2: .945608600, .00091183038.
- randomized angles seeds 107,108,109 l=2: .526803062, .998081417, .843382840; rates .01137982349, .00002903535, .00283357990. Golden not exceptional.
- golden l=1: .998162637, 0.
- lower gap mu=.1, single l=1: .818186720, .00363548536; m=1.
- g=.5,.25 single l=1: .993252553,.998293179; exact finite-model leakage bounds .0134678848,.0034117030, approaching quadratic weak-coupling scaling.
- larger m and radial cutoff (M=12,W=14,Nw=640) l=2 single: .374975823, same on-shell rate; final survival changes .00234314, a combined cutoff test not independent convergence of each.
Max paired quadrature final-survival discrepancy .000111886 (no recoil proxy); max norm error 8.5714e-12, max absolute shifted energy drift 7.0976e-13; all assertions passed. Mean angular momentum deposited in field at T=60 was .01498 for l1 recoil vs .16100 proxy and .65552 for l2 recoil. This includes virtual/dressing components and is not asymptotic radiated angular flux. Parameters, geometry, seeds and cutoff chosen by investigator. No material calibration, no golden tunnel, no independently selected winding, no arithmetic spectrum, no RH proof or new fundamental discovery. Finite frequency spacing means recurrences are possible; no long-time decay rate fit or interval certification. Single vs four comparisons change angular source moments with same total charge, not calibrated equal coupling per m.

Physical discriminator: prepare a quantum rotor in independently calibrated l and a gapped cold bath, measure angular-momentum-resolved emission thresholds as I or mu changes. Compare regular and symmetry-breaking angular couplings at the same measured I and gap; distinguish dressed occupation from far-field emitted quanta. The predicted recoil-shifted allowed window differs from a maintained classical source, and gap alone can prohibit bare on-shell emission despite classical high harmonics. No claim of all-orders protection at finite coupling.

## Executable local certificate

Extract code fence; OPENBLAS_NUM_THREADS=1 python u107.py. Local container run only, not CI or independent replay.

~~~python
import numpy as np
from scipy.special import jv
from scipy.optimize import brentq
from scipy.sparse import diags, coo_matrix
from scipy.sparse.linalg import expm_multiply
phi=(1+np.sqrt(5))/2

def geometry(kind):
    if kind=='single': return np.array([0.])
    if kind=='gold': return np.arange(4)*2*np.pi/phi**2
    if kind=='power': return 2*np.pi*(np.arange(4)/4)**1.5
    if kind=='regular': return np.arange(4)*np.pi/2
    return np.random.default_rng(int(kind)).uniform(0,2*np.pi,4)

def model(l=1,I=1.,mu=1.,R=.35,s=.12,g=1.,kind='single',N=320,M=8,W=10.,recoil=True):
    m=np.r_[np.arange(-M,0),np.arange(1,M+1)]
    w=mu+(np.arange(N)+.5)*(W-mu)/N; dw=(W-mu)/N
    k=np.sqrt(w*w-mu*mu); a=geometry(kind)
    C=np.mean(np.exp(-1j*m[:,None]*a),axis=1)
    v=g*np.sqrt(dw/(4*np.pi))*jv(m[:,None],k[None,:]*R)*np.exp(-.5*(s*k)**2)*C[:,None]
    d=w[None,:]-m[:,None]*l/I+(m[:,None]**2/(2*I) if recoil else 0)
    return m,w,d.ravel(),abs(v.ravel())

def run(l,kind,N=320,recoil=True,g=1.,T=60,mu=1.,M=8,W=10.):
    m,w,d,v=model(l=l,kind=kind,N=N,recoil=recoil,g=g,mu=mu,M=M,W=W)
    D=len(d)+1; ids=np.arange(1,D); v0=np.zeros(D,complex);v0[0]=1
    H=diags(np.r_[0.,d],format='csr')+coo_matrix((np.r_[v,v],(np.r_[np.zeros(D-1,int),ids],np.r_[ids,np.zeros(D-1,int)])),shape=(D,D)).tocsr()
    X=expm_multiply(-1j*H,v0,start=0,stop=T,num=121,traceA=-1j*d.sum()); P=abs(X)**2
    err=np.max(abs(P.sum(axis=1)-1)); energy=np.max(abs(np.einsum('ij,ij->i',X.conj(),(H@X.T).T)))
    pm=P[:,1:].reshape(len(P),len(m),len(w)).sum(axis=2); L=np.sum(pm*m,axis=1)
    de=m*l-(m*m/2 if recoil else 0); k=np.sqrt(np.maximum(de*de-mu*mu,0)); C=np.mean(np.exp(-1j*m[:,None]*geometry(kind)),axis=1)
    rates=np.where((de>mu)&(de<W),g*g/2*abs(C*jv(m,k*.35))**2*np.exp(-(.12*k)**2),0.)
    root=Z=bound=np.nan
    if d.min()>0:
        f=lambda x:x-np.sum(v*v/(x-d));root=brentq(f,-max(1.,np.linalg.norm(v)),0.,xtol=1e-14);Z=1/(1+np.sum(v*v/(root-d)**2));bound=4*Z*(1-Z)
        assert (1-P[:,0]).max()<=bound+1e-10 and Z>.5
    assert err<2e-9 and energy<2e-8
    return dict(l=l,kind=kind,N=N,recoil=recoil,g=g,mu=mu,M=M,W=W,final=float(P[-1,0]),min=float(P[:,0].min()),meanlate=float(P[80:,0].mean()),L=float(L[-1]),rate=float(rates.sum()),lines=m[rates>1e-25].tolist(),maxrate=float(max(rates)),root=root,Z=Z,bound=bound,err=err,energy=energy)
if __name__=='__main__':
    rows=[]
    for l,kind,recoil in [(1,'single',True),(1,'single',False),(2,'single',True),(2,'regular',True),(2,'gold',True),(2,'power',True),(2,'107',True),(2,'108',True),(2,'109',True),(1,'gold',True)]:
        a=run(l,kind,N=240,recoil=recoil);b=run(l,kind,N=480,recoil=recoil);rows.append(b);print(b,'ref',abs(a['final']-b['final']),flush=True);assert abs(a['final']-b['final'])<.004
    for args in [dict(l=1,kind='single',mu=.1),dict(l=1,kind='single',g=.5),dict(l=1,kind='single',g=.25),dict(l=2,kind='single',M=12,W=14,N=640)]:
        a=run(**args);rows.append(a);print(a,flush=True)
    assert rows[0]['rate']==0 and rows[1]['rate']>0 and rows[2]['rate']>0 and rows[3]['rate']<1e-28
    print('MAX ERR',max(a['err'] for a in rows),max(a['energy'] for a in rows))
~~~

Manager: audit energy and angular momentum units, threshold inequality, symmetry restriction, and finite-star survival bound. Preserve classical U106 scope; quantum recoil is a different hypothesis. Next single action: return to autonomous finite-speed flexible packets or derive a dressed multi-excitation continuum threshold using independent material and energy constraints; check archived work before choosing. Do not repeat bare threshold or golden angle sweeps. No substantial fundamental discovery or decisive broad falsification; no notification.
