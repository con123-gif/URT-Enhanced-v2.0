# PCT74 — energy-resolved stable pair versus transient collision occupancy
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped exact spectral identities); numerical evidence for thresholds and collisions. P1/G1 OPEN. Manager handoff; no routine notification.

Preflight: AGENTS, RESEARCH_STATE and RESEARCH_LOG heads, RESEARCH_PROTOCOL and CONTINUITY_PROTOCOL heads, latest orchestrator PASS 47416764835 (not this experiment), BOARD M74 tail and PCT73 commit 45784db8 reviewed. M74 assigns this lane actual collision observable. Commit search Hubbard, bound pair, spectral projection, PCT74: no matching microscopic lattice report found, but complete auxiliary archives not retrieved. No Cathedral modifications. Standard physics baseline checked: Valiente & Petrosyan (2008) https://doi.org/10.1088/0953-4075/41/16/161002 and Winkler et al. https://arxiv.org/abs/cond-mat/0608721; dimensional threshold known, NOT novel.

Hypothesis: local conservative microscopic interactions could generate a stable composite above a material-independent energy threshold, rather than merely transient multiply occupied sites. Independently specified two identical bosons, infinite translation-invariant lattice, attractive on-site interaction -g J0, total quasimomentum zero. Relative Hamiltonian H=H0-g|0><0| (units J0, time hbar/J0, length lattice spacing); subtract free band bottom so H0 dispersion h(q)=4 sum_(i,m) w_im(1-cos(m q_i)). Real reciprocal hopping; fixed number and time-independent total energy. Controls: 1D, 2D, 3D, anisotropic nearest hops, positive truncated inverse-square axial hopping and seeded random positive axial strengths; all 3D controls have sum w=3. No primes, logarithmic frequencies, zeta weights or target half threshold. g and model selected by investigator.

Exact energy-resolved observable: a bound pair at E=-delta<0 obeys 1/g=G(delta)=average 1/(h+delta). Its normalized momentum wavefunction is (h+delta)^(-1)/sqrt(G2), G2=average (h+delta)^(-2). Bound-state contact probability Z=G²/G2. For symmetric initial separation +/-r, bound weight is 2 G_r²/G2, G_r=average cos(r q_x)/(h+delta). Rank-one perturbation and strict monotonicity give at most one below-band pole; g_c=1/G(0) when integral finite; g_c=0 if divergent. For positive nearest hopping, h~sum c_i q_i² near unique minimum, c_i=2 sum_m w_im m². Thus G(0) diverges in d<=2, converges in d=3. In d=3 with nondegenerate quadratic minimum, G(0)-G(delta) ~ A sqrt(delta), A=1/(4pi sqrt(prod c_i)); rescale q by sqrt(c_i), integrate delta/(p²(p²+delta)) in R³; away from minimum contribution O(delta). Likewise G2 ~ A/(2 sqrt(delta)) directly by rescaling integral, so gap ~ ((g-g_c)/(A g_c²))² and Z~2 sqrt(delta)/(A g_c²). No square-root or critical-line coordinate encoded. This is a known density-of-states mechanism, not an arithmetic spectral result. Threshold changes with hopping geometry despite equal total hopping strengths. At fixed g, varying total momentum also changes effective hopping (not tested).

Exact collision distinction: for the time-independent self-adjoint H, its bound spectral projector commutes with evolution. For an initial state in the continuous spectral subspace the probability of a stable dimer is zero forever, even when site-resolved double occupation is nonzero during a collision. Incoming scattering state prepared asymptotically cannot undergo capture in this strictly two-body closed model without a time-dependent interaction or extra energy/momentum-carrying channel. A localized Fock preparation may have initial bound overlap, which is conserved, not newly formed. This statement concerns bound spectral weight at fixed momentum and model, not arbitrary interacting many-body scattering. Compare site occupation to energy-resolved dimer spectroscopy (spectral projection idealization); use identical incoming packet, remove its initial bound component, and track overlap and contact independently. In 1D g>0 exact gap sqrt(g²+16)-4, inverse localization length asinh(g/4). Periodized exponential exactly solves finite ring with modified g by exponentially small correction; at L>=256 and g>=2 correction below double precision, not an exact finite-L equality. Off-hopping control g=0 holds packet fixed; g=0 propagating free control has no bound state. Finite ring evolution uses unshifted dispersion, irrelevant constant energy shift.

Executed local Python/SciPy Gauss-Legendre quadrature splitting positive Brillouin cube by largest component (q=(r,ru,rv), Jacobian r² removes edge singularity); two resolutions 80,160 per dimension for four 3D dispersions, 1D/2D order 100; six positive binding gaps and edge (3D only). Evaluated G, G2, contact residue, separation 4 and 12 bound weights. Nine sparse matrix exponential collision evolutions, L=256 and 512, 401/801 observation times over time 20; incoming symmetric Gaussian packets centered +/-16 with width 3, opposite phases, no artificial drive. Sampling refinement, not independent integrator timestep refinement. All final assertions executed and passed. Initial JS attempt failed to parse unary exponentiation, no experiment from it; Python initial quadrature orders 40/80 failed 2e-4 refinement threshold (nearest .00297011256), increased to 80/160 without relaxing tolerance.

Receipts: gap values [0,.001,.004,.016,.1,1,4]. Three-dimensional critical couplings (g/J0 convention g dimensionless): nearest 7.913552045387983, anisotropic 6.709550455556845, truncated power2 10.05455771410913, random axes 7.691878858770093. Max relative refinement for G/G2 2.423409801392962e-5. At delta=.001, ratio of measured edge decrement to A sqrt(delta) [1.0033554250,1.0029436127,1.0471372770,1.0032906922]; ratio of residue to leading formula with g(delta) in denominator [.9933957782,.9942621469,.9139944539,.9935299664]. 1D analytic g comparison relative 1.374674781662846e-10. 1D g at positive gaps [.0894483091,.1789301540,.3581284686,.9000000000,3.,6.9282032303]; 2D [2.2711657536,2.5968472740,3.0328775663,3.9101411073,6.3244086979,10.4160327621]. Random axis strengths [1.2446629621423841,1.1431909063161367,.6121461315414791]. Power2 weights [144/205,36/205,16/205,9/205] on each axis.
Raw quadrature rows [G,G2,G4,G12], in gap order (edge has only G evaluated):
nearest [[0.12636550492933193,0,0,0],[0.12547281641775598,0.4478090197366445,0.009292756995272898,0.0025411112910139733],[0.12457438081675565,0.2252992539816149,0.008512884679499125,0.0019440827511522406],[0.12276161727201435,0.11391756114456465,0.007145096495306859,0.001138155772429615],[0.11722063925860145,0.04668073894584027,0.004233583935930494,0.00022937407643269274],[0.09693633160800419,0.014546380539695068,0.000679966118484568,8.248562656426534e-07],[0.07046574405635862,0.005819215882457606,6.153589445325265e-05,4.749364517877223e-10]]
anisotropic [[0.1490412817704949,0,0,0],[0.14769221752981931,0.6764336635676133,0.006313020331169046,0.0014663659984986664],[0.1463358600873081,0.339922771546359,0.005282787850681769,0.0008578122621536372],[0.14360501653296814,0.17131632496098936,0.0037016983913632463,0.0002941071792495566],[0.13533359665341185,0.06906668347619643,0.0012882770428215605,1.2256861510583088e-05],[0.10674376165284041,0.01937673439376039,4.007026010476893e-05,3.4606503742926706e-10],[0.07394727249757828,0.006737898781059913,8.673699355200936e-07,4.003792789819763e-15]]
power2 [[0.09945738325185034,0,0,0],[0.09925957435122505,0.1033400465386586,0.004832863413667201,0.0010244563220674775],[0.09904409298020869,0.05606150141300945,0.004655877569401939,0.0008752871759376888],[0.09856101165632533,0.03233366193292413,0.0043241861583345675,0.0006393299198927628],[0.09671433957269028,0.01774921713789715,0.0034852314829581393,0.00025140655825685136],[0.08620034862591718,0.009238487428921848,0.0017228916826591517,1.1368879090621312e-05],[0.06657451134028726,0.0048230360498137115,0.0007024952272985558,3.9144602408708775e-07]]
random_axes [[0.1300072476908323,0,0,0],[0.1290508046593488,0.4797570416317785,0.011357340105066194,0.0031271170247493805],[0.1280883518620769,0.2413312950033602,0.010509204671305285,0.002460344519139492],[0.1261470100878819,0.12196875453520635,0.008999519565792017,0.0015232735827781993],[0.12022026624717064,0.04987235210825554,0.005661328722786968,0.00036266675242382495],[0.09869152191673591,0.01531767490396865,0.0011102692032697644,2.289211448178074e-06],[0.07113936522732572,0.005988394519453011,0.00012312778866103695,2.4984600918358693e-09]]

Collision receipts: g=0 max contact .2614943410, g=2 projected .2011483536, g=6 projected .0647757638 (both time sample counts same reported maxima), 512-site g=2 .20114835364166142. Unprojected g=2 initial dimer weight 1.9327937302712e-9, drift 2.1535026862e-19, contact .2011572278; projected g=2 P0 3.60346702698e-39, maximum drift 1.28080901465e-29 (512); projected g=6 P0 3.89955088275e-43, drift 3.17838626134e-31. Off-hopping contact 1.66751036294e-13. Overall norm drift <=3.331e-14, energy drift <=9.326e-14, bound eigenvector residual <=3.141e-16. The finite ring experiment distinguishes transient collision contact from permanent dimer spectral weight, not an actual outgoing asymptotic measurement.

Limitations: investigator-selected model; bound component subtraction is ideal energy-selective preparation, not spontaneous preparation. Independent laboratory and CI validation absent; quadrature convergence numerical, not interval bound; tiny separation-12 weights not separately refinement-certified; finite truncated power-law and random axis weights preserve translation, not disorder. Time-domain test only in 1D. No thermodynamic equilibrium inference or universal RH threshold. No emergent logarithmic arithmetic spectrum. Negative result scoped and underlying two-body result known; no substantial fundamental discovery or decisive falsification of broad RH-as-physics.

Next: if continuing collision route, test a genuinely energy-conserving third-particle-assisted conversion into independently calibrated outgoing dimer channel, rather than another local occupation sweep. Compare to integrable or disconnected spectator control and distinguish rearrangement from true capture. Manager should treat PCT73 local suppression and PCT74 spectral-projector obstruction separately.

Exact local reproduction: Python, NumPy, SciPy. OPENBLAS_NUM_THREADS=1 python pct74.py.
~~~python
import numpy as np, json
from scipy.special import roots_legendre
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
GAPS=np.array([0,.001,.004,.016,.1,1,4.])
def integral(w,n,gaps):
    d=len(w); x,v=roots_legendre(n); r=(x+1)*np.pi/2; rw=v*np.pi/2; u=(x+1)/2; uw=v/2
    def h(i,q):return sum(8*a*np.sin((j+1)*q/2)**2 for j,a in enumerate(w[i]))
    out=np.zeros((len(gaps),4))
    for axis in range(d):
        others=[i for i in range(d) if i!=axis]
        for R,W in zip(r,rw):
            qs=[None]*d;qs[axis]=R;weight=W*R**(d-1)/np.pi**d
            if d==2:qs[others[0]]=R*u;weight=weight*uw
            if d==3:qs[others[0]]=R*u[:,None];qs[others[1]]=R*u[None,:];weight=weight*uw[:,None]*uw[None,:]
            den=sum(h(i,q) for i,q in enumerate(qs));c4=np.cos(4*qs[0]);c12=np.cos(12*qs[0])
            for j,gap in enumerate(gaps):
                f=weight/(den+gap);out[j,0]+=np.sum(f)
                if gap:out[j,1:]+= [np.sum(f/(den+gap)),np.sum(f*c4),np.sum(f*c12)]
    return out
def collision(L,g,project,off=False,nt=401):
    x=np.arange(L);x=np.where(x>L//2,x-L,x);a=np.exp(-.5*((x-16)/3)**2);b=np.exp(-.5*((x+16)/3)**2);psi=a*np.exp(-1j*x)+b*np.exp(1j*x);psi/=np.linalg.norm(psi)
    if g:
        kap=np.arcsinh(g/4);bound=np.exp(-kap*np.abs(x))+np.exp(-kap*(L-np.abs(x)));bound/=np.linalg.norm(bound)
    else:bound=np.zeros(L)
    p=np.vdot(bound,psi);before=abs(p)**2
    if project:psi-=p*bound;psi/=np.linalg.norm(psi)
    hop=0 if off else -2.;H=diags([np.full(L-1,hop),np.r_[-g,np.zeros(L-1)],np.full(L-1,hop)],[-1,0,1],format='lil');H[0,-1]=H[-1,0]=hop;H=H.tocsr()
    eigerr=np.linalg.norm(H@bound+np.sqrt(g*g+16)*bound) if g else 0.
    states=expm_multiply(-1j*H,psi,start=0,stop=20,num=nt,endpoint=True)
    N=np.sum(abs(states)**2,axis=1);E=np.einsum('ij,ij->i',states.conj(),(H@states.T).T).real;P=abs(states@bound)**2;C=abs(states[:,0])**2
    return dict(L=L,g=g,project=project,off=off,nt=nt,before=before,P0=P[0],Pdrift=np.max(abs(P-P[0])),Ndrift=np.max(abs(N-1)),Edrift=np.max(abs(E-E[0])),maxcontact=max(C),eigerr=eigerr)
def experiment():
    rng=np.random.default_rng(741204);raw=rng.uniform(.35,1.65,3);raw*=3/raw.sum();w=1/np.arange(1,5,dtype=float)**2;w/=w.sum();models={'nearest':[[1]]*3,'anisotropic':[[.25],[1],[1.75]],'power2':[w.tolist()]*3,'random_axes':[[x] for x in raw]};rows={}
    for name,w in models.items():
        a=integral(w,80,GAPS);b=integral(w,160,GAPS);c=[2*sum(v*(i+1)**2 for i,v in enumerate(z)) for z in w];A=1/(4*np.pi*np.sqrt(np.prod(c)));g=1/b[:,0];Z=b[1:,0]**2/b[1:,1];P4=2*b[1:,2]**2/b[1:,1];P12=2*b[1:,3]**2/b[1:,1];ref=max(np.max(abs(a[:,0]-b[:,0])/b[:,0]),np.max(abs(a[1:,1]-b[1:,1])/b[1:,1]));near=(b[0,0]-b[1,0])/np.sqrt(GAPS[1])/A;nearZ=Z[0]/(2*np.sqrt(GAPS[1])/(A*g[1]**2));rows[name]=dict(w=w,c=c,A=A,g=g.tolist(),Z=Z.tolist(),P4=P4.tolist(),P12=P12.tolist(),ref=ref,near=near,nearZ=nearZ,raw=b.tolist());print(name,ref,near,nearZ,file=__import__("sys").stderr);assert ref<2e-4 and abs(near-1)<.2 and abs(nearZ-1)<.2
    lower={str(d):(1/integral([[1]]*d,100,GAPS[1:])[:,0]).tolist() for d in [1,2]};oneerr=max(abs(np.array(lower['1'])-np.sqrt(GAPS[1:]*(GAPS[1:]+8)))/lower['1']);assert oneerr<1e-6
    cols=[collision(256,g,g!=0,nt=n) for g in [0,2,6] for n in [401,801]]+[collision(512,2,True,nt=801),collision(256,2,False,nt=801),collision(256,0,False,True,801)]
    for z in cols:
        assert z['Pdrift']<1e-10 and z['Ndrift']<1e-10 and z['Edrift']<1e-9 and z['eigerr']<1e-10
        if z['project']:assert z['P0']<1e-24 and z['maxcontact']>.001
    assert abs(cols[3]['maxcontact']-cols[6]['maxcontact'])<1e-9
    return dict(gaps=GAPS.tolist(),rows=rows,lower=lower,oneerr=oneerr,collisions=cols)
if __name__=='__main__':print(json.dumps(experiment(),indent=2))
~~~
