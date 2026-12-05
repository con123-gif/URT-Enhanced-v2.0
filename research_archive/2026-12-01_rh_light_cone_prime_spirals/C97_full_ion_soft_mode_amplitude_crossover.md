# C97 — full planar Coulomb dynamics at finite-amplitude soft-mode crossover
2026-12-05, Exact Certification. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the reduced normal-form quadrature; full six-coordinate simulations are finite evidence, not a uniform reduction theorem. P1/G1 OPEN. Preflight: AGENTS, relevant state/log/protocol/continuity excerpts and CI summary (PASS run 47526277443, predates this result), C95 at 3631924856ea361e65616d1f1663468eecd928a3, C96 at 3c3cc35e0323ee6ad8600e0c6d65e488161c14e6 and current BOARD M91 inspected. M91 requests full six-coordinate perturbation audit; its harmonic ringdowns were restricted to the reflection sector and tiny excitations. C97 tests a different finite-amplitude scaling and releases hard coordinates. Prior history and literature not exhaustively searched. No native Cathedral operator or literature priority claim.

## Hypothesis and independently measurable discriminator
Does the spontaneously generated equilibrium shape in M91 continue to predict a half exponent when the soft oscillator is released at finite amplitude, including small excitation of other mechanical modes? Use the original time-independent three-particle planar repulsive Hamiltonian, with all six positions and velocities integrated independently. Dimensionless units as in M91, mass 1, axial trap frequency 1, pair potential r^(-p). Coulomb p=1; generic powers and seeded random powers are controls. No prime/zeta amplitudes, golden geometry or logarithmic timing are inserted.

Recall lambda_c=3/(1+h), h=2^(-p-1), a0=[p(1+h)]^(1/(p+2)), B=2 a0²/[9(p+2)]*(1/lambda_c+1/(3-lambda_c)), k=1/(6B)>0 from M91. Define soft coordinate Y=(y1-2y2+y3)/sqrt(6) and axial coordinate X=(-x1+x3)/sqrt(2). The locally relaxed soft potential is const+(lambda-lambda_c)Y²/2+kY⁴/4+O(Y⁶+|lambda-lambda_c|Y⁴). For initial soft amplitude A and detuning lambda-lambda_c=c k A², rescale Y=A Q, tau=A sqrt(k)t. The predicted leading soft equation is Q''+c Q+Q³=0; initial Q=1, Q'=0. This is a formal leading reduction for the full apparatus, not a theorem of arbitrary excitation or long time.

The reduced energy equation gives (Q')²=(1-Q²)[c+(1+Q²)/2]. Thus for c>−1/2 the first crossing of Q=0 occurs at
  t_cross = F(c)/(A sqrt(k)), F(c)=integral_0^(pi/2) [c+(1+sin²(theta))/2]^(-1/2) dtheta.
At critical detuning c=0, the physical time diverges as 1/A, not as log(1/A); soft frequency scales as A and energy above the straight equilibrium scales as A⁴. The quarter crossing is a directly measurable transient, not a stationary spectrum. At fixed positive detuning the small-amplitude harmonic limit instead gives t_cross -> pi/(2 sqrt(lambda-lambda_c)). On the broken side with c approaching −1/2 from above, F(c) diverges logarithmically because the trajectory approaches the unstable straight configuration. Exactly at −1/2 no finite crossing exists in the reduced equation, and below it the initial energy is below the central barrier. This is an ordinary separatrix, not a logarithmic spectral law; its coefficient is material-dependent in physical time. The near-separatrix limit was not numerically tested here, and higher-order corrections move the finite-amplitude threshold. No universal spectral frequency follows.

## Executed full mechanical test
Local container OPENBLAS_NUM_THREADS=1 python /tmp/c97.py exit 0. 180 full six-coordinate DOP853 trajectories plus four tighter refinements, 5 powers (p=.5,1,2,1.1098722222848476,1.3659905445900378), c=0,1,−.25,10, amplitudes .08,.04,.02. For each: axial static preparation, unrelaxed axial preparation, or static preparation plus symmetry-breaking hard-mode positions and velocities proportional to A². The hard perturbation is intentionally small, but its initial energy is of the same order A⁴ as the slow excitation. No restriction of forces to reflection sector. Fixed center-of-mass zero in these preparations; the full vector pair forces are evaluated. All assertions passed. Maximum normalized energy discrepancy 2.997602166487921e-7 relative to nominal soft excitation energy rather than total trap energy. Max normalized crossing-time refinement discrepancy 1.0937917238607042e-12.

Maximum absolute relative crossing-time errors across powers, in ascending amplitude refinement order (.08,.04,.02):
|c|preparation|errors|
|--|--|--|
|0|relaxed|.00219588,.000535495,.000132987|
|0|unrelaxed|.00605034,.00163820,.000433576|
|0|hard|.00454045,.00108465,.000264896|
|1|relaxed|.00413655,.00100295,.000248847|
|1|unrelaxed|.00673468,.00163600,.000394331|
|1|hard|.00535513,.00127712,.000312982|
|−.25|relaxed|.00135113,.000339719,.0000850519|
|−.25|unrelaxed|.01214446,.00310548,.000785937|
|−.25|hard|.00473308,.00113334,.000273744|
|10|relaxed|.00649633,.00134271,.000324452|
|10|unrelaxed|.00978654,.00146415,.000333256|
|10|hard|.00689670,.00141091,.000342623|

The tested finite-amplitude collapse survives these particular off-sector disturbances. It is not evidence of autonomous arithmetic locking. Inputs, c path, preparations, chosen powers, perturbation magnitudes, solver and tolerances investigator-selected. No finite arbitrary-temperature excitation, long-time recurrence, uniform slow-fast theorem, near-separatrix numerical test, interval certification, laboratory validation, or independent CI replay. The full geometry is self-generated equilibrium of an externally confined Hamiltonian, not spontaneous relaxation from generic initial data.

Exact replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
rng=np.random.default_rng(971205)
soft=np.array([0,1,0,-2,0,1.])/np.sqrt(6)
ax=np.array([-1,0,0,0,1,0.])/np.sqrt(2)
odd=np.array([0,-1,0,0,0,1.])/np.sqrt(2)
axodd=np.array([1,0,-2,0,1,0.])/np.sqrt(6)
# Positions ordered x1,y1,x2,y2,x3,y3. Direct pair forces, no sector constraints.
def force(z,p,l):
 r=z.reshape(3,2);g=-r*np.array([1.,l]);U=np.sum(r*r*np.array([1.,l]))/2
 for i,j in [(0,1),(1,2),(0,2)]:
  d=r[i]-r[j];r2=d@d;U+=r2**(-p/2);f=p*d*r2**(-p/2-1);g[i]+=f;g[j]-=f
 return g.ravel(),U

def test(p,A,c,control,rtol=2e-11):
 h=2**(-p-1);lc=3/(1+h);a0=(p*(1+h))**(1/(p+2)); B=2*a0*a0/(9*(p+2))*(1/lc+1/(3-lc));k=1/(6*B)
 l=lc+c*k*A*A;b=A/np.sqrt(6)
 def pos(a):return np.array([-a,b,0,-2*b,a,b])
 a=brentq(lambda a:force(pos(a),p,l)[0]@ax,a0*.8,a0*1.2,xtol=1e-14)
 z=pos(a);v=np.zeros(6)
 if control=='unrelaxed':z=pos(a0)
 if control=='hard':
  z=z+A*A*(.31*odd+.27*axodd);v=A*A*(.23*odd-.19*axodd)
 # exact quarter period of scalar normal form Q''+c Q+Q^3=0, Q(0)=1.
 pred=quad(lambda th:1/np.sqrt(c+(1+np.sin(th)**2)/2),0,np.pi/2,epsabs=1e-12)[0]
 scale=A*np.sqrt(k)
 def rhs(t,s):return np.r_[s[6:],force(s[:6],p,l)[0]]
 def ev(t,s):return s[:6]@soft
 ev.direction=-1;ev.terminal=True
 s=solve_ivp(rhs,(0,1.5*pred/scale),np.r_[z,v],events=ev,method='DOP853',rtol=rtol,atol=rtol*.01,max_step=.6)
 assert s.success and len(s.t_events[0])==1
 E=np.array([force(zz,p,l)[1]+vv@vv/2 for zz,vv in zip(s.y[:6].T,s.y[6:].T)])
 Esoft=k*A**4*(.25+c/2)
 assert Esoft>0
 err=max(abs(E-E[0]))/Esoft
 return s.t[-1]*scale/pred,err
rows=[];err=0;ref=0;n=0
for p in [1.,.5,2.,*rng.uniform(.4,2.5,2)]:
 for c in [0.,1.,-.25,10.]:
  for control in ['relaxed','unrelaxed','hard']:
   out=[]
   for A in [.08,.04,.02]:
    r,e=test(p,A,c,control);out.append(r);err=max(err,e);n+=1
   rows.append((p,c,control,out));assert abs(out[-1]-1)<.018
   if p==1. and c in [0.,1.] and control in ['relaxed','hard']:
    rr,ee=test(p,.02,c,control,rtol=5e-13);ref=max(ref,abs(rr-out[-1]));err=max(err,ee);n+=1
print('n',n,'max energy/soft',err,'max refinement',ref)
for c in [0.,1.,-.25,10.]:
 for control in ['relaxed','unrelaxed','hard']:
  ar=np.array([r[3] for r in rows if r[1]==c and r[2]==control]);print(c,control,'max relative errors',np.max(abs(ar-1),axis=0).tolist())
print('random p',sorted(set(r[0] for r in rows)))
assert err<.002 and ref<1e-5
~~~

Manager handoff: M91 finite-amplitude crossover predicts an independently calibratable transit-time collapse even with the tested hard-mode disturbances. This is a generic pitchfork/soft-mode control, not a critical-line mechanism. Next discriminating test: hard-mode amplitude O(A), rather than O(A²), so averaged fast-mode backreaction competes directly with the soft quadratic detuning; test whether it selects or merely shifts the threshold. Do not claim the current finite-run evidence establishes a uniform averaging theorem. No substantial discovery or broad falsification, no notification. Preserve prior records, protected workflows, gates and schedules.
