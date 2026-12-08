# PCE152 — tangent dilation ledger closes the two-sided half-exponent bound; fixed-mode scattering
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for conditional identities and scoped executed finite-grid diagnostics. P1/G1 OPEN. Manager audit requested. No notification-level fundamental discovery or general falsification.

Preflight: AGENTS a45bff80, state 91e1c96f, native log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 07e68e68, CONE_ENERGY 66f5f61a. PCE151 blob 3b830f8b, commit f147fe5144ad195ddc9db3dccd8216e9113bd752, established upper energy bound and terminal speed in reciprocal Maxwell shell. PCE150 blob 28c93e18, commit 8d5a3db316f439453ecefa2330a19f44a36fd689, established exact coasting TE spectrum and speed-dependent ratios. Manager M34 recoiling ray clock and M42 relativistic expansion adjacent; BOARD search of Maxwell, recoil, dilation and moving boundary did not identify the tangent multiplier below. Full historical transcripts, auxiliary records and fresh native CI not reconciled. Separate project only; no protected workflows, gates, registry or peer files edited.

## Exact two-sided field-energy envelope

Retain PCE151's global smooth compatible TE spherical collective-coordinate solution, c=1, l>=1, M>0, v0>0, t0=R0/v0. No local shell-material or global existence theorem. V=l(l+1)/r², f_tt=f_rr-Vf, f(t,R)=0, regular center. E=integral(f_t²+f_r²+Vf²)/2, G=-integral r f_t f_r, F=(1-v²)f_r(R)²/2. The previously derived identities are E'=-vF, G'=E-RF, H=M gamma+E constant, (M gamma v)'=F. Primes here are laboratory-time derivatives. D=tE-G decreases; |G|<=RE. Set v*=sqrt(1-(M/H)²)<1. Previous theorem gave E<=D0/[(1-v*)t], v*−v=O(1/t), R=v*t+O(log(t/t0)), v0<=a=R/t<=v<=v*. Nonzero initial field assumed.

New choice: b=tv/R=v/a; J=tE-bG. This is the dilation multiplier tangent to the actual moving wall, not the fixed coasting dilation. Exactly
  J'=(1-b)E-b'G.
The force term cancels identically because bR=tv, regardless of acceleration or wave phase. Coercivity:
  (1-v*)tE <= (1-v)tE <= J <= (1+v)tE <= (1+v*)tE.
Set T=log(t/t0); a_T=v−a>=0, v_T>=0. Then b−1=a_T/a, a b_T=v_T−b a_T. Integrate:
  integral_0^infty (b−1)dT=log(v*/v0),
  integral_0^infty a|b_T|dT <= v*−v0+v* log(v*/v0).
Thus |J_T|<=m(T)J with m=(b−1+a|b_T|)/(1-v*), and
  L=integral m <= [(1+v*)log(v*/v0)+v*−v0]/(1-v*).
Gronwall in both directions (or integration of log J) yields
  J0 exp(-L)/[(1+v*)t] <= E(t) <= J0 exp(L)/[(1-v*)t].
The prior upper bound is usually tighter. J has a strictly positive finite limit because J is bounded and J_T absolutely integrable. Since b→1 and G bounded, D has the same strictly positive limit. This proves a two-sided exponent exactly: log E/log t→−1, log sqrt(E)/log t→−1/2. It does NOT assert that tE converges (inertial slice phase can matter). The earlier one-sided conclusion is strengthened without assuming a spectral gap, small acceleration, adiabatic approximation, or field mode composition. Dimensions: E energy, G,J action (c=1), b and L dimensionless; tE bound uses time in consistent units. v* is dimensionless beta if c restored.

## Individual limiting-mode coefficients really converge

Let y=r/R(t), a=R/t, T=log(t/t0). For each fixed regular TE Dirichlet eigenfunction F_n of the coasting hyperbolic ball with X*=atanh(v*) and eigenfrequency k_n>0, define
  H_n(y)=exp[-i k_n log(1-v*² y²)/2] F_n(atanh(v*y)),
  h_n(t,r)=exp(-i k_n T) H_n(y).
This exact limiting coasting solution is pulled back to the actual boundary; both h_n and f vanish there. Define C_n(t)=integral_0^R (conj(h_n) f_t−f conj(h_n,t))dr. Differentiation and Green identity eliminate both moving-endpoint and spatial flux terms, giving C_n'=-integral f conj((partial_t²−partial_r²+V)h_n)dr. Write A=partial_T−b y partial_y. Since partial_t=t^-1 A at fixed r,
  t² residual = (A²−A)h_n−a^-2(partial_y²−l(l+1)/y²)h_n.
At b=1,a=v* this is exactly zero (PCE150). For each fixed n, smooth regular F_n=O(y^(l+1)); consequently all y-weighted derivatives and inverse-square terms are in L²(0,1). Expanding A² gives only b_T, b, b², so residual L²_y <= t^-2 K_n (|a−v*|+|b−1|+|b_T|), uniformly as a>=v0. The coefficient K_n depends on n and preparation; no uniform high-mode bound. By E<=const/t and Dirichlet Poincare on [0,R], ||f||_L²(dr)<=R/pi sqrt(2E)=O(sqrt(t)). Residual L²(dr)=O(t^-3/2) times the displayed errors. Thus |dC_n/dT|<=K'_n (|a−v*|+|b−1|+|b_T|). All terms integrable: first two O((1+T)e^-T), and integral_T^infty |b_T|<= (v*−v(T))/v0 + (v*/v0²)(v*−a(T))=O((1+T)e^-T). Therefore every individual complex C_n tends to a finite limit with tail O_n((1+T)e^-T). This is a controlled fixed-mode scattering statement, not full energy-norm asymptotic completeness, and does not exclude energy escaping to higher modes. No claim every mode has nonzero final coefficient. The exact frequency labels are independent of fit but set by conserved H/M; PCE150 proves these ratios vary with terminal velocity. No zeta input or independently generated arithmetic spectrum.

Discriminator: measure laboratory energy at successive times and recoil trajectory; multiply energy by t and compare to the predicted strict positive envelope; demodulate finite radial modes at independently determined v* and test convergence of their complex coefficients. For different initial radial profiles at fixed H/M, same frequency labels but potentially different amplitudes. Vary H/M to change ratios. Ideal perfect conductor, no exterior field, no nonspherical motion, no laboratory or independent solver validation. A real freely deforming shell is not established. This does not falsify RH as a physical law generally.

## Executed finite-grid experiment and replay

Local container NumPy/SciPy, same moving-domain PDE as PCE151, DOP853 rtol 2e-9 atol 1e-11. First run N=160/320 T_max=7 for v0=.2,E0=.08,p=3: failed predeclared 5% cross-grid complex projection discrepancy (5.579%). Refined to N=320/640 and sampled 1401 diagnostic times. Two complete paired cases passed all unchanged assertions; process timed out before the third case completed. Do not count unfinished cases. Three additional paired power/random-profile controls N=80/160 T_max=4 passed their explicitly weaker energy-ledger assertions; complex coefficients in these low-resolution controls had 9.79–11.86% cross-grid differences and are not quantitatively converged. Total 12 completed integrations including initial failed pair, 10 successful paired-comparison integrations. Primary fine-grid total-energy maximum relative drift 3.44950e-5, J-ledger relative discrepancy 1.02744e-4, cross-grid complex-projection discrepancy max 1.41410%; coarse-grid errors larger. Finite-window drift of the first four complex coefficients fell from .60543 to .04284 (case 0) and .37138 to .02826 (case 1), normalized by final coefficient-vector norm, over windows [3,4] vs [6,7]. Finite data are not proof of the asymptotic result. The control field profiles do not change Maxwell constitutive dynamics.

Replay: use PCE151 replay (same grad, unpack, rhs and initial normalization), replace run diagnostics and return as below; this is the exact computational procedure except removal of an unused bound variable, and the window selection parameter makes the shorter control script explicit. Import cumulative_trapezoid and brentq. Set seed 152 and Ts=linspace(0,Tmax,1401), solve as PCE151. In obs after computing E and D use:
~~~python
G=t0*np.exp(T)*E-D
t=t0*np.exp(T); R=a*t
F=(1-v*v)*fy[-1]**2/(2*R**2)
vt=t*F*(1-v*v)**1.5
b=v/a; bt=vt/a-v*(v-a)/a**2
J=t*E-b*G; JT=(1-b)*t*E-bt*G
return E,G,J,JT,1/np.sqrt(1-v*v)+E,bt,vt
~~~
For normalization use obs(0,z)[0] as before; H=obs(0,z)[4], vinf=sqrt(1-H**-2). After solving:
~~~python
E,G,J,JT,Hs,bt,vt=np.array([obs(T,z) for T,z in zip(Ts,sol.y.T)]).T
a,v=sol.y[-2:]; b=v/a
integ=cumulative_trapezoid((abs(1-b)+a*abs(bt))/(1-vinf),Ts,initial=0)
ledger=max(abs(J-J[0]-cumulative_trapezoid(JT,Ts,initial=0)))/J[0]
violation=max(np.maximum(0,abs(np.log(J/J[0]))-integ))
X=np.arctanh(vinf); ar=np.tanh(X)/X
ks=np.array([brentq(lambda q:np.sin(q)-ar*q*np.cos(q),n*np.pi+1e-11,(n+.5)*np.pi)/X for n in range(1,5)])
chi=np.arctanh(vinf*y); chiy=vinf/(1-(vinf*y)**2)
logs=.5*np.log1p(-(vinf*y)**2); logsy=-(vinf**2)*y/(1-(vinf*y)**2)
shapes=[]; dys=[]
for k in ks:
    F=np.zeros_like(y); Fx=np.zeros_like(y); c=chi[1:]
    F[1:]=k*np.cos(k*c)-np.sin(k*c)/np.tanh(c)
    Fx[1:]=-k*k*np.sin(k*c)-k*np.cos(k*c)/np.tanh(c)+np.sin(k*c)/np.sinh(c)**2
    norm=np.sqrt(simpson(F*F*chiy,x=y)); F/=norm; Fx/=norm
    phase=np.exp(-1j*k*logs)
    shapes.append(F*phase); dys.append((Fx*chiy-1j*k*logsy*F)*phase)
shapes=np.array(shapes); dys=np.array(dys)
C=[]
for T,z in zip(Ts,sol.y.T):
    a0,vv,f,g,fy=unpack(z)
    phase=np.exp(-1j*ks*T)[:,None]; hh=shapes*phase; hy=dys*phase
    Rht=-1j*ks[:,None]*a0*hh-vv*y*hy
    C.append(simpson(hh.conj()*g-f*Rht.conj(),x=y,axis=1))
C=np.array(C); scale=np.linalg.norm(C[-1]); assert scale>1e-5
windows=(3,4,5,6) if Tmax==7 else (1,2,3)
dr=[np.max(np.linalg.norm(C[(Ts>=s)&(Ts<=s+1)]-C[np.argmin(abs(Ts-s))],axis=1))/scale for s in windows]
return np.array([max(abs(Hs/H-1)),ledger,violation,min(J/J[0]),J[-1]/J[0],np.exp(-integ[-1]),*dr,scale]),C[-1]
~~~
Primary cases (v0,E0,coeff,p)=(.2,.08,[1],3),(.35,.2,[1],3). For each N=320,640 with Tmax=7, a,ca and b,cb respectively; assert b[0]<a[0] and b[0]<.0004, b[1]<.002 and b[2]<.002 and b[3]>0, b[9]<b[6] and norm(ca-cb)/norm(cb)<.05. Primary rows fine:
0 [1.02263260e-5,1.02743898e-4,0,.452897534,.452897534,.177504426,.605427507,.270085927,.0996797358,.0428355207,.599413694]
1 [3.44949895e-5,6.64065347e-5,0,.501224350,.501224350,.100275627,.371377906,.151730664,.0609431884,.0282597701,.753935627]
Controls with v0=.35,E0=.2,Tmax=4, coeff,p=([1],4),([1],5),([1,*np.random.default_rng(152).uniform(-.7,.7,3)],3), N=80,160. Assert b[0]<a[0] and b[3]>0 and b[1]<a[1]. Fine rows:
0 [5.88548311e-4,4.31317011e-4,1.05691185e-4,.511076946,.511076946,.106175891,1.67436312,1.02889943,.395807281,.745641422]
1 [6.68328250e-4,5.05137330e-4,2.29661573e-4,.509100998,.509100998,.102900480,1.72380936,1.09256645,.424708887,.743686083]
2 [5.93808053e-4,4.27416596e-4,1.38113380e-4,.512503152,.512503152,.108756654,1.64287385,1.01404988,.389149694,.746227257]

RESUME HERE: two-sided half-exponent bound and fixed-mode coefficient convergence conditional on smooth TE solution. Need establish full scattering or explicit counterexample via uniform high-frequency energy/tightness; alternatively test how conformal scaling breaks under a physical wall with tension or finite conductivity. No fundamental RH-specific physical law, no universal arithmetic spectrum. Manager should independently audit signs and residual bound. P1/G1 OPEN.
