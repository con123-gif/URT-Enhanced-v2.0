# P-Z72 — 2026-12-04 — conservative horn transport and echo realization obstruction

Manager: please audit the compact-taper obstruction and the distinction between pressure attenuation and energy transport. No general RH or fundamental-physics claim. Predecessor P-Z71 fa73fe9078cab9587cc52a4b164e6e7a508b6f95 (commit patch read). Preflight AGENTS a45bff80; BOARD 6d61c070 (first 100 lines); ZERO_EXCLUSION 9dcabf1b (Z1–Z2); SCATTERING 9a87e999 (S1); state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (openings); historical CI summary b3ab25d3 (PASS at a48bec2, not this result). Full historical board and raw transcripts not recovered. Existing archive and gates unchanged. The candidate echo and modular scattering were already derived; the present attempt uses a non-arithmetic physical geometry, no zeta-dependent dynamics. Horn equations/cutoffs are known: https://pmc.ncbi.nlm.nih.gov/articles/PMC3316681/ and https://doi.org/10.1121/1.4988161. No novelty claim about established horn theory.

## Model and exact results
A lossless one-dimensional Webster guide with positive area A(x), constant sound speed c and density rho0 satisfies (A p_x)_x=A p_tt/c^2. The time-harmonic pressure convention is exp(-i omega t); k=omega/c. Write f=sqrt(A), b=f'/f, y=f p. Then y''+(k^2-V)y=0 with V=f''/f=b'+b^2. In continuous positive piecewise smooth guides matched to uniform leads, y and y'-b y are continuous at interfaces; a jump in b is a delta potential in V. The conserved average acoustic power is Im(conj(y)y')/(2 rho0 omega), from linear momentum conservation. In particular a right-going mode in a uniform lead has power k|y|^2/(2 rho0 omega). Area spreading is not dissipation.

For A=A0 exp(2 a x) on [0,L], V=a^2 in the interior. Above k=a the modes have y~exp(+-i q x), q^2=k^2-a^2, so the forward pressure magnitude falls as exp(-a x) despite exactly constant positive power. Below cutoff the infinite guide's decaying mode carries zero time-averaged power. At k=a there is a bulk threshold, adjustable through a, not an invariant arithmetic exponent. Writing log(A/A0)=T gives pressure attenuation exp(-T/2) for *every* forward travelling mode, a normalization identity not a decay of conserved power, and T is a spatial coordinate, not elapsed time.

For finite guides use state (y,(y'-b y)/k), k>0. Its generator is [[b,k],[-k,-b]], trace zero. A constant b segment of length l has matrix [[C+b S,k S],[-k S,C-b S]], C=cos(q l), S=sin(q l)/q, analytic continuation below cutoff, S=l at q=0. For a real total matrix M with entries A1,B1,C1,D1, det M=1, unit incidence from the left and no incidence from the right give local transmitted amplitude t=2/(A1+D1+i(C1-B1)), reflected r=(D1-A1-i(B1+C1))/(A1+D1+i(C1-B1)). Consequently |t|^2+|r|^2=1. The exponential taper power transmission is exactly 1/(1+a^2 S^2), including 1/(1+a^2 L^2) at cutoff. Finite length gives nonzero transmission even below bulk cutoff. The raw pressure transmission has an additional exp(-a L) amplitude factor, independent of frequency, in the leads. An equal-length conical control f=f0(1+d x), d=(exp(a L)-1)/L, has the identical end areas but V=0 in its interior. Its transfer matrix is J(b1) R(kL) J(-b0) with J(b)=[[1,0],[-b/k,1]], R=[[cos,sin],[-sin,cos]], b0=d, b1=d/(1+d L). The two models therefore have equal end-area spreading and inequivalent bulk cutoff. Random piecewise exponential profiles with the same integrated b provide a further control. Neither geometry nor equations encode prime numbers.

## Stronger obstruction: compact lossless taper cannot produce the actual candidate echo even with its specified receiver
Assume f>0 continuous, constant outside [0,L], piecewise C^2 with finite derivative jumps, and V=f''/f a finite signed real measure of compact support. Use units of a fixed length ell and time ell/c, so s below is dimensionless and physical frequency is c/ell times its imaginary part. For real s>0 the right Jost solution F_+(x)=exp(-s x)m(x) obeys
m(x)=1+int_(x,L] (1-exp(-2s(u-x)))/(2s) m(u) V(du)
(with endpoint convention immaterial because the kernel vanishes at u=x). This follows by variation of constants of F_+''-(s^2+V)F_+=0, matching the derivative jumps. For s>||V||_TV/2, the sup norm bound on the integral operator is ||V||_TV/(2s)<1, so m=1+O(1/s) uniformly on the support by the Neumann series. As x tends to -infinity, m tends to A_J=1+(1/(2s))int m(u)V(du)=1+O(1/s). This coefficient multiplies exp(-s x) in the left lead. The analytically continued transmission, de-embedded for the free transit time L, is therefore t_d(s)=1/A_J=1+O(1/s). This is a compact-taper statement, not an assertion about arbitrary open scattering, infinite guides, nonlocal media or branching networks.

In contrast Z1 and S1 give H(s)=B(s)/(s+1), B(s)=xi(s)/xi(s+1). For real s tending to +infinity, the Euler Dirichlet series and the gamma ratio yield B(s)~sqrt(2 pi/s), H(s)~sqrt(2 pi) s^(-3/2). Consequently even if a compact taper is followed by the independently prescribed first-order receiver 1/(s+1), its de-embedded transmission cannot equal H(s), nor can a fixed nonzero amplitude or frequency scaling repair the different asymptotic powers. The mismatch is already on the positive real Laplace axis, not a fit to zero frequencies. The bare echo has onset h(T)=2 sqrt(2 T)+O(T^(3/2)) for 0<T<log 2, by expansion of K at zero; the compact guide plus receiver has a direct-transit leading Laplace coefficient of order s^-1 rather than s^-3/2. A broadband pulse/step measurement of de-embedded onset and transmitted power distinguishes the models. A constant plus simple finite taper cannot be promoted to an arithmetic echo generator. The prior modular cusp scattering route is not covered and is not falsified. This is also not a proof that a distributed fractional-order receiver is impossible. The unpaid arithmetic tail bound is not paid.

## Executed certificate
Local Python with NumPy/SciPy, 407 distinct positive k per profile, 15 profiles (constant, exponential, conical, 12 randomized equal-end-area 12-segment guides), total 6105 scattering evaluations. L=4, a=0.5; these and RNG seed 721 are investigator-selected dimensionless controls, not fitted constants or physical laws. 10 independently integrated transfer ODEs. Max flux error 2.88658e-15, determinant error 7.10543e-15, closed-form transmission discrepancy 6.66134e-16, independent ODE matrix error 4.84501e-12. All assertions passed. At k=.25,.5,1,2,5,10,100, exponential power transmission respectively .090966850,.2,.967599759,.938181467,.992455439,.998487104,.999982010; conical .090858575,.193595704,.635429791,.826569752,.970954428,.993240343,.999927426; uniform 1. Random control ranges at k=.5: [.160094678,.247984619]; k=1: [.712906710,.989620102]. For a=.25,.5,.75 at their respective cutoff, power transmission .5,.2,.1. At s=4,8,16,32,64,128, de-embedded exponential t_d=.886346819,.940385954,.969477141,.984557457,.992233196,.996105184; B=.835023060,.712579425,.561638738,.419522321,.304876208,.218548174. sqrt(s) B rises towards sqrt(2 pi), 2.472590337 at 128. High frequencies in this effective 1D model are formal; a literal fixed-width acoustic horn eventually excites transverse modes. No laboratory measurements. No independent arithmetic spectrum. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the restricted analytic obstruction only.

Reproduce (same local certificate):
```python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import gammaln,zeta
L=4.
a=.5
def expseg(k,b,l):
    q=np.sqrt(complex(k*k-b*b)); C=np.cos(q*l).real; S=(np.sin(q*l)/q).real if q else l
    return np.array([[C+b*S,k*S],[-k*S,C-b*S]])
def cone(k,b0,b1,l):
    c=np.cos(k*l); s=np.sin(k*l)
    J=lambda b:np.array([[1.,0.],[-b/k,1.]])
    return J(b1)@np.array([[c,s],[-s,c]])@J(-b0)
def cascade(k,bs):
    M=np.eye(2)
    for b in bs: M=expseg(k,b,L/len(bs))@M
    return M
def scattering(M):
    a,b,c,d=M.ravel(); den=a+d+1j*(c-b)
    return 2/den, (d-a-1j*(b+c))/den
rng=np.random.default_rng(721)
randoms=[]
for _ in range(12):
    bs=rng.uniform(.1,1.,12); bs*=a/bs.mean(); randoms.append(bs)
bs0=(np.exp(a*L)-1)/L; bs1=bs0/np.exp(a*L)
profiles={'constant':lambda k:expseg(k,0,L),'exp':lambda k:expseg(k,a,L),'cone':lambda k:cone(k,bs0,bs1,L)}
profiles.update({f'random{i}':lambda k,bs=bs:cascade(k,bs) for i,bs in enumerate(randoms)})
ks=np.unique(np.r_[np.geomspace(.05,100,401),a,.25,1.,2.,5.,10.,100.]); max_flux=0.; max_det=0.; max_formula=0.
for name,fn in profiles.items():
    for k in ks:
        M=fn(k); t,r=scattering(M); max_flux=max(max_flux,abs(abs(t)**2+abs(r)**2-1)); max_det=max(max_det,abs(np.linalg.det(M)-1))
        if name=='exp':
            q=np.sqrt(complex(k*k-a*a)); S=(np.sin(q*L)/q).real if q else L
            max_formula=max(max_formula,abs(abs(t)**2-1/(1+a*a*S*S)))
    if name in ('constant','exp','cone'):
        print(name,[(k,round(abs(scattering(fn(k))[0])**2,9)) for k in [.25,.5,1,2,5,10,100]])
for k in [.25,.5,1,2,5,10,100]:
    vals=[abs(scattering(profiles[f'random{i}'](k))[0])**2 for i in range(12)]; print('random range',k,min(vals),max(vals))
err=0.
for fn,bfun in [(profiles['exp'],lambda x:a),(profiles['cone'],lambda x:bs0/(1+bs0*x))]:
    for k in [.25,.5,1.,2.,5.]:
        def rhs(x,flat):
            b=bfun(x); return (np.array([[b,k],[-k,-b]])@flat.reshape(2,2)).ravel()
        S=solve_ivp(rhs,(0,L),np.eye(2).ravel(),rtol=2e-12,atol=2e-13).y[:,-1].reshape(2,2)
        err=max(err,np.max(abs(S-fn(k))))
print('counts',len(ks),len(profiles),len(ks)*len(profiles),'flux',max_flux,'det',max_det,'formula',max_formula,'ODE',err)
for b in [.25,.5,.75]:
    print('flare',b,'cutoff transmission',abs(scattering(expseg(b,b,L))[0])**2,'pressure ratio',np.exp(-b*L))
for s in [4.,8.,16.,32.,64.,128.]:
    q=np.hypot(s,a); td=2*np.exp((s-q)*L)/(1+s/q+(1-s/q)*np.exp(-2*q*L))
    B=np.sqrt(np.pi)*(s-1)/(s+1)*np.exp(gammaln(s/2)-gammaln((s+1)/2))*zeta(s,1)/zeta(s+1,1)
    print('laplace',s,td,B,np.sqrt(s)*B)
assert max_flux<1e-11 and max_det<1e-11 and max_formula<1e-12 and err<1e-9
assert abs(scattering(profiles['exp'](.5))[0])**2==.2 or abs(abs(scattering(profiles['exp'](.5))[0])**2-.2)<1e-14
assert abs(td-1)<.005 and B<.23
print('all assertions passed')
```

## Resume here
Investigate whether an independently specified *branching* conservative guide or continuum of transverse paths has an intrinsic square-root onset (without putting the zeta amplitudes into the geometry), and whether it supports a genuinely discriminating spectral prediction beyond generic power-law diffusion/dispersion. Use compact guide as negative control. No routine notification requested. No schedule, old project or protected workflow changes.
