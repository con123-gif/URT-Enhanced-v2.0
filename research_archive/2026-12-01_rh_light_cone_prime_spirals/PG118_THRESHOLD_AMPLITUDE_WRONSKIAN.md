# P-G118 — Threshold massive amplitude: reciprocal Wronskian lift and boundary correction
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for conditional analytic result and finite model numerical experiment. Native infinite-domain envelope, nonzero-frequency lift and P1/G1 OPEN. Internal manager handoff; no notification.

Preflight: AGENTS, RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL and CONTINUITY_PROTOCOL inspected (long records excerpts); latest CI summary retrieved (old archive sweep includes 1 assertion failure, 304 errors, 6 timeouts in historical latest statuses; no new regression reported there; not this calculation). Live BOARD M118, PRIME_GEOMETRY, PG97 background, PG117 exact commit cf0f56b4c25365a2205d03388dfeb878a6bc8786 and PG116 commit d1f7c2db9431f335b6ac3598278a9c71b9b39d12 inspected. Prior PG115 one-way prescribed-wave tail, PG116 local-vs-remote sensitivity, PG117 reciprocal continuum impedance conditional contraction. This is a separate remote amplitude lift, not another local impedance sweep. Earlier full conversation and exhaustive archive not recovered. No prior files, protected workflows, physical gates, schedules or manager board altered.

## Analytic result at exact massive threshold
Use PG117 notation and dimensionless x=log r, m=N=3, k=0, w=1. Let q=(g,j,h), p=A q_x+Bq, E=D-D0 as in PG117. Suppose an infinite native background solves the PG97 equations with f,v=O(r^-3), a,b=O(r^-4), where v=f_x and b=a_x. These are hypotheses, not verified infinite-domain estimates. The explicit background equation gives v_x=O(r^-3), since A is bounded below on a sufficiently distant tail. In the PG117 coefficients, I-id=O(r^-4), B=O(r^-3), B_gh,x=O(r^-3); C-C0 (called C in PG117 code) is O(r^-2) including bounded power/random scalar pin of order r^-2. The off-diagonal scalar coefficients C_hg,C_hj=O(r^-3), and the scalar diagonal correction C_hh=O(r^-2). For real frequencies in a fixed bounded interval adjacent to threshold, D0=O(r) follows from small- and large-argument Hankel asymptotics and continuity with no positive-real zeros. Thus PG117 S,J=O(r^-2), and I bounded. This derives the *order* of its hypotheses from explicit background tail orders, not its sampled numerical constants. With any finite envelope constants, choose sufficiently large r0 for its contraction; extending to smaller r0 requires a separate non-singular interior matching. The numerical r0=24 is not a proven such radius.

Assume PG117 small outgoing impedance solution E=O(r^-2) exists, with patched solutions E_R uniformly O(r^-2) and uniform difference O(R^-2) on r0<=r<=R. At threshold solve the exact reciprocal first-order equation
q_x=(D0+L)q, L=J+I E=O(r^-2),
with fixed q(r0)=d. Here no prescribed independent massless incident field. The corresponding vacuum forward propagator F(r,s) has norm <= C (s/r)^1/2 for r>=s>=r0: for the massless orders 0,6 this follows from |H_l(r)| asymptotic to sqrt(2/pi r) and nonvanishing on compact positive intervals; for the massive threshold order 3 the ratio is exactly (s/r)^3. Weighted variation of constants and Gronwall on x give ||q(r)||<= C_d r^-1/2, uniformly also for q_R, since integral ||L|| dx converges. The third row variation uses the sharper threshold ratio (s/r)^3 and forcing Lq=O(r^-5/2), giving h=O(r^-5/2) uniformly, without imposing its final asymptotic by hand.

Since A_hh=1, B has zero third row, and only B_gh is nonzero in its third column, the canonical second equation gives
h_xx-m^2 h = C_hg g + C_hj j + C_hh h + B_gh g_x
where C denotes corrections to C0. Define
W=r^m(h_x-m h), Z=W-r^m B_gh g.
Direct differentiation yields the exact identity
Z_x=r^m[(C_hg-B_gh,x-m B_gh)g+C_hj j+C_hh h].
For m=3, the first two products are O(r^-1/2) in x and the third O(r^-3/2). Hence Z has a finite limit, with |Z(infty)-Z(R)|=O(R^-1/2). Also r^m B_gh g=O(r^-1/2), so W has the same limit. Solving the first-order equation for h and eliminating the growing solution using the already proved h bound gives
h(r)=-r^m integral_r^infty s^(-2m) W(s) ds/s,
A_inf=lim r^m h(r)=-Z(infty)/(2m), h=A_inf r^-m+O(r^(-m-1/2)).
This is a true threshold-amplitude result *conditional on the background and small-impedance hypotheses*, for arbitrary finite prescribed boundary data. It has no arithmetic input.

The patched result also converges under these assumptions: weighted variation of constants with L_R-L=O(R^-2) yields sup_(r0<=r<=R) r^(1/2)||q_R-q||=O(R^-2 log(R/r0)); apply the same Gronwall bound to the inhomogeneous difference equation. At r0, W_R-W=O(R^-2), since displacement fixed and derivative difference controlled by impedance. Integrating the Z identity gives corrected Z_R(R)-Z(R)=O(R^-3/2 log R): the off-diagonal coefficient integrals are bounded, while for the scalar diagonal it suffices to use the cruder difference bound, giving integral O(R^1/2). Thus the corrected patched estimator -Z_R(R)/(2m) converges to A_inf with O(R^-1/2) conditional error. The raw patched coefficient R^m h_R(R)=-W_R(R)/(2m) differs from corrected estimator by -R^m B_gh(R)g_R(R)/(2m), also O(R^-1/2) conditionally. The correction removes a known oscillatory boundary term, not an assumed improvement in the asymptotic exponent. This establishes an exact-threshold lift separately from the local traction convergence. No claim that k>0 normalized outgoing amplitude limit commutes with R->infty; that requires separate uniform frequency estimates. Nor is the native infinite-plane solution or its numerical constants certified.

Physical measurement: impose three calibrated boundary displacements separately at r0, measure complex field and conjugate massive traction h_x at R, and infer -[r^m(h_x-mh-B_gh g)]/(2m). Calibrate B_gh independently from background derivative. At threshold massive flux is zero; this is a near-field multipole amplitude diagnostic, not outgoing massive power. Compare vacuum (cross conversion identically zero), bounded power pin and random scalar pin. Units r dimensionless, h in field units; convert r^m to (physical radius/ell)^m. No zeta/prime spectrum or RH amplitudes encoded.

## Local executed receipt
Python NumPy SciPy, OPENBLAS_NUM_THREADS=1. One PG97 BVP at N=3,lambda=.7, inner=-12, outer parameter 768 (BVP endpoint 1536); PG117 coefficient and Riccati formulas at k=0. Backward dense-output E solve, then forward q solve with three independent unit displacement columns and three integrated Z rows; no independently prescribed massless waves. 11 complete paired integrations (22 ODE integrations), 288932 RHS evaluations; four additional native paired replays (8 integrations, 44014 RHS evaluations) printed corrected amplitude rows. DOP853 tolerance 2e-10, refined 2e-12; absolute tolerance 1e-4 times relative. All patch endpoint and integrated identity assertions passed. Maximum normalized finite identity discrepancy 6.63e-11 (full row norm dominated by scalar diagonal; not cross-channel relative precision), full-row fine/coarse discrepancy 7.56e-11. Cross-column absolute refinement discrepancy ~1e-6. Vacuum cross amplitude zero, vacuum scalar amplitude 13824=24^3.

Native raw and corrected threshold coefficients for massless boundary columns g,j (complex; scalar column omitted):
R48 raw (-17.2924+90.5140i, 5.83005+4.24985i); corrected (.129406+23.1052i,-7.16681+1.34351i).
R96 raw (46.8816+.929777i,-8.88594-9.27325i); corrected (5.49510+25.3661i,-1.44570+2.55378i).
R192 raw (16.9104+55.5448i,7.44082-2.83313i); corrected (3.94746+24.6841i,-3.00501+1.87576i).
R384 raw (3.17735+.805146i,-11.0463+2.14000i); corrected (4.53064+24.2365i,-2.42185+1.42799i).
At R384, along the SAME native solution, the difference of raw W-based estimates at r192 and r384 is 59.5949 in row norm, while corrected difference is 1.03973 (factor ~57). This is not a rigorous infinite-tail numerical error bound or independent validation. Corrected cross estimates across separate patches still vary and are not monotone. Power/random R384 raw g,j approximately (3.17636+.800061i,-11.0457+2.13967i) and (3.17641+.800293i,-11.0457+2.13969i); scalar pin changes little in this model. Raw row changes are masked by diagonal of ~13823.6; report cross columns separately. No fitted correction, but investigator-selected background, m, pin, boundary data, radii and tolerances. No interval enclosure, independent replay, lab validation, or full finite-frequency threshold limit. This is ordinary reciprocal wave physics; no new fundamental RH-related physical law.

## Reproduction delta
Run PG97 background function and PG117 coeff,d0,pieces unchanged at k=0, with their same imports, U, sol, random coefficients. Replace PG117 run/direct/sweeps by the following executed algorithm (reformatted with the PG117 signatures; consolidated delta not independently rerun).
~~~python
def run118(R,pin,tol):
    r0=24.;m=3
    def rhs(r,y):
        E=y.reshape(3,3);D,I,J,S=pieces(r,0,pin)
        return ((S-D@E-E@D-J.T@E-E@J-E@I@E)/r).ravel()
    res=solve_ivp(rhs,[R,r0],np.zeros(9,complex),rtol=tol,atol=tol*1e-4,method='DOP853',dense_output=True)
    assert res.success
    def extra(r):
        a,B,C=coeff(r,0,pin)
        if pin=='vac': bx=0.
        else:
            f,v,aa,b=sol.sol(np.log(r));vx=sol.sol(np.log(r),1)[1]
            bx=-2*np.exp(-2*aa)*(vx-2*b*v)
        return B,C,bx
    def qr(r,y):
        q=y[:9].reshape(3,3);D,I,J,S=pieces(r,0,pin)
        B,C,bx=extra(r);E=res.sol(r).reshape(3,3)
        qx=(D+J+I@E)@q
        L=(C[2,0]-bx-m*B[0,2])*q[0]+C[2,1]*q[1]+C[2,2]*q[2]
        return np.r_[qx.ravel()/r,r**(m-1)*L]
    qs=solve_ivp(qr,[r0,R],np.r_[np.eye(3).ravel(),np.zeros(3)].astype(complex),rtol=tol,atol=tol*1e-4,method='DOP853',dense_output=True)
    assert qs.success
    def meas(r):
        y=qs.sol(r);q=y[:9].reshape(3,3);D,I,J,S=pieces(r,0,pin)
        B,C,bx=extra(r);E=res.sol(r).reshape(3,3)
        qx=(D+J+I@E)@q
        return q,r**m*(qx[2]-m*q[2]),r**m*B[0,2]*q[0],y[9:]
    q,w,c,j=meas(R);q0,w0,c0,j0=meas(r0)
    amp=R**m*q[2];assert norm(amp+w/(2*m))<1e-7
    expected=-(w0-c0+c+j)/(2*m)
    err=norm(amp-expected)/max(1,norm(amp));assert err<2e-6
    cuts=[]
    for x in [48,96,192]:
        if x<=R:
            _,ww,cc,_=meas(x)
            cuts.append((x,norm((ww-cc)-(w-c))/(2*m),norm(ww-w)/(2*m)))
    print(pin,R,tol,amp,-(w-c)/(2*m),err,cuts,res.nfev+qs.nfev)
    return amp,err,res.nfev+qs.nfev
data={};counts=0
for pin in ['none','power','random','vac']:
    for R in ([48,96,192,384] if pin=='none' else [96,384]):
        a,e,n=run118(R,pin,2e-10);data[pin,R]=a;counts+=n
a,e,n=run118(384,'none',2e-12);counts+=n
assert norm(a-data['none',384])/norm(a)<1e-6
assert norm(data['vac',384][:2])<1e-8
print('total nfev',counts)
for R in [48,96,192,384]:run118(R,'none',2e-10)
~~~

RESUME HERE: manager audit conditional background orders, weighted propagator and integrated-by-parts Wronskian lift. Next concrete problem is uniform small-k finite-frequency version: construct a scalar Hankel/Wronskian dual receiver whose normalized derivative term can be integrated by parts uniformly and determine whether the amplitude and threshold limits commute. Native background tail orders still require independent proof, e.g. asymptotic stable manifold with actual BVP matching; do not promote sampled envelopes. No routine user notification.
