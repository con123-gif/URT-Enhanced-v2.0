# P-Z144 — 2026-12-08 — band-edge memory survives finite passive matching layers

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped analytic scalar network theorem and local executed controls; P1/G1 OPEN. Manager audit requested, no routine notification. Continuation of P-Z143 commit 591b6f526cb460f4a964016b2fc472439f9d0bbb, patch including model and previous code read, not rerun. AGENTS, BOARD, ZERO_EXCLUSION opening Z1-Z4, opening research state/log/protocol/continuity and CI summary checked. Latest unrelated CI summary 02:16 UTC at 20cb5bf, not validation of this result. Full historical transcripts and all peer files not retrieved; no literature novelty claim. Existing files, schedules, protected workflows and physical gates unchanged.

## Derivation and physical test

Retain P-Z143 units (physical time divided by tau, impedance by Z0). The uniform infinite radial mass-spring ladder is conservative when the energy radiated to infinity is counted; causal input Z(s)=(s+sqrt(s^2+4))/2, branch positive on positive real s. No primes or arithmetic inputs. Test independently specified spatial mass/compliance variation in a finite matching layer before that uniform radiation tail. Each cell with a>0 has mass Z0 tau a, stiffness Z0/(tau a), and transfer Q_a=[[1,sa],[sa,1+(sa)^2]] acting on [velocity; normalized force]. These are ideal passive elements and the scalar radial constraint is inherited from P-Z143, not a universal material law.

For any finite product Q=[[A,B],[C,D]], det Q=1. Input reflection for incident velocity amplitude one is
R_Q(s,z)=((A-C)+(B-D)z)/((A+C)+(B+D)z).
Exact derivative in load z is -2/((A+C)+(B+D)z)^2. At upper band edge s0=2i the outgoing load is i. A,D are real and B,C purely imaginary at imaginary s. If d0=A+C+i(B+D)=0, the real A+iB and imaginary C+iD both vanish, so Q[1,i]^t=0, contradicting det Q=1. Thus d0 is nonzero and finite. For epsilon>0 tending to zero,
R_Q(i(2-epsilon),Z(i(2-epsilon)))-R_Q(2i,i)
= -2 sqrt(epsilon)/d0^2 + O(epsilon).
Proof: Z(i(2-epsilon))=i+sqrt(epsilon)+O(epsilon), Q changes analytically by O(epsilon), and the above derivative is nonzero. Conjugation gives the lower edge. This establishes a nonremovable square-root branch at the band edge for EVERY finite layer of such cells, regardless of profile. More generally the same argument works with a finite analytic reciprocal two-port satisfying the stated parity/determinant conditions there. It does not cover infinite graded media, singular two-ports, active controllers or multiport interference. A scalar rational receiver multiplier that is not identically zero cannot cancel the monodromy: a zero of finite order merely increases the half-integer power. Analytic additive feedthrough cannot cancel it either.

Physical discriminator: measure complex reflected velocity amplitude under narrowband drive just below dimensionless omega=2 (physical angular frequency 2/tau), and subtract its edge value. The ratio to sqrt(2-omega) tends to the explicit nonzero -2/d0^2. At omega in (0,2), outgoing tail flux is Re(Z)|v_tail|^2, v_tail=2/[(A+C)+(B+D)Z]; reflection power plus outgoing flux equals one because every cell is reactive and transfer preserves Re(v conjugate(F)). No fitted constants. A long layer can make the cusp exceptionally small, not eliminate it exactly; detecting a coefficient near machine noise would be impractical. A finite experimental ladder needs an outgoing termination and a time window before return echoes; these are laboratory predictions, not measured data.

## Exact time response for the uniform case (no matching layer)

R(s)=(1-Z)/(1+Z)=-s/(2+sqrt(s^2+4))=(2-sqrt(s^2+4))/s. The standard Laplace transform of J1(2t)/t is (sqrt(s^2+4)-s)/2 (also obtained by differentiating with respect to s and integrating the Laplace transform of J1). Consequently R=-1+2/s-2 L[J1(2t)/t]/s. Its impulse response is -delta(t)+r(t), where for t>0
r(t)=2(1-integral_0^t J1(2u)/u du)=2 integral_t^infinity J1(2u)/u du.
The last equality follows from the Laplace transform at s down to zero (integrable absolute tail). Fixed-order Bessel asymptotic plus integration by parts gives
r(t)=-cos(2t+3pi/4)/(sqrt(pi)t^(3/2))+O(t^(-5/2)).
Here use the two-term oscillatory Bessel expansion with O(u^(-7/2)) remainder for J1(2u)/u, so the remainder integrates to O(t^(-5/2)); the next oscillatory term also integrates to that order. Thus the late squared-amplitude integral is
integral_T^infinity |r(t)|^2 dt = 1/(4pi T^2)+O(T^(-3)),
by cos^2=(1+cos(4t+3pi/2))/2 and integration by parts. This is a normalized impulse-response observable, not the total energy of a delta-function incident pulse. A smooth finite energy pulse with nonzero spectrum at the edge retains the branch, with a modified amplitude.

For every finite cap, exponential L2 tail for the regular reflected impulse response would imply analytic continuation across the imaginary axis by Cauchy-Schwarz on the exponentially weighted tail and analyticity of the compact-time contribution (prompt distributions are entire after transform). This contradicts the proven cusp. If the regular response is not in L2, the proposed exponential tail already fails. No exact time-tail coefficient claimed for general cap. This obstruction is independent of numerical tests.

Arithmetic comparison: Z1 establishes H meromorphic with no imaginary-axis poles and hence analytic locally at each imaginary-axis frequency, unlike R_Q. Its exact boundary power spectrum does not imply this lattice realizes H; the branch structure rules out equality to it by the proposed finite matching/receiver construction (up to an analytic local rescaling and frequency unit). This does not falsify all physical realizations of the arithmetic transfer or RH as physical law. No arithmetic spectrum emerges. The actual transfer-tail bound remains unpaid.

## Executed local replay (Python/NumPy/SciPy/mpmath)

24 configurations (including three identical empty controls), depths 0,1,2,3,4,5,6,8; uniform, square-root and seeded random profiles. 2424 frequency evaluations, 24 edge cusp tests, four uniform time quadratures. Maximum recurrence/matrix reflection difference 4.176637770298237e-15; maximum flux residual 3.774758283725532e-15; maximum relative cusp discrepancy 6.595234869015665e-16; cusp magnitudes [5.360745255005675e-18,2.269534314847473]. At T=20,100,500,1000 respectively time response .0005243353551873664, -.0001570774419281662, .00004958268012500433, .000007106521561661694; scaled error sqrt(pi) T^1.5 times absolute leading asymptotic difference .02784636255199863,.005391784692020298,.00020775936230861975,.0005158079595039161. Final assertions passed. Initial double-precision cusp subtraction failed at depth 3 (relative error .07977), and 80-digit/epsilon=1e-40 attempt failed at power depth 8 (.001955) because analytic background and small cusp coefficient compete; 120 digits/epsilon=1e-70 resolved it. This is not a practical measurement resolution. Profiles, units, layer depths, seed, frequency samples and numerical tolerances investigator-selected, no physical parameters fitted to zeta. Laboratory and independent CI validation absent.

~~~python
import numpy as np
from scipy.special import j1
from scipy.integrate import quad
import mpmath as mp
mp.mp.dps=120
rng=np.random.default_rng(144)
def mat(s,a):
    q=np.eye(2,dtype=complex)
    for x in a:q=q@np.array([[1,s*x],[s*x,1+(s*x)**2]],complex)
    return q
def z(s):return (s+np.sqrt(s*s+4+0j))/2
def r(q,w):
    A,B,C,D=q.ravel();return ((A-C)+(B-D)*w)/((A+C)+(B+D)*w)
def direct(s,a,w):
    for x in a[::-1]:w=s*x+w/(1+s*x*w)
    return (1-w)/(1+w)
maxdirect=maxflux=maxcusp=0.;mins=np.inf;maxs=0.;count=0
for n in [0,1,2,3,4,5,6,8]:
    profiles=[np.ones(n),np.sqrt(np.arange(n)+1),rng.uniform(.5,1.5,n)]
    for a in profiles:
        q=mat(2j,a);A,B,C,D=q.ravel();den=A+C+1j*(B+D)
        c=-2/(den*den)
        mins=min(mins,abs(c));maxs=max(maxs,abs(c))
        e=mp.mpf('1e-70');s=mp.j*(2-e)
        def mr(s,w):
            Q=mp.eye(2)
            for x in a:
                y=s*mp.mpf(float(x));Q=Q*mp.matrix([[1,y],[y,1+y*y]])
            A,B,C,D=Q[0,0],Q[0,1],Q[1,0],Q[1,1]
            return ((A-C)+(B-D)*w)/((A+C)+(B+D)*w)
        actual=complex((mr(s,(s+mp.sqrt(s*s+4))/2)-mr(2*mp.j,mp.j))/mp.sqrt(e))
        err=abs(actual-c)/abs(c);maxcusp=max(maxcusp,err)
        assert err<1e-7
        for w in np.linspace(.01,1.99,101):
            s=1j*w;Z=z(s);Q=mat(s,a);R=r(Q,Z)
            rr=direct(s,a,Z);maxdirect=max(maxdirect,abs(rr-R));assert abs(rr-R)<1e-7
            A,B,C,D=Q.ravel();v=D*(1+R)-B*(1-R)
            v2=2/(A+C+(B+D)*Z)
            assert abs(v-v2)<1e-6
            bal=abs(abs(R)**2+Z.real*abs(v2)**2-1)
            maxflux=max(maxflux,bal);assert bal<1e-8
            count+=1
print('configs',24,'freqs',count,'direct',maxdirect,'flux',maxflux,'cusp relative',maxcusp,'cusp magnitudes',mins,maxs)
for t in [20,100,500,1000]:
    v=2*(1-quad(lambda u: j1(2*u)/u if u else 1.,0,t,epsabs=2e-12,limit=3000)[0])
    pred=-np.cos(2*t+3*np.pi/4)/(np.sqrt(np.pi)*t**1.5)
    err=abs(v-pred)*np.sqrt(np.pi)*t**1.5
    print('time',t,v,pred,'scaled error',err)
    assert err<2/t
~~~

RESUME HERE: do not vary more finite caps; the branch obstruction covers all of them under these premises. Test an infinite continuum-limit or locally generated grading with no finite upper band edge, examining whether a logarithmic spectral density arises from a physical propagation law and comparing uniform/power/random controls. P1/G1 remain open; manager independently decide significance.
