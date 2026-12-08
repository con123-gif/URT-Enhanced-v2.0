# PA159 — matched planar potential moments do not fix the emergent quantum scale (2026-12-08)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic result and local certificate. P1/G1 OPEN. Manager handoff. Preflight AGENTS.md, CONTINUITY_PROTOCOL.md (61459cfd), RESEARCH_PROTOCOL.md (ca67d897), BOARD M160 (blob 0bf57300c55e53607f2f3189fb90ba1eeb25fd0b), AUDIT.md and manuscript tails, PA158 (557dd4ab34dc3c89d0a5be51ef4d63ac66ce2365), previous PA157 commit bfa53d50c89467c78b525a5c6af723ad018a6393. Board search found no matched logarithmic moment counterexample; earlier inverse-square ladders and pendulum offset are distinct. Current conversation and board ledger recovered; full earlier transcripts, unrelated Cathedral queue/state/CI, all auxiliary specialist files not retrieved. No literature novelty claim. No changes to manager board, earlier files, gates, protected workflows or schedules. This is a radial audit, not the manager's next multi-center model.

## M160 independent audit: ACCEPT scoped count, binding asymptotic and scattering limit

For H/E0=-Delta-g f(r) with E0=hbar²/(2 mu R²), bounded nonnegative radial f supported r<=1, A=int r f>0, B=int r f log(1/r), assume gB<1 and g sup r² f<1. Higher partial waves have nonnegative forms. At zero energy, regular s-wave Volterra solution starts at 1; prior to first zero it is decreasing and >=1-gB, so none inside. Exterior is u(1)+u'(1)log r with u'(1)<0; unique zero a>1. On finite Dirichlet disks L>a the radial node count is exactly one negative eigenvalue (regular finite-energy condition at the origin). Min-max and form exhaustion exclude a second negative eigenvalue on plane; extension of disk ground state proves one exists. Compactly supported bounded multiplication is relatively compact with respect to free Laplacian, so essential spectrum starts at zero. No claim about complex resonances.

For fixed f as g↓0, Neumann expansion at zero energy is uniform in r. At E=-kappa², the bounded Volterra operator differs by O(kappa²) from zero-energy operator; both u(1) and u'(1) therefore differ by O(kappa²), uniformly for small g and kappa. The inverse log derivative differs by O(kappa²/g²) when kappa²=o(g), because u'(1) is order g. At log kappa=log(2)-gamma_E-log a±eta for fixed eta>0, kappa²/g² is exponentially small, and exterior K0/(kappa K1)=-log(kappa/2)-gamma_E+O(kappa² log² kappa). Opposite residual signs bracket the unique bound root. Evaluating the residual within that bracket also establishes exponentially small log-kappa error, hence the O(g) relative expansion claimed by M160. Positive energy matching with J0 cos(delta)-Y0 sin(delta) gives stated cot(delta); delta is only defined modulo pi, not an unwrapped time delay. At fixed x=k/kappa>0 the limiting normalized cross section follows, not a discrete ladder. The two-body Hamiltonian is self-adjoint; unitary evolution preserves probability and energy, but the manager's stationary quotient check is not time evolution. No empirical or arithmetic identification.

## New physical discriminator: two exactly matched moments still permit different binding energies

Define F(r)=int_0^r t f(t)dt, D=int_0^1 F(r)^2 dr/r. Zero-energy radial logarithmic derivative m(r)=-r u'(r)/u(r) satisfies m'=g r f + m²/r, m(0)=0. Positivity of u and Volterra expansion give m(r)=gF(r)+O(g² r²) uniformly (bounded f), so
m(1)=g A+g² D+O(g³), log a=1/m(1)=1/(g A)-D/A²+O(g).
This also independently checks M160's offset: B=int F/r; C=int F(r)(A-F(r))/r dr=AB-D by Fubini. Thus C/A²-B/A=-D/A². The third scalar D depends on the entire cumulative radial profile and is not fixed by A,B.

Take f±(r)=1±epsilon h(r), h=1-8r²+9r⁴ inside the disk, zero outside, epsilon=2/5 for certificate. h in [-7/9,2]; for 0<epsilon<1/2 both bounded strictly positive. Exact integrals int r h=0 and int r h log(1/r)=0 give both A=1/2, B=1/4, at the same g,R,mu. F0=r²/2, H=r²/2-2r⁴+3r⁶/2, F±=F0±epsilon H. Direct integration int F0 H/r=-1/96. Therefore D+−D−=−epsilon/24, and log(a+/a−)=epsilon/6+O(g). The independently derived weak binding formula gives EXACT LIMIT
|E_b,+|/|E_b,−| -> exp(−epsilon/3) = exp(−2/15) = 0.8751733190429475 for epsilon=2/5.
Despite equal integrated attraction AND equal logarithmically weighted attraction and identical leading exponential binding exponent, the relative binding energy remains different as coupling vanishes. Both share the same universal normalized log-scattering curve when scaled by their own binding energy, not the same absolute resonance/line scale. No zeta, primes or fit. This rejects two-moment or leading-log sufficiency only within this native physical family; no broad physical RH falsification. In the weak regime the absolute energy difference vanishes, so detection requires relative spectroscopy. Bench: independently calibrate planar potential profiles (matched A,B), R, mass and g, measure the single bound-level dissociation energies versus small g, ratio tending to exp(-2/15). Finite confinement, noise and extremely small binding energies are material limitations. For fixed epsilon nonzero this is a relative prediction, not a new physical law.

## Executed independent certificate

Local Python/NumPy/SciPy: regular polynomial power series in x=r², not the manager's radial IVP. At energy E, 4(x u_xx+u_x)+(E+g f)u=0. u(0)=1 and analyticity selects coefficients c_n=−sum_{j=0}^{min(n-1,d)} (g f_j+E delta_j0)c_(n-1-j)/(4 n²). Matching uses independently derived regular series and exterior special functions shared with M160. Six profiles: flat, matched ±, seeded matched random ± (h2=r²−4.5r⁴+4r⁶ also has zero A,B), ordinary r² control matched only A. All g in .04,.08,.16,.24 satisfy weak hypotheses (h extrema and random coefficient absolute sum bound). 24 bound matches each with two truncation orders; 72 positive-energy phase matches. All programmed assertions passed, no failed runs. Maximum log-root truncation discrepancy 4.263256414560601e-14; max absolute matching residual 5.551115123125783e-17; max flat exact log-a discrepancy 2.842170943040401e-14; max cot(delta) discrepancy vs limiting shape 8.82729152940076e-7; max weak offset discrepancy .002899844479995972. Matched energy ratios for increasing g: .8754152046809374, .8756599014046115, .8761578741046917, .8766675342733052. Predicted limit .8751733190429475; largest observed difference .0014942152303577538. Seed coefficients .9382629349914418,.5576354312058585. Random offsets -.2483499425783752,-.25166336417208207; matched plus/minus offsets -.21933333333333355,-.286. No certified truncation enclosure, time-domain conservation measurement, full nonradial numerical spectrum, independent CI or lab. Root brackets use analytic prediction, not arithmetic frequencies. Fixed profiles, one seed, finite range and small coupling, no empirical claim. No substantial fundamental discovery, no notification.

Replay (executed):
~~~python
import numpy as np
from fractions import Fraction as Q
from scipy.special import k0,k1,j0,j1,y0,y1
from scipy.optimize import brentq
from math import exp,log,pi
rng=np.random.default_rng(158)
h1=[1.,-8.,9.,0.];h2=[0.,1.,-4.5,4.]
base=np.array([1.,0.,0.,0.]);h1=np.array(h1);h2=np.array(h2)
a,b=rng.uniform(-1,1,2);hr=a*h1+b*h2
profiles={'flat':base,'plus':base+.4*h1,'minus':base-.4*h1,'random+':base+.02*hr,'random-':base-.02*hr,'power2':np.array([0.,2.,0.,0.])}
def regular(f,g,E,N):
 q=g*f.copy();q[0]+=E
 c=np.zeros(N+1);c[0]=1
 for n in range(1,N+1):
  j=min(n,len(q));c[n]=-np.dot(q[:j],c[n-j:n][::-1])/(4*n*n)
 return c.sum(),2*np.dot(np.arange(N+1),c)
def moments(f):
 A=sum(v/(2*j+2) for j,v in enumerate(f));B=sum(v/(2*j+2)**2 for j,v in enumerate(f));F=f/(2*np.arange(len(f))+2)
 D=sum(v*w/(2*i+2*j+4) for i,v in enumerate(F) for j,w in enumerate(F));return A,B,-D/A**2
print('seed coefficients',a,b)
max_ref=0;max_phase=0;max_root=0;max_poly=0;max_resid=0;rows={};count=0
for name,f in profiles.items():
 A,B,offset=moments(f)
 if name!='power2':assert abs(A-.5)<1e-14 and abs(B-.25)<1e-14
 print(name,'moments',A,B,offset)
 for g in [.04,.08,.16,.24]:
  u,v=regular(f,g,0.,48);loga=-u/v
  pred=log(2)-np.euler_gamma-1/(g*A)-offset
  def root(lk,N):
   k=exp(lk);u,v=regular(f,g,-k*k,N);return v/u+k*k1(k)/k0(k)
  lk=brentq(lambda x:root(x,48),pred-.2,pred+.2,xtol=2e-13);lk2=brentq(lambda x:root(x,24),pred-.2,pred+.2,xtol=2e-13);k=exp(lk);count+=1
  max_root=max(max_root,abs(lk-lk2));max_resid=max(max_resid,abs(root(lk,48)));max_poly=max(max_poly,abs(loga-1/(g*A)-offset))
  assert abs(lk-lk2)<1e-10 and abs(root(lk,48))<1e-12
  assert abs(lk-(log(2)-np.euler_gamma-loga))<.0001
  if name=='flat':
   exact=j0(np.sqrt(g))/(np.sqrt(g)*j1(np.sqrt(g)));max_ref=max(max_ref,abs(loga-exact));assert abs(loga-exact)<1e-11
  for ratio in [.5,1.,2.]:
   p=ratio*k;u,v=regular(f,g,p*p,48);L=v/u;cot=(-p*y1(p)-L*y0(p))/(-p*j1(p)-L*j0(p));err=abs(cot-2/pi*log(ratio));max_phase=max(max_phase,err);assert err<.0001
  rows[name,g]=lk
  print(' g',g,'logk',lk,'offset error',loga-1/(g*A)-offset)
for g in [.04,.08,.16,.24]:
 ratio=exp(2*(rows['plus',g]-rows['minus',g]));target=exp(-.4/3)
 print('matched energy ratio',g,ratio,'target',target,'error',abs(ratio-target));assert abs(ratio-target)<.006
print('bound matches',count,'phase matches',3*count,'max root truncation delta',max_root,'max residual',max_resid,'max square exact loga diff',max_ref,'max phase diff',max_phase,'max offset err',max_poly)
~~~

RESUME HERE: accept M160 weak radial count and asymptotic only in stated domain; manager may use the matched-two-moment counterexample to avoid identifying a logarithmic line shape with an absolute spectral scale. Retire radial sweeps. Independently audit the next multicenter claim when available, particularly nonuniform separation vs weak-coupling limits, and require an observable whose scale is not put in by construction. P1/G1 remain open.
