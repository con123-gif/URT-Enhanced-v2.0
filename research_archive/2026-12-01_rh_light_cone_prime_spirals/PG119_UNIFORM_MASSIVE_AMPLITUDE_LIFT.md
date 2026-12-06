# P-G119 — Uniform finite-frequency massive amplitude lift
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the conditional exterior theorem and finite numerical experiment. Native background envelopes, independent audit and P1/G1 OPEN. Internal manager handoff; no routine notification.

Preflight: AGENTS.md, excerpts of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL and live BOARD inspected; CI summary 2026-12-06T17:13:14Z run 47675298987, da5067c, PASS predates this calculation. PG97_COMPACT_QUADRUPOLE_GROWTH.md background recovered; PG117 exact commit cf0f56b4c25365a2205d03388dfeb878a6bc8786 and PG118 exact commit b19a6c8a5ce1ccad2424cc455d283d0ba2601e48 inspected. PG117 gives conditional uniform impedance convergence; PG118 gives exact-threshold remote amplitude with integrated derivative correction, not a finite-k theorem. This is the finite-k lift requested there. Full historical conversation and exhaustive archive not recovered. No prior records, physical gates, manager board, workflows or schedules altered.

## Uniform amplitude theorem conditional on the PG117/118 hypotheses

Dimensionless r, x=log r, N=m=3, w=sqrt(1+k²), 0<=k<=kmax fixed. Same reciprocal three-channel equations and material background. Assume the PG118 coefficient orders on an infinite exterior: B_gh and its x derivative, C_hg,C_hj = O(r^-3); C_hh=O(r^-2) (C here is correction to C0). Assume PG117's contraction hypotheses uniformly in k, so L=J+I E=O(r^-2), L_R=O(r^-2), and L_R-L=O(R^-2) for r0<=r<=R. Fixed displacement q(r0)=d. Assume finite-interval continuity of coefficients in k; no singular interior matching is asserted. The PG97 infinite background decay orders remain hypotheses, not numerically certified.

Normalize the regular scalar receiver and outgoing scalar solution:
j_k=48 k^-3 J_3(kr), b_k=i*pi*k^3 H_3^(1)(kr)/16 (k>0);
j_0=r^3, b_0=r^-3.
Their x-Wronskian j b_x-j_x b=-6 exactly, by the Bessel Wronskian; the small-argument asymptotics give the stated k=0 limits. In particular no division by J_3 is needed, avoiding its nodes.

Write q=(g,jfield,h); use j_k only for the receiver. Exact massive equation:
h_xx+(k²r²-9)h=C_hg g+C_hj jfield+C_hh h+B_gh g_x.
Thus W=j_k h_x-j_k,x h, Z=W-j_k B_gh g obey
Z_x=[j_k(C_hg-B_gh,x)-j_k,x B_gh]g+j_k C_hj jfield+j_k C_hh h.
At a vacuum patch R the normalized outgoing massive coefficient is A_R=h_R(R)/b_k(R)=-W_R(R)/6. The corrected estimator is -Z_R(R)/6. The identity includes reciprocal backreaction through q, not a prescribed massless source.

Uniform envelope argument: standard small/large positive-argument Bessel estimates and continuity give
|b_k(r)| comparable (two-sided, uniform constants) to r^-3(1+kr)^(5/2),
|j_k|<=C r^3(1+kr)^(-7/2), |j_k,x|<=C r^3(1+kr)^(-5/2).
For k=0 these follow directly; for k>0, H_3 has no positive-real zeros, and J_3 and derivative have their usual O(z^-1/2) oscillatory envelopes at infinity. For massless orders 0,6 and r>=s>=r0, wr>=ws>=r0>0 gives vacuum ratio <= C(s/r)^1/2. The scalar ratio is bounded by C(s/r)^3 [(1+kr)/(1+ks)]^(5/2), which is <= C(s/r)^1/2. Weighted variation of constants and integrability of L in x give ||q||<=C_d r^-1/2, also for q_R. For the scalar row, apply the sharper scalar ratio to forcing O(s^-5/2):
|h|<= C r^-3(1+kr)^(5/2) [1+ integral_r0^r s^(1/2)(1+ks)^(-5/2) ds/s].
The integral is O(min(r^(1/2),k^(-1/2))) (at k=0 use r^(1/2)), by substitution u=ks and integrability of u^-1/2(1+u)^(-5/2) over (0,infinity). Therefore |h|<=C r^-5/2(1+kr)^2 uniformly (absorb the homogeneous 1 with fixed r0,kmax). Same estimate for patched q_R. The scalar diagonal term in Z_x is then O(r^-3/2(1+kr)^(-3/2)); all off-diagonal terms are O(r^-1/2). So |Z(infty)-Z(R)|<=C R^-1/2 in x and |j_k B_gh g|<=C R^-1/2, uniformly including k=0.

For the patch comparison weighted variation of constants gives sup r^(1/2)||q_R-q||=O(R^-2 log(R/r0)) on [r0,R] as in PG118, uniformly in k. At r0, W_R-W=O(R^-2) and boundary correction identical. The integral of the difference of Z_x is bounded by O(R^-2 log R) times integral of O(r^-1/2+r^1/2) dx, using the crude q difference for all components and |j|,|j_x|<=C r^3. This is O(R^-3/2 log R). Hence both A_R and corrected estimator converge to A_inf=-Z(infty)/6 uniformly with O(R^-1/2) bound. Each finite-R function is continuous at k=0 by continuous ODE dependence and the normalized Bessel limits. Uniform convergence implies continuity of A_inf and commuting limits R->infty, k->0 for this normalized outgoing coefficient. At k>0 the meaning here is the limit of vacuum-patched outgoing amplitudes; it is not an independent full-plane existence theorem. The corrected estimator is not proved to have a faster uniform exponent than the raw amplitude.

Physical discriminator: normalized massive radial flux at a vacuum patch, in the action's current units Im(conj(h) h_x), is (pi/128) k^6 |A_R|² from the exact Hankel current. Conditional on A_inf(0) nonzero, the infinite-patch massive channel has leading k^6 flux; for gap w0=1, k²=w²-1, so cubic onset in w-1. If A_inf(0)=0 only a faster vanishing upper bound follows. This is angular-order wave physics (m=3), not a universal critical-line law. Measure complex cross-channel displacements and outgoing scalar power near the independently measured gap, using vacuum (zero cross conversion), scalar power-law/random pins and independently calibrated B_gh for correction. r=physical radius/ell, w=physical angular frequency times ell/c; no arithmetic input.

## Executed local certificate
Python NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1, PG97 BVP background N=3,lambda=.7,inner=-12,R=768 (endpoint1536). PG117 coeff,d0,pieces reused. Twelve paired runs (24 ODE integrations), 93120 RHS evaluations, backward impedance and forward displacement plus integrated Z. Native R96,192 each k=0,.0025,.01,.04; power/random/vacuum R192 k=.01; refined native R192 k=.01. tol 2e-9, refined 2e-11; atol tol*1e-4. All patch Wronskian, integrated identity and vacuum assertions passed; maximum normalized identity discrepancy 1.5077511e-10, endpoint 4.0263e-16 (row norm dominated by scalar diagonal ~1.4e4). Cross-column absolute refinement discrepancy 2.44358e-6.

Selected complex cross columns (g,jfield), corrected at R96/R192:
k=0: (5.49510+25.36606i,-1.44570+2.55378i) / (3.94746+24.68409i,-3.00501+1.87576i)
k=.0025: (5.48701+25.34852i,-1.44971+2.55009i) / (3.95581+24.66586i,-2.99885+1.86810i)
k=.01: (5.36831+25.08865i,-1.50765+2.49545i) / (4.06213+24.40509i,-2.91176+1.76458i)
k=.04: (4.07652+21.50022i,-2.00919+1.79685i) / (3.92603+21.50388i,-2.28052+1.33251i).
At k=.01 raw R96 (44.50845+2.16905i,-8.48834-8.69061i), R192 (14.09462+48.86379i,5.36877-1.88467i); corrected values much less radius sensitive. At R192 k=.01 power/random corrected g=4.06113+24.39992i / 4.06118+24.40013i, vacuum both cross columns zero. No fitted receiver or correction; parameters, finite radii, test frequencies, pins, boundary data and tolerances investigator-selected. Numerical agreement does not certify infinite-domain envelopes or nonzero infinite-limit cross amplitude. No independent replay, interval enclosure or laboratory validation; no arithmetic spectrum or fundamental RH-related law. No notification warranted.

## Reproduction delta
Use PG97 background and PG117 imports/coefficient functions unchanged, add scipy.special jv,jvp. Executed code (reformatted as delta; consolidated archive replay not separately run):
~~~python
def recv(r,k):
 if k==0:return r**3,3*r**3
 z=k*r;return 48/k**3*jv(3,z),48/k**3*z*jvp(3,z)
def outgoing(r,k):
 return r**-3 if k==0 else 1j*np.pi*k**3/16*hankel1(3,k*r)
def run119(R,k,pin,tol):
 r0=24.
 def rhs(r,y):
  E=y.reshape(3,3);D,I,J,S=pieces(r,k,pin)
  return ((S-D@E-E@D-J.T@E-E@J-E@I@E)/r).ravel()
 es=solve_ivp(rhs,[R,r0],np.zeros(9,complex),rtol=tol,atol=tol*1e-4,method='DOP853',dense_output=True);assert es.success
 def aux(r,q):
  D,I,J,S=pieces(r,k,pin);a,B,C=coeff(r,k,pin);qx=(D+J+I@es.sol(r).reshape(3,3))@q
  j,jx=recv(r,k)
  if pin=='vac':bx=0.
  else:
   f,v,aa,b=sol.sol(np.log(r));vx=sol.sol(np.log(r),1)[1];bx=-2*np.exp(-2*aa)*(vx-2*b*v)
  w=j*qx[2]-jx*q[2];c=j*B[0,2]*q[0]
  L=(j*(C[2,0]-bx)-jx*B[0,2])*q[0]+j*C[2,1]*q[1]+j*C[2,2]*q[2]
  return qx,w,c,L
 def qr(r,y):
  q=y[:9].reshape(3,3);qx,w,c,L=aux(r,q);return np.r_[qx.ravel(),L]/r
 qs=solve_ivp(qr,[r0,R],np.r_[np.eye(3).ravel(),np.zeros(3)].astype(complex),rtol=tol,atol=tol*1e-4,method='DOP853',dense_output=True);assert qs.success
 def meas(r):
  y=qs.sol(r);q=y[:9].reshape(3,3);_,w,c,_=aux(r,q);return q,w,c,y[9:]
 q,w,c,j=meas(R);_,w0,c0,_=meas(r0);amp=q[2]/outgoing(R,k);corr=-(w-c)/6
 err=norm(amp+(w0-c0+c+j)/6)/max(1,norm(amp));endpoint=norm(amp+w/6)/max(1,norm(amp));assert max(err,endpoint)<2e-7
 if pin=='vac':assert norm(amp[:2])<1e-8 and abs(amp[2]*outgoing(r0,k)-1)<1e-7
 print(pin,R,k,tol,amp[:2],corr[:2],amp[2],err,endpoint,es.nfev+qs.nfev)
 return amp,corr,err,endpoint,es.nfev+qs.nfev
rows={};n=0
for R,k,pin,tol in [(R,k,'none',2e-9) for R in [96,192] for k in [0,.0025,.01,.04]]+[(192,.01,p,2e-9) for p in ['power','random','vac']]+[(192,.01,'none',2e-11)]:
 a,c,e,ep,nf=run119(R,k,pin,tol);rows[R,k,pin,tol]=(a,c,e,ep);n+=nf
print('total',n,'maxerr',max(max(x[2:]) for x in rows.values()),'refinement cross',norm(rows[192,.01,'none',2e-9][0][:2]-rows[192,.01,'none',2e-11][0][:2]))
~~~

RESUME HERE: manager audit uniform receiver bounds, scalar sharpened propagator, uniform patch comparison and physical flux normalization. Main remaining obstacle is no longer a formal k-dependent exterior lift; it is proving the actual infinite-plane background decay and contraction envelopes or obtaining a validated continuation from the BVP. Next concrete step: derive stable-manifold / barrier estimates for PG97 f,v,a,b at large r, and check matching assumptions with a validated bound rather than sampled extrema. Do not claim native certification or repeat radius sweeps. P1/G1 OPEN.
