# P-Z147 — 2026-12-08 — reciprocal spherical elastic boundary: exact critical-decay phase diagram

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped linear model and local numerical certificate; P1/G1 OPEN. Manager audit requested via this specialist-owned note. Preflight read AGENTS a45bff80, state/log/protocol/continuity openings, BOARD tail e0ca41f7, ZERO_EXCLUSION tail 9dcabf1b, SCATTERING tail 9a87e999, actual P-Z146 commit 25661b38aa146596fb99f09cfcf2015f672fd7fc. Searched main records for shell/membrane/radiation reaction/Routh: wall nonlinear gap and rotational torque studies are distinct; P-Z145/146 derive bare radial response and angular invariant. Full auxiliary records and dated conversation transcripts not exhaustively retrieved; no priority claim. No protected files, old gates, other specialists' files, board or schedule changed.

## Native physical model

Take a spherical breathing membrane separating an ideal matched incident pressure/velocity port and unbounded homogeneous exterior fluid. Linearize at radius r0. Time unit r0/c. Normalize velocity by U0, pressure by rho*c*U0, displacement by U0*r0/c. Surface mass density mu and incremental restoring pressure per displacement K independently measured. Dimensionless m=mu/(rho*r0), k=K*r0/(rho*c^2), both positive. This is a lumped breathing mode, not a microscopic shell theory; no material law fixes m,k. Incident guide is an ideal reference port. The exterior monopole outgoing p(r) proportional to exp(-s r/r0)/r gives impedance Zrad=s/(1+s) (P-Z145/146). Introduce b'=v-b so exterior pressure is v-b. With incident pressure a, reflected pressure r=a-v, shell displacement q and velocity v:
q'=v; m v'=2a-2v+b-kq; b'=v-b.
Force balance follows from incident-side pressure 2a-v, exterior pressure v-b and Hookean restoring force. The exact positive energy identity is
d/dT [(k q^2 + m v^2 + b^2)/2] = a^2 - (a-v)^2 - (v-b)^2.
The last term is far-field outgoing radiation power in retarded time, not friction inserted by hand. The b term is an equivalent radiation storage; it follows from the impedance realization and accounts for reactive near-field work. Energy normalization per area is rho*c*U0^2*r0/c. All squared wave amplitudes are power fractions in the reference impedance units.

With zero initial data, series impedance Z=ms+k/s+s/(1+s). Reflection
R(s)=(Z-1)/(Z+1)=N/D,
N=m s^3+m s^2+(k-1)s+k,
D=m s^3+(m+2)s^2+(k+1)s+k.
N-D=-2s(s+1); D(0)=k and D(-1)=1, hence no pole cancellations. Ordinary Routh-Hurwitz proves D Hurwitz: all coefficients positive and (m+2)(k+1)>mk. Radiation fraction Q=4 Re Zrad/|1+Z|^2 and Re Zrad(iw)=w^2/(1+w^2), so |R|^2+Q=1 exactly.

## Sharp critical rate, not a selected law

For the regular impulse response r_reg (remove unit prompt delta since R(infty)=1), the tail integral of its squared modulus is O_epsilon(exp(-(1-epsilon)T)) for every epsilon>0 iff all poles have Re<=-1/2. For finite rational transfer, partial fractions give sufficiency including polynomial factors; necessity follows by isolating any slower pole by Laplace transform holomorphy from the weighted L2 condition (Cauchy-Schwarz) or exponential-polynomial asymptotics. No arithmetic assumption enters this statement.

Shift s=x-1/2. The cubic becomes
m x^3+(2-m/2)x^2+(k-1-m/4)x+(k/2+m/8).
The Routh determinant is (2-m)k-2. Strict Hurwitz in x therefore holds exactly when 0<m<2 and k>2/(2-m); in this domain the other coefficients are automatically positive. Necessity for the closed left half-plane follows by shifting x an additional positive epsilon to make it strictly Hurwitz and taking the limit, yielding nonnegative determinant. Conversely equality at k=2/(2-m), 0<m<2, factors exactly as
D(s)=m (s+2/m) [(s+1/2)^2 + 1/(2-m)-1/4].
Thus the critical amplitude exponent is attained along a continuous material curve, with oscillation frequency sqrt(1/(2-m)-1/4), not a unique spectrum. For m>=2 no positive k can achieve the proposed bound. On the open fast side the decay is strictly faster; on the slow side it is strictly slower. Example m=1,k=2 gives poles -2 and -1/2 +/- i sqrt(3)/2. There is no autonomous drift of these calibrated material constants in this linear model, and no physical reason supplied to select the curve. This provides a falsifiable phase diagram: vary independent membrane inertia and restoring pressure, measure ringdown complex frequencies after a short pulse and compare to the above boundary; measure c,r0 separately. No fit to critical exponents or arithmetic modes.

Additional independent discriminator: Q~4 w^4/k^2 at low w and Q~4/(m^2 w^2) at high w. Consequently |R| tends to one at both ends, rather than the arithmetic |H(iw)|^2=1/(1+w^2). No constant time calibration fixes these limits. Removing prompt delta gives R-1 with zero DC, also incompatible with H(0)=1. A finite rational model has finitely many poles, whereas arithmetic H has infinitely many uncanceled denominator zeros at rho-1. These are restricted model obstructions, not falsification of all RH-as-physics. The arithmetic signed tail estimate is unresolved.

## Executed certificate

Local container Python NumPy/SciPy, 74 configurations (30 rectangular/uniform, 15 paired power-law, 24 seeded log-uniform random, 5 exact boundary controls). 22,274 frequency points. Classification slow/at-or-fast: uniform 19/11, power 7/8, random 16/8, boundary 0/5. Cross-check rational impedance vs direct series impedance max 1.5242840565028428e-15; flux residual 1.1102230246251565e-15; polynomial roots vs state matrix eigenvalues nearest-root error 2.4868995751603507e-14; maximum relative low and high asymptotic discrepancies 1.9924265806103847e-06 and 3.99525057226402e-06. Fourteen pulse integrations with quadrature state for incident/reflected/radiated energy, largest absolute accumulated balance discrepancy 5.142945791458686e-11. All assertions passed first execution. Boundary roots m=.125,.5,1,1.5,1.875: real -16,-4,-2,-1.333333,-1.066667; complex real parts -.5 and imaginary magnitudes .53229065,.64549722,.86602540,1.32287566,2.78388218. Numerical controls, material range, incident pulse and seed investigator-selected, no fitted constants. Independent CI and lab validation not performed.

Executed reproduction:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals
rng=np.random.default_rng(147)
rows=[('uniform',m,k) for m in [.125,.5,1,1.5,2,4] for k in [.25,1,2,4,16]]
rows += [('power',m,k) for m,k in zip(2.**np.linspace(-3,2,15),2.**np.linspace(4,-2,15))]
rows += [('random',m,k) for m,k in np.exp(rng.uniform(np.log(.1),np.log(20),(24,2)))]
rows += [('boundary',m,2/(2-m)) for m in [.125,.5,1,1.5,1.875]]
w=np.geomspace(1e-4,1e4,301);s=1j*w
err=0;poleerr=0;bal=0;lowerr=0;higherr=0;classcounts={};pulseerr=0
for name,m,k in rows:
 D=m*s**3+(m+2)*s**2+(k+1)*s+k
 N=m*s**3+m*s**2+(k-1)*s+k
 R=N/D
 Z=m*s+k/s+s/(1+s)
 rr=(Z-1)/(Z+1)
 Q=4*abs(s/(1+s))**2/abs(1+Z)**2
 err=max(err,np.max(abs(R-rr)));bal=max(bal,np.max(abs(abs(R)**2+Q-1)))
 A=np.array([[0,1,0],[-k/m,-2/m,1/m],[0,1,-1]])
 roots=np.roots([m,m+2,k+1,k]);ev=eigvals(A)
 poleerr=max(poleerr,max(min(abs(x-y) for y in ev) for x in roots))
 a=max(roots.real);expected=(m<2 and k>=2/(2-m)-1e-12)
 assert (a<=-.5+1e-10)==expected,(m,k,a,expected)
 assert a<0
 classcounts[name]=classcounts.get(name,[0,0]);classcounts[name][int(expected)]+=1
 lowerr=max(lowerr,abs(Q[0]/(4*w[0]**4/k**2)-1));higherr=max(higherr,abs(Q[-1]/(4/(m*w[-1])**2)-1))
 if name=='boundary': print('boundary',m,k,roots)
 if name=='uniform' and m in [.125,1,4] and k in [.25,2,16] or name=='random' and classcounts[name][0]+classcounts[name][1]<=5:
  def f(t,y):
   q,v,b=y[:3];a=np.sin(np.pi*t)**2 if t<1 else 0.;r=a-v;p=v-b
   return [v,(2*a-2*v+b-k*q)/m,v-b,a*a,r*r,p*p]
  sol=solve_ivp(f,(0,60),np.zeros(6),rtol=2e-10,atol=2e-12,max_step=.04)
  assert sol.success
  q,v,b,I,Rp,P=sol.y
  E=(k*q*q+m*v*v+b*b)/2
  e=max(abs(I-Rp-P-E));pulseerr=max(pulseerr,e)
  assert e<1e-7
assert err<1e-12 and bal<1e-12 and poleerr<1e-10 and lowerr<1e-3 and higherr<1e-3
print('configs',len(rows),'freq',len(rows)*len(w),'classification',classcounts,'errors',err,bal,poleerr,lowerr,higherr,'pulse',pulseerr)
~~~

RESUME HERE: retire finite scalar breathing shell as exact arithmetic transfer or universal rate selector. Critical ringdown can arise from ordinary mechanics but only conditional on measured material parameters; the phase diagram is not an independent arithmetic spectrum. Next distinct physical step: consider an extended elastic boundary with infinitely many angular degrees and local coupling; derive high-frequency mode-counting/observable coupling from independent surface mechanics before assessing any logarithmic correction. Compare to generic area-law Weyl scaling and avoid imposing log frequencies. Coordinate with manager's native stability lane. No broad decisive falsification or fundamental discovery; no routine notification.
