# PS15 — 2026-12-02: independent complex pole and equal-energy ringdown in a nonarithmetic waveguide

Status: OPEN for continuum-certified pole and physical identification; executed finite numerical model, no laboratory or CI run. Independent manager audit requested. Preflight AGENTS.md, CONTINUITY_PROTOCOL.md, BOARD.md (2445f8e96324b9986f550cc2f02538c27bae54c6), PS9, PS12 (346971b26002852e8fc4cff66c03f8c9f11b91bb), PS13 (654c8930d628bdcdd24607b098d654d5f2e691e8), PS14 (2a4ccf26f2e2954baed9044aa19ed406afbe13d7). Latest board requests PS14 follow-up complex pole and pulse. Old Cathedral gates/queues/workflows, schedules and prior notes untouched. Full older conversations not reread; recovered statements and lane files suffice. No prime/zeta inputs anywhere in the numerical pulse or pole. Power-law/random controls from PS6–8 and PS12 preserved; new control is actual same-curvature modular PDE. No new random ensemble.

## Model, analytic continuation, and physical prediction

Use the even Neumann triangle of the Hecke quotient, x in [0,w/2], sqrt(1-x^2)<=y<=Y=wH, w=2cos(pi/q). q=7 is nonarithmetic, q=3 modular; equal curvature -1/ell^2 and normalized cusp circumference ell/H but different total areas/cone angles. Physical scalar wave has positive conserved energy, t=c_wave t_phys/ell and omega_phys=c_wave omega/ell. Spatial spectral parameter omega^2=k^2+1/4. Exterior constant solution with exp(+i omega t) convention is sqrt(y/Y)[exp(ik log(y/Y))+R exp(-ik log(y/Y))]. Retain J higher evanescent modes, each exact exterior derivative at Y is d_n=(1/2+z K'_(ik)(z)/K_(ik)(z))/Y, z=2pi n H. For complex k near 4.67+0.025i calculate Bessel logarithmic derivative by the ratio of the integrals of exp[-z(cosh t-1)]cos(kt) times -cosh(t) and 1; 128-point Gauss Legendre on [0,5]. The factor exp(z) cancels. Integral holomorphic in k; numerical quadrature/truncation not interval-certified. Exterior constant outgoing branch continued from real positive k; stable resonance convention Im omega>0, NOT an exponentially growing physical mode.

Independent discretization from PS14: straight P1 triangles on an algebraically mapped structured grid (N horizontal, 2N vertical); three-point mass quadrature, exact triangle stiffness; top trace represented by nodal cosine interpolants with exact cosine-mode boundary form. Not exact continuum curved boundary or exact DtN for interpolated trace. Modal diagonal subtraction from K-(k^2+1/4)M gives complex C(k); constant diagonal subtract c/2, higher modes c(1/2+zK'/K)/2, c=(w/2)/Y. Eliminate all except constant trace, D=C00-b^T Cint^-1 b. R=2ikc/(D+ikc)-1. Analytically continue this expression without conjugating complex k. Solve D/c+ik=0 by a two-real-variable root search initialized at PS14 approximate peak. At a simple pole k_p, residue in k is 2ik_p/[d(D/c+ik)/dk at k_p]; residue in omega is k_p/omega_p times that value. No claim of uniqueness or exclusion of other poles. A nonzero numerical derivative supports a simple pole in this discretization; no rigorous root enclosure. Physical amplitude ringdown rate predicted from pole is Im(omega_p)c_wave/ell, energy ringdown rate twice that, distinct from spectral threshold omega=1/2. Real-axis flux |R|=1 from real Schur D; no absorption. This validates conventional resonant energy storage even on nonarithmetic quotient, not zeta-zero emergence.

Finite-band pulse: omega sampled on [Re omega_p-.5, Re omega_p+.5) at 513 equispaced nodes. Spectral amplitude exp(-x^2/(2*.12^2)) times smooth compact bump exp(1-1/(1-(x/.5)^2)); normalize sum omega*k*|A|^2 d_omega=1 for equal incident flux energy up to common normalization factors. Both geometries share c=1/(2H). Outgoing analytic envelope is discrete Fourier integral sum A R exp(i x t) d_omega/(2pi). Pole-only model replaces R by Res_omega/(omega-omega_p). Same input and reference height for q=3 and 7. The smooth band taper vanishes below threshold and at edges. Hence this is finite-band complex pulse synthesis, not a strictly causal compact-time excitation, nor proof of asymptotic exponential decay of arbitrary wave packets. The actual stable propagator has threshold branch points at omega=+-1/2 (k=sqrt(omega^2-1/4)); these may dominate ultimate time-domain tails. The time-domain squared-envelope ratio is not an energy-flux ratio in a dispersive guide; integrated spectral flux is normalized separately. Control signals are very small in late windows so ratios should not be read as calibrated experimental dynamic range.

## Executed local receipts (Python, NumPy/SciPy, OPENBLAS_NUM_THREADS=1)

All computations in script below executed successfully, exit 0. Pole N | Re k | Im k | Re omega | Im omega:
24 | 4.681629011743 | .023753993359 | 4.708252737512 | .023619671809
36 | 4.675234964346 | .024233421633 | 4.701894866027 | .024096017319
52 | 4.672164314150 | .024497583180 | 4.698841621438 | .024358500060
72 | 4.670645346063 | .024640454106 | 4.697331271023 | .024500469661
N=72 residue omega .047503843131-.020410520787i. Maximum root residual |D/c+ik| 2.296e-9. At N52 change J4 to J8: pole shift about 6.8e-11 in k; changing H1.25 to H1.5 with same N52 gives k=4.671330621283+.024628696363i; mesh/height errors remain. Residue changes phase with reference height as expected (not explicitly analytically corrected here). Independent P1 peak/pole agrees approximately with PS14 Q1 stored-intensity feature. N52 pole residue .047156036732-.020418331022i; lifetime amplitude 1/.0243585 ~41.05 ell/c_wave. N72 rate predicts ~40.82 ell/c_wave. No claim of exact continuum rate. Refined pole positions shift, so cite precision only as numerical receipts.

Pulse q3 and q7 each 513 real-frequency PDE solves at N52 (plus pole solves above). Max unit-modulus deviation 4.44e-16. Incident, q7, q3 integrated spectral flux norms .9999999999999998, .9999999999999998, 1.0. Peak envelope magnitudes incident .02138296558, q7 .01283522514, q3 .02136008576. Window t | q7/q3 summed squared envelope | pole-only relative RMS error | fitted log-amplitude slope:
40..80 | 1.67508e9 | 4.56040e-5 | -.02435711121
80..120 | 1.59211e11 | 2.75281e-6 | -.02435845051
120..160 | 8.50316e11 | 1.19011e-6 | -.02435847880
160..200 | 2.29965e12 | 7.26655e-7 | -.02435848779
Expected slope -.02435850006. Pole predicts finite-band wavepacket tail without fitting the rate from pulse. Slope fit only validates independently predicted rate. Same-energy q3 pulse does not show comparable delayed envelope within tested band, but no global claim about q3 resonances. Quadrature window period ~3223 dimensionless units, much larger than measured range; no sampling/cutoff convergence for pulse beyond that check. No claimed asymptotic threshold-tail measurement. Very large q7/q3 ratio reflects near-zero control, not a power gain. No zeta input, no RH proof or new fundamental physical law. Distinctive nonarithmetic trapping is ordinary wave dynamics; local threshold and conservation fail to determine resonance lifetimes. This reinforces scoped previous obstruction; no routine notification.

Physical discriminator: build lossless scalar analogue of q7 and q3 reflection triangles with same ell,c_wave,H, launch equal calibrated incoming frequency packets with physical center 4.699 c_wave/ell and bandwidth ~.12 c_wave/ell. Measure coherent outgoing field over t=40..120 ell/c_wave, incident/reflected spectral flux and internal stored intensity separately. Predict delayed q7 oscillations with amplitude rate ~.0245 c_wave/ell, unlike prompt q3 in this band. Need boundary curvature, low losses much smaller than intrinsic escape rate, and sufficiently wide dynamic range. To measure ultimate threshold tail use a distinct broadband causal excitation including threshold and branch analysis.

## Reproduction code (executed locally)

~~~python
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.special import roots_legendre
from scipy.optimize import root

def mesh(q,N,H=1.5,J=8):
    lam=2*np.cos(np.pi/q); Y=lam*H; nx=N; ny=2*N
    x=np.linspace(0,lam/2,nx+1); y0=np.sqrt(1-x*x)
    y=y0[None,:]+np.linspace(0,1,ny+1)[:,None]*(Y-y0)[None,:]
    pts=np.c_[np.tile(x,ny+1),y.ravel()]
    a=(np.arange(ny)[:,None]*(nx+1)+np.arange(nx)).ravel()
    tri=np.r_[np.c_[a,a+1,a+nx+2],np.c_[a,a+nx+2,a+nx+1]]
    P=pts[tri]; jac=np.stack((P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=-1)
    area=np.linalg.det(jac)/2
    grad=np.einsum('ij,tjk->tik',np.array([[-1,-1],[1,0],[0,1]]),np.linalg.inv(jac))
    K=area[:,None,None]*np.einsum('tik,tjk->tij',grad,grad)
    b=np.array([[2/3,1/6,1/6],[1/6,2/3,1/6],[1/6,1/6,2/3]])
    yy=P[:,:,1]@b.T
    M=area[:,None,None]/3*np.einsum('ai,ta,aj->tij',b,yy**-2,b)
    rows=np.repeat(tri,3,axis=1).ravel(); cols=np.tile(tri,(1,3)).ravel(); n=len(pts)
    def mat(v):return coo_matrix((v.ravel(),(rows,cols)),shape=(n,n)).tocsc()
    K,M=mat(K),mat(M)
    ni=n-nx-1; a=lam/2; c=a/Y; V=np.cos(np.pi*np.arange(nx+1)[:,None]*np.arange(1,J+1)[None,:]/nx)
    V=np.c_[V,np.ones(nx+1)]
    T=coo_matrix((np.r_[np.ones(ni),V.ravel()],(np.r_[np.arange(ni),np.repeat(np.arange(ni,n),J+1)],np.r_[np.arange(ni),np.tile(np.arange(ni,ni+J+1),nx+1)])),shape=(n,ni+J+1)).tocsc()
    K=(T.T@K@T).tocsc(); M=(T.T@M@T).tocsc()
    from scipy.sparse import diags
    u,wt=roots_legendre(128); t=(u+1)*2.5; wt=wt*2.5; ch=np.cosh(t)
    z=2*np.pi*np.arange(1,J+1)*H; F=np.exp(-z[:,None]*(ch-1))*wt; F1=F*ch
    def solve(k):
        cc=np.cos(k*t); d=.5-z*(F1@cc)/(F@cc)
        diag=np.r_[np.zeros(ni),c/2*d,c/2]
        C=K-(.25+k*k)*M-diags(diag,format='csc')
        b=C[:-1,-1].toarray().ravel(); v=spsolve(C[:-1,:-1],-b); D=C[-1,-1]+b@v
        den=D+1j*k*c
        R=2j*k*c/den-1
        res=np.linalg.norm(C[:-1,:-1]@v+b)/(1+np.linalg.norm(b))
        return R,den/c,res
    return solve

def pole(solve):
    def fun(x):
        d=solve(x[0]+1j*x[1])[1]; return [d.real,d.imag]
    sol=root(fun,[4.68,.025],tol=1e-9); k=complex(*sol.x); assert np.linalg.norm(fun(sol.x))<1e-7
    om=np.sqrt(k*k+.25); h=1e-5
    dd=(solve(k+h)[1]-solve(k-h)[1])/(2*h)
    res_k=2j*k/dd; res_om=res_k*k/om
    return k,om,res_om,np.linalg.norm(fun(sol.x))

def main():
    for N in (24,36,52,72):
        s=mesh(7,N,1.25,4); print('pole',N,pole(s),flush=True)
    for H,J in [(1.25,8),(1.5,4)]:
        print('control H,J',H,J,pole(mesh(7,52,H,J)),flush=True)
    s7=mesh(7,52,1.25,4); s3=mesh(3,52,1.25,4); kp,op,rp,_=pole(s7)
    x=np.linspace(-.5,.5,513,endpoint=False); dw=x[1]-x[0]; omega=op.real+x
    taper=np.zeros_like(x); mask=abs(x)<.5; taper[mask]=np.exp(1-1/(1-(x[mask]/.5)**2))
    A=np.exp(-.5*(x/.12)**2)*taper
    k=np.sqrt(omega**2-.25)
    R7=np.array([s7(z)[0] for z in k]); R3=np.array([s3(z)[0] for z in k]); print('flux error',max(np.max(abs(abs(R7)-1)),np.max(abs(abs(R3)-1))),flush=True)
    A/=np.sqrt(np.sum(omega*k*abs(A)**2)*dw)
    ts=np.arange(-100,301,1.); F=np.exp(1j*ts[:,None]*x[None,:])*dw/(2*np.pi)
    inp=F@A; y7=F@(A*R7); y3=F@(A*R3); ypole=F@(A*rp/(omega-op))
    for lo,hi in [(40,80),(80,120),(120,160),(160,200)]:
        m=(ts>=lo)&(ts<=hi); E=lambda y:np.sum(abs(y[m])**2)
        slope=np.polyfit(ts[m],np.log(np.maximum(abs(y7[m]),1e-30)),1)[0]
        print('window',lo,hi,'q7/q3 amplitude2',E(y7)/E(y3),'q7/input',E(y7)/E(inp),'pole RMS relative',np.sqrt(E(y7-ypole)/E(y7)),'slope',slope,'expected',-op.imag,flush=True)
    print('peak amplitudes',np.max(abs(inp)),np.max(abs(y7)),np.max(abs(y3)),flush=True)
    print('incident/output flux spectral norm',*[np.sum(omega*k*abs(A*z)**2)*dw for z in [1,R7,R3]],flush=True)
if __name__=='__main__': main()
~~~

Geometry reference: https://sagemath.gitlab.io/documentation/html/en/reference/modfrm_hecketriangle/sage/modular/modform_hecketriangle/readme.html ; previous PS9/13/14 for the geometric and wave derivation. Classical scattering theory, not a novelty claim.

RESUME HERE: PS15 resolves PS14 numerical peak by independent complex resonance and finite-band pulse. Retire generic resonant trapping as an arithmetic generator. Next discriminate threshold branch contribution from genuine resonance through a causal input with explicit low-frequency behavior, testing whether the predicted tail is geometric or universal, or propose a new independent physical selection mechanism. Manager audit requested; no edit to BOARD.md. P1 OPEN.
