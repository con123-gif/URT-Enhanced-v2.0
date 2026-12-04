# P-G62 — 2026-12-04 — distributed deformation and threshold parity switching

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped spectral asymptotic; P1/G1 OPEN. Manager handoff. Read root AGENTS.md 8db0201d, state cb6b54a1, log 8b070977, protocol ca67d897, continuity 61459cfd, PRIME_GEOMETRY c633efb8, BOARD e2cadbe7 and PG61 commit 7760ed5e5106613bbf42dd29eefe16b7ed502b63. Previous PG61 central receiver selects even threshold resonance; this tests actual distributed material translation and width variation. Complete earlier chat transcripts and full peer archive inventory not retrieved. No old gates, workflow, board or schedule changes. This is a separate scalar model, not the native Cathedral operator. Reference for established well spectrum: https://qm.qft.org/reference/poschl-teller-potential/ ; no literature novelty claim.

## Reciprocal smooth interface

Use dimensionless axial x=z_phys/R and time t=ct_phys/R; q is a dimensionless elastic coordinate depending on theta,t. Let U(x)=-L(L+1) sech^2 x, L>0 independently set by measured well depth. Replace U with U(x-gq) (translation), U(x exp(-gq)) (fixed-depth width), exp(-2gq) U(x exp(-gq)) (scaled depth and width), or U(x-gq x/(1+x^2)^2) (localized power-law displacement control). All first derivatives with respect to gq are actual distributed multiplication operators V, respectively -U', -x U', -2U-xU', -x U'/(1+x^2)^2. No point receiver. The latter is a selected control displacement profile, not a derived elastic eigenfunction.

Energy is integral over theta (normalized dtheta/2pi) of [q_t^2 + q K q]/2 plus integral over x of [|u_t|^2+|u_x|^2+|u_theta|^2+(mu^2+U(x;q))|u|^2]/2. K is real positive mechanical stiffness, with q restricted to zero mean. Wave equation and q equation follow by reciprocal variation: u_tt-u_xx-u_thetatheta+(mu^2+U(x;q))u=0; q_tt+Kq=-projection_zero_mean (1/2 integral partial_q U |u|^2 dx). Energy is conserved for smooth decaying solutions by integration by parts. No external receiver drive. Ground state f=sech^L(x)/sqrt(B(1/2,L)) satisfies (-d_x^2+U) f=-L^2 f by direct differentiation. Prepared pump u=A f exp(im theta-i wa t), wa=sqrt(mu^2+m^2-L^2), q=0 is exact; take mu>L, integer m>L so edge=wa-mu>0. Independent mechanical frequency in angular m sector is edge for this experiment. Parameters are chosen controls, not predictions from RH.

For integer L>=1, r_L=P_L(tanh x) solves (-d_x^2+U)r=0 by Legendre differential equation; r(+infinity)=1, r(-infinity)=(-1)^L. It is bounded and not L2. Let F=V f, I=integral r_L F dx. The threshold overlap is exactly zero by parity for odd L and even deformation (width, scale, power); for even L and translation. Conversely nonzero overlap is not guaranteed merely by parity, but is explicitly observed for all visible cases sampled below. E.g. L=1 translation gives I=-pi/(2 sqrt(2)), since integral sech^3(x)tanh^2(x) dx=pi/8. This establishes exact visibility without a specially positioned receiver. The physical switch is between odd translation and even thickness; prime/composite status is irrelevant.

## Independent spectral calculation and conditional edge gain

Let A_j=d_x-j tanh x. Direct multiplication gives intertwining H_j A_j=A_j H_{j-1} for H_j=-d_x^2-j(j+1)sech^2 x. The unit-amplitude outgoing solution is J_L(k,x)=A_L...A_1 exp(ikx)/product_j(ik-j). At k=0 it is r_L. For real k>0 reflectionlessness follows because at -infinity the same expression is a pure exp(ikx) times a unit-modulus coefficient. Therefore for real definite-parity F the delta(k-k') normalized parity continuum overlap magnitude is |integral conj(J_L) F dx|/sqrt(pi); orthogonal parity component vanishes. In particular at small k the visible case has squared overlap -> I^2/pi and local spectral measure density in frequency (up to a smooth convention-dependent factor) J(k)=|overlap|^2/k ~ I^2/(pi k). Wrong parity gives O(k) density from analytic Jost expansion. The generic noninteger well has no zero-energy bounded solution: the Legendre solution regular at +1 develops a logarithmic singularity at -1 unless degree is integer (standard Legendre connection formula); parity solution then has nonzero asymptotic slope at zero energy, giving O(k) density. Numerically checked only sampled controls.

The resolvent R_F(s)=<F,(H_L+s^2)^(-1)F> has I^2/(2s)+O(1) for I!=0. This follows from the scattering spectral integral (I^2/pi)*integral_0^infty (k^2+s^2)^(-1) dk and the analytic even expansion of the squared overlap at zero; discrete eigenvalues are separated from zero. For dark parity it remains bounded at s=0. This is a physical form-factor singularity, not an RH-specific density threshold.

Linearize the actual reciprocal equations with a q Fourier mode exp(im theta-izt) and two sidebands. Write G=gA, s=sqrt(mu^2-(wa-z)^2), s_u=sqrt(mu^2+4m^2-(wa+z)^2), choosing Re s>0 for the decaying axial solution; B=integral f^2 partial_(gq)^2 U(x;0) dx. The mechanical equation is
D(z)=edge^2-z^2+(G^2/2)B-(G^2/2)[R_F(s)+R_F(s_u)]=0.
The factor 1/2 comes from the real mechanical force and complex wave energy convention; the two sidebands supply both terms. At the edge s_u^2=4L^2+4mu edge>L^2, hence the upper resolvent is regular. No approximation discards the static curvature B. For I!=0, z=edge+s^2/(2mu)+O(s^4), so sD=-edge*s^3/mu-G^2 I^2/4+O(s^5+G^2 s). Set s0=(mu G^2 I^2/(4 edge))^(1/3). The analytic scaled equation tends to Y^3+1=0; simple roots with Re Y>0 at exp(+-i pi/3) persist, one with Im z>0. Thus growth ~sqrt(3)*s0^2/(4mu), physical rate c/R times this. This is a derived local weak-coupling asymptotic, not an executed pole calculation. The O(G^2) curvature cannot remove the leading singular term. Dark parity lacks this enhancement, but regular shifts can still induce other instabilities; no global stability claim.

Testable discriminator: calibrate a smooth well's zero-energy transmission and parity before pumping. Scan odd/even depth resonances and measure distributed translation versus thickness coupling, continuum response near edge, and weak-pump growth where overlap is nonzero. Generic detuning and wrong parity remove the inverse-k divergence. This extends PG61's receiver dependence to actual distributed material deformation; no prime logarithmic spectrum or fundamental RH physical law. The pump and smooth constitutive law are prescribed; independently generated elastic mode profiles, nonlinear evolution and laboratory validation remain open.

## Executed certificate

Local Python NumPy/SciPy. 7 integer depths [1,2,3,4,5,6,8], 7 seeded noninteger depth controls, 5 wave numbers .001 to .012, 4 distributed deformations: 280 density evaluations; integer cases independently evaluated by Jost/Darboux and parity IVP with two truncation/tolerance settings. Max relative independent discrepancy 2.189364066346835e-11 and refinement discrepancy 1.1590518791450113e-10 (denominator floor 1e-7). All final assertions passed. Visible overlaps: translation L=1,3,5: -1.11072073454, 2.56654744339, -1.91429002832; width L=2,4,6,8: -.69282032303, 1.59363814578, -1.19237004123, .62537515448; scaled width -3.46410161514,3.71848900682,-2.23374125628,1.04775120644; power control .022722928,.648575416,-.927747626,.774699097. Wrong-parity overlap <1e-10. Visible slopes approximately -1, all dark and random detuned slopes approximately +1 (asserted tolerances .02/.03). Initial run timed out owing to repeated polynomial construction inside quadratures; cached polynomial without changing equations, final run succeeded. No actual autonomous time integration, characteristic-pole computation, CI pass, or independent audit claimed.

Exact executed algorithm (save as pg62.py):
~~~python
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.special import beta,eval_legendre
from numpy.polynomial import Polynomial as Poly
rng=np.random.default_rng(621204)

def potential(x,L):
    t=np.tanh(x); h=1/np.cosh(x)**2
    return -L*(L+1)*h,2*L*(L+1)*h*t

def source(x,L,kind):
    U,dU=potential(x,L); f=np.cosh(x)**(-L)/np.sqrt(beta(.5,L))
    if kind=='translation': return -dU*f
    if kind=='width': return -x*dU*f
    if kind=='scale': return (-2*U-x*dU)*f
    if kind=='power': return -x/(1+x*x)**2*dU*f
    raise ValueError(kind)

from functools import lru_cache
@lru_cache(None)
def poly(L,k):
    P=Poly([1.]);t=Poly([0.,1.])
    for j in range(1,L+1): P=((1-t*t)*P.deriv()+(1j*k-j*t)*P)/(1j*k-j)
    return P
def darbou(x,L,k):
    return np.exp(1j*k*x)*poly(L,k)(np.tanh(x))

def analytic_amp(L,k,kind):
    parity=-1 if kind=='translation' else 1
    return 2*abs(quad(lambda x:(np.conj(darbou(x,L,k))+parity*np.conj(darbou(-x,L,k))).real*source(x,L,kind)/2,0,20,epsabs=2e-11)[0]+1j*quad(lambda x:(np.conj(darbou(x,L,k))+parity*np.conj(darbou(-x,L,k))).imag*source(x,L,kind)/2,0,20,epsabs=2e-11)[0])/np.sqrt(np.pi)

def ivp_amps(L,k,kinds,R=20,tol=2e-11):
    out={}
    for odd in (False,True):
        kk=[s for s in kinds if (s=='translation')==odd]
        if not kk:continue
        def rhs(x,y):
            return [y[1],(potential(x,L)[0]-k*k)*y[0],*[y[0]*source(x,L,s) for s in kk]]
        y=solve_ivp(rhs,[0,R],[float(not odd),float(odd),*[0.]*len(kk)],rtol=tol,atol=tol/20).y[:,-1]
        norm=np.hypot(y[0],y[1]/k)*np.sqrt(np.pi)
        out.update({s:abs(2*y[i+2]/norm) for i,s in enumerate(kk)})
    return out

kinds=['translation','width','scale','power']; ks=np.geomspace(.001,.012,5);maxerr=0.;maxref=0.;n=0; slopes=[];ovs=[]
for L in [1,2,3,4,5,6,8]:
    data={s:[] for s in kinds}; overlap={s:quad(lambda x:eval_legendre(L,np.tanh(x))*source(x,L,s),-20,20,epsabs=2e-11)[0] for s in kinds};ovs.append((L,overlap))
    for k in ks:
        amps=ivp_amps(L,k,kinds); refined=ivp_amps(L,k,kinds,R=24,tol=3e-12)
        for s in kinds:
            a=analytic_amp(L,k,s);b=amps[s];c=refined[s];maxerr=max(maxerr,abs(a-c)/max(1e-7,a));maxref=max(maxref,abs(b-c)/max(1e-7,c));n+=1;data[s].append(c*c/k)
    for s in kinds:
        slope=np.polyfit(np.log(ks),np.log(data[s]),1)[0]; visible=(L%2==1)==(s=='translation')
        if visible:
            assert abs(overlap[s])>1e-6,(L,s,overlap[s]); assert abs(slope+1)<.02,(L,s,slope)
            assert abs(data[s][0]*np.pi*ks[0]/overlap[s]**2-1)<.002
        else:
            assert abs(overlap[s])<1e-10;assert abs(slope-1)<.03,(L,s,slope)
        slopes.append((L,s,slope))
for L in [j+rng.uniform(.15,.4) for j in [1,2,3,4,5,6,8]]:
    vals={s:[] for s in kinds}
    for k in ks:
        a=ivp_amps(L,k,kinds,R=24,tol=3e-12)
        for s in kinds: vals[s].append(a[s]**2/k);n+=1
    for s in kinds:
        slope=np.polyfit(np.log(ks),np.log(vals[s]),1)[0];assert abs(slope-1)<.03,(L,s,slope);slopes.append((L,s,slope))
assert maxerr<.003 and maxref<.003,(maxerr,maxref)
print('checks',n,'max independent relative discrepancy',maxerr,'max refinement',maxref)
print('overlaps',ovs)
print('slopes',slopes)
~~~

Manager: audit normalization, static curvature and sideband sign. RESUME: test whether the actual reciprocal system dynamically selects a threshold resonance without calibrating depth or pump frequency to it. In particular examine backreaction on a uniform width/depth degree of freedom; if no robust selection, redirect away from tuned scattering. No fundamental discovery or decisive broader falsification; no notification.
