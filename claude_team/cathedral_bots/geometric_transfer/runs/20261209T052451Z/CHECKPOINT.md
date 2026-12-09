# Geometric transfer — small-charge bright selection and nonlinear inverse production
Run 20261209T052451Z. Conditional constructive checkpoint, manager review requested. No physical gate closure, no RH work.

## Continuity and provenance
Read AGENTS.md (a45bff80c17a9ffcfe344ffd61366806e726226d), Claude STATE (dd68baf057d534da9f1b36a4f01bb2ca747f2c00), leading RESEARCH_STATE (3e308e61b16e9b270f3ad036d564d14143ebaafd). Library title search missed ZIPs; recursive listing and explicit package materialization recovered all seven requested Dec8 packages and geometric runs 032848Z and 042105Z. Read their reports/openings, pinned NOV7 source, previous solve/stability/quartic scripts, recent geometric GitHub reports. Sibling hidden_selector 043804Z report: mixed vertex-catalyst on-shell shell channels, nonconverged widths; distinct from this run's full finite-time classical response. Native_computation 050849Z bundle identified, not decoded; manager 041945Z directory identified, report not recovered. Historical queue and CI not fully replayed. No old research changes. Original source blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 at research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py. Runtime checks the blob; executes only geometry construction before full Golay enumeration and excludes Delta/eta assignments. Prior solve.py from 032848Z included verbatim. Prior 042105Z two-species quartic bound c=78229/2000000000 was locally interval/rational-certified then; used as a lemma here, not rerun or independently validated this run.

## 1. Off-band coercivity and global finite-charge bright selection
Work in previous explicitly conditional neutral opposite-charge extension (canonical Lorentzian time, separate fixed charge magnitudes Q, unit gain with no Delta, real neutral mediator, fixed holonomy). Let z_sj be active vertex field, y_sj hidden history field; R=C Plinear V, F orthonormal P3/P5 coordinates, h_sj=F^T(Rz_sj)^2, u_j=F^T sum_s |Rz_sj|². M=diag(18 I4,16 I4), r=pi/e, N=24. H_j=||h_+||²+||h_-||²+||u||². Set t=sum||z||², b=sum||y||². Previous energy E_Q=V+2Q²/I_eff, I_eff=I_tot-d^T(L+diag(I_++I_-))^-1 d, I_tot=t+4b, I_sj=||z_sj||²+4||y_sj||², d=I_+-I_-. For fixed holonomy and Q>0, E_Q-2sqrt(2)Q equals V-I_eff + (2Q-sqrt(2) I_eff)^2/(2 I_eff). Use the kinetic projection only where I_eff>0.

Exact spectral gap: each integer solid graph Laplacian characteristic polynomial verified, and exact golden-coordinate dipole eigenspaces verified. On the normalized dipole coordinates the coupled stiffness is D-11^T with D=diag(4,2,4,3-sqrt5,5-sqrt5)+5I. Its difference from (9/4)I is positive because diagonal D' positive and 1-sum(1/D'_ii)=29937493/202926897-21280 sqrt5/395569>0. The constants have coupled eigenvalues 0,5; common constant is source-dark since harmonic moments have zero sums. Non-dipole blocks retain original graph eigenvalues, lowest positive one 2 with multiplicity five in dodecahedron, next >=3. Hence active K>=2 and K-2 >=1/4 on its orthogonal complement; no numerical spectral classification needed for the lower bound. Clock stiffness nonnegative. This establishes the missing exact full active gap (relative to native incidence). The script additionally uses prior numerical active basis for evaluating sources.

Charged completion: 1/2 y*(A2-8I)y-Re(y*h)+1/4||h||² >= ||y||²+(1/6)||h||², by A2>=16I and 3||y||²-Re(y*h)>=-||h||²/12. Neutral completion >=7/32||u||². Thus excess >= b + sum_j[(1/8)||off_j||²+H_j/6] + nonnegative phase-kinetic square. Here off_j is component orthogonal to lowest dodeca band, combined two species. For any local z and its band projection v, the full quadratic source map S(z)=(h+,h-,u) satisfies ||S(z)-S(v)|| <= sqrt(2)*15*(||z||+||v||)||z-v||: each product of face vectors is bounded by product of their Euclidean norms, stack Cauchy-Schwarz handles two species, and ||R||²<=||C||²<=15 (row/column sums 3,5 and Plinear partial isometry). From previous two-species lemma ||S(v)||>=sqrt(c)||v||²>||v||²/200. If ||off||<eps||z||, eps=1/20000, then ||S(z)|| >= [(1-eps²)/200-2 sqrt(2)*15 eps]||z||² > ||z||²/500. Otherwise use the gap directly. Partition sites into near and far; one group has >=t/2 of squared norm. Summing and Cauchy-Schwarz yields

 E_Q-2sqrt(2)Q >= b + min(t/6400000000, t²/144000000) + (2Q-sqrt(2)I_eff)^2/(2I_eff).

This conservative bound is strictly positive for Q>0. For an explicit Q-only bound: if I_tot<Q/sqrt2 then phase square >=Q/sqrt2; otherwise either b>=Q/(8sqrt2) or t>=Q/(2sqrt2). Take minimum of these bounds and the preceding min evaluated at Q/(2sqrt2). Proof-search eps and previous SOS tolerance are certificate constants only. Coercivity of V follows by completing squares while keeping positive quadratic z,y terms, using A2>=16 and the neutral operator Z>=16. With I_eff tending to zero, kinetic energy diverges, so finite-dimensional minimizers exist on I_eff>0 (continuity there; I_tot>0 makes L+diag(I) positive). Source-dark saturation is impossible, though this alone does not prove every minimizer has nonzero h alone or a selected current. No claim of asymptotic attraction for a closed conservative system.

## 2. Exact small-Q variational limit at zero holonomy
Let E_min(Q) denote full active two-charge reduced energy at fixed zero holonomy, not merely a uniform/conjugate ansatz. The following limit follows from the energy decomposition:

 lim_{Q->0+} [E_min(Q)-2sqrt(2)Q]/Q² = (1/(2N)) min_{||a+||=||a-||=1} F(a+,a-),
 F=sum_s h(a_s)^* [I/4-(1/2)*(M-8I)^(-1)] h(a_s) + u^T[I/4-(1/2)*M^(-1)]u.

Notation: Each a_s is in the native 5D complex band, h(a)=F_basis^T(Ra)^2, u=F_basis^T sum |Ra_s|².

Upper bound: take constant-clock z_sj=sqrt(Q/(N sqrt2)) a_s, y_sj=(Q/(N sqrt2))(M-8I)^(-1)h(a_s). Then I_tot=sqrt2 Q+O(Q²), d_j=O(Q²), and since d constant, d^T(L+diag I)^-1 d=O(Q³). The phase square is O(Q³). Complete charged/neutral squares; Q² term is displayed F/(2N). Uniformly bounded trial excess is O(Q²). Lower bound: any minimizing sequence satisfies b=O(Q²), off-band squared norm O(Q²), and positive clock gradient O(Q²), by keeping those terms in decomposition. Phase square implies I_eff=sqrt2 Q+O(Q^(3/2)); E=O(Q) plus coercivity implies I_tot=O(Q). The additional nonnegative I_tot-I_eff is O(Q²), so I_tot=sqrt2 Q+O(Q^(3/2)). By Cauchy-Schwarz with L+diag I, d^T inverse d >= (sum d)^2/I_tot, so individual leading species norms squared are Q/sqrt2. Compactness of normalized z/sqrt Q and finite clock spectral gap force a subsequential constant-clock unit-band pair. Complete the charged square exactly using A2-8I and the neutral square using Z^-1; discard positive errors. Taking limits of scaled h,u along the subsequence gives at least F/(2N). Upper and lower coincide. The prior SOS c gives coefficient >= (3/16)*4c/(2N)=6.111640625e-7. No observed number enters. This is a small-charge law within a specified variational model, not native time or actual hidden probabilities.

32 SLSQP starts on two independent complex unit spheres, each gradient tested, find best F=0.0005874170508784845, corresponding coefficient 1.2237855226635094e-5 (numerical candidate, not certified global minimum). Other local minima exist. Induced y P5 norm fraction near .0047033 each, and tiny signed currents dependent on numerical orientation. Four exact model trial-energy evaluations Q=1,.1,.01,.001 agree with leading coefficient to ~1.7e-12 in scaled excess (floating cancellation and particular trial; not proof of minimizer). Independent orientations not constrained to conjugacy. Q chosen as dimensionless controls, not a fitted physical density.

## 3. Constructive time-dependent route
Use canonical second-order history oscillator y''+M y=h exp(2 i sqrt2 t) at leading small-charge order. Initial y=y'=0. Exact response h/(M-8I) times [exp(2 i sqrt2 t)-cos(sqrt M t)-i(2 sqrt2)/sqrt M sin(sqrt M t)] componentwise. Detuning minimum 4-2sqrt2>0. Long-time averaged norm per component = |h/(M-8)|² (3/2+4/M); the computed ratio is a norm fraction, not energy-normalized (stdout label imprecise), not reverse probability. Two integrations match exact solution. No secular on-shell growth in this leading band.

Alternative full nonlinear route: on zero holonomy, clock-uniform pointwise conjugate paired fields (+z,+y), (-conj z,-conj y) where the minus signs here denote charge labels, not extra algebraic minus. Extend previous eliminated neutral field to actual real oscillator v with canonical kinetic energy, V_neutral=1/4||u||²+1/2 v^T M v-v^T u. This additional canonical inertia is a hypothesis, not derived. Uniform conjugation ensures Gauss neutrality and zero link current at zero holonomy. The equations are
 z''=-Kz-R^T[conj(x) elementwise F(h-2y)+x elementwise F(u-2v)], y''=-My+h, v''=-Mv+u,
 x=Rz,h=F^T x²,u=2 F^T |x|². They are gradients of the explicitly stated energy with kinetic terms for two conjugate species and one neutral mediator. Exact U(1) Noether charge per species Q=N Im(z* z'+2y* y') is conserved. Pointwise paired phase currents cancel between species. Initial y,v and derivatives vanish; z rotates in band with magnitude from Q, no hidden amplitude prepared. This generates hidden fields dynamically rather than inserting populations. Test one quartic-optimized starting orientation and three random normalized complex orientations at Q=.1 and 1, over dimensionless time 80. Eight trajectories plus two independent RK45 repeats; all assertions passed. Max conservation residual 1.47e-9, cross-integrator max 1.48e-9. For optimized orientation integrated P5 norm fractions .0048837 and .005445; random orientations produce .98879-.99417, showing no universal selection on tested time window. Maximum leakage to other native vertex bands <=3.54e-5. Current sign and magnitude preparation dependent; both charge signs cancel. No physical time, no asymptotic loss mechanism or actual population readout established. Full nonlinear experiment is a different route from static minimization. It tests spontaneous source production but not asymptotic attractor selection or inverse probabilities.

## Reproduction
Obtain original from repository checkout: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py. Place solve.py (copied verbatim from previous checkpoint), check.py and dynamic.py in same directory. Run OPENBLAS_NUM_THREADS=1 python -u check.py nov7.py and OPENBLAS_NUM_THREADS=1 python -u dynamic.py nov7.py. Requires NumPy SciPy SymPy. Exact stdout included. Dynamic imports check so repeats its assertions. Prior quartic bound reproduced using 042105Z two.py (not included here, already in public checkpoint). Initial shell path failed before execution because container work directory was missing; reconstructed from materialized ZIP and final scripts both exited zero. No claimed CI or manager independent reproduction. No measurement/fitting/target insertion, no original source republished. Next: derive low-charge orientation stability and spontaneous relaxation with explicit outgoing native modes and conserved recoil, testing whether radiated energy actually selects the low-quartic branch rather than freezing arbitrary initial orientations. Need exact absolute time/gain and physical population identification. Manager please independently verify prior SOS and this asymptotic argument; do not notify user or mark physical gate closed. All research changes restricted to new worker directory; RH archives untouched.

## Executable evidence bundle
ZIP SHA-256 bc5e951e64e3ca69357856740c6ee193ecaadeb34919c3d4b9c1417e82fce276
Extract base64 lines between markers, decode with base64 -d, verify SHA256 and unzip.
BASE64_START
UEsDBBQAAgAIAGcriV1CoUXvtRUAAAktAAAJABwAUkVQT1JULm1kVVQJAAOx5hhrseYYa3V4CwABBAAAAAAE6QMAAJVa627bSLL+
76doYH5EikRdqIvleBQgm9gzxiSOL5kskEEitMiWxIQiNWzStrzexXmI8yTZN5hH2Sc5X1U1L3ZwcHAGGVsWu5vVdfnqq+r+Sf1i
0q3JsyhQeaYTuzKZ+s9//beyWx3HXrDR2dqoZRatN7myJjZBHqWJ0kmokjSJo8ToTEXJjcmsUbssDQsecHBVJMof+NOhPzj6MJj4
48nwU0+9TpMwouc6VkGa2Dyj4TdGBRsTfNulUZJ31VYneg0pMnMTmVv8+rMwNjdhT52narfZ2yjA9LXOMS1ObZGZLmRRV7+q2zT7
1js4+OknelEeJUWU71lUCHZjEp0E5uDK6FC9+uXk/MN1bxuqlh5PlqvVbBAMD/XRahWszGg8Xq3C6XA0nc4GU3PoT31/Gra76nWs
i9Co6w+vPpyoVhhOZ0u9GkwOw8loHGLycDma6vFqMFwu/UAfjg9XfjAYYGKMd0bJWl2dXJ+8unr968ItMTKjwcxMh8vh1Bwt/cPB
aqTDwWgaTqbjcDgejkdmqfUqbPfU22iZ6Wyv8iiPDQyhs2CjtpG1JlSfzi7sMfQUFJklZcaRzel1tHNzt4ujIMrVTgffoFZoNzdZ
pOPoXrMlMQ26ybAM7I2Foada5eqNCWblVMsLrit3yYrEqsHIn41nn/jRYOwPBxOYmXWcb0xERtylWW776c4kkMl21S5KEqx8/v7j
obJpkQUw345snRYWX8Q3pm9zvYxiGK//Z6GzHO+yQRbtcsyGuCbJG1L8EuW/FsvyPT11HS1j2vwmCkOTLMRl0wzCjWaD8Sc38AV0
dwcpsPPc3HmBznW8t7lKE89uDCmCf8L9IWxsycESOCyGrzHrNgrzDVQesqKDXK2ydIsNR5aU8syqVYHJqyiJcuPl0ZYcVVvx28zY
HTzfwJs1uf4iSLe7IhdjDCaD2fjok1oWSQgzR9hBHq0iE5IAuQphq9CEx1WIDMbDo/HkEwTJeJf7R1NkqzyzsnJP/Qqh04xlgZUL
w6Z7fcbDSO49zYv13gVcGockszgc6QOO0FPvAQgRRbFYUC3jdKng73D9iRmEwXisl4OlnurD5Ww8RBRRUM2CwZE/Gs+UzqslF/QD
augTWHjDoTc4XHwlHFjgf5PpgDx5kbCq+jDTxoSZjhcVeJjQDQ/3id5GgV3QQovhcDE47O328MUiEQsQwljyShb2GJGBgMnh1YCx
felQ+wYswR5Ls0ozI+b8JYVSlEmKLcSqQNDcBTFAwSJS4lz3Ta4VWXqdbGEHKOoii+B87NYQRxyljBm4Ds1lL1xiyW053AWSym9T
z+5MEGH9MhKWKXxDBfPDme8fQWvlf+pWWxWnMCt2w7q70XFfJNUAcjg6uwVpIDlWBQEHZmiA03ar1cYIjJJl4MMqJVQPDaKWHApL
YrUo1DkvIH4uSDuEM6xW3pKUEaQmC6KbEnXX0LOu4uB/SSUHfwdo4101BpSQFbMxqnyRmAIJKlbpbpfaxoLmLjeJJXu0Ao0wZc9+
C7Ml+X2kE0XW7+J9O51Rylhx3Lu5W72GbGy/y64q8Bl5BbLcRvmGcgoblQKp8f6tCSONCOq6pTZpnCbpdk8gbXJ1v7Bf4TdKS2IT
gMFQEyMi9/RQkAm/LEcsPzpWV/PX6sLl049ddQoL5BssnCEPq4tR/2ICbaQZ8gh2AUDaYKn56ZcPrSt6Y/uLD/kX/I2yxXZh1QM/
ePjre0+9m0PkdWs4U2fj7nCKn0hK2XwX9aGZ87k/Bipg7sPDZtF5wIwOffLcp+KB17jG3vI5ln54uKdvumopf+3l+UVlvgQguVcn
i8v5x45/+df3/tnCrFZdxb/mZ4s8zb0Qgr/tsFRni07nbOG121+8oQppGAbM8854SZ8ticUbIWnGeJ373FUh1up4mNpTp3DXx9Zg
B7x8OeiSIJ5v/8zylt++VMhsOrbqo8fSqI5q+ZeeeyoSQpX9lu8+99Tv4DUEGt9gGoo/UImvjgQxcNxS5MjolwOExMkdLK8oatlb
1nr3QhkN7KSYJMwGFkSIjUzvNuqtBtIG5KXkkJiI1Gz5LWm8xzaQp8mDHJ4L3tDya6CySbzaIZABMAXBEK0RDEjY8OhyIgI04S2I
M0X3UJMb3vAoHhGkxS7GY8iwWiXGWoVQfwNYhldxTLwRTxp3/e64O2LFTboT+d3uTM566iy3WH0FGmlAtwTwWkf9cfuM1uLQpbhY
mkADgxQtx+H95ln9kDY69OBdrWH/zbNFFLXn/tHR6HB8NKI8ceRPZ0eHnj/0ZwPFr+6PjiaT6REMoD7wNoDhGvirNvqm3hUrBzgG
bqMG3ckxHmy3sGM5nASUfOaFGqBkI9oBDLMlVFHblDFd1rw3WUqBZilJJp7TJzILJZkMaSAiDHVJUozdeD0oYXoLhlVvOU2M8kXH
2yLOI4FAQgc8xFohEn+gKfulCXAaoKdezkeIW9ayA5vfXs59Vt5vno/Hw/4Y66oIMjOYrB3v3kIbtJVjgjjOZ4yZlc8KWVnhS3bz
xBhKUsiE7CMkeSZpCISeNtxwF+BvYtacrckUUKghMgdGunEuRpyV+Jk4MmdWJz1CRbUyE/NslUM0+QQrEKsJTFusK1xQ6bBMDYhC
uBKci5NnvSG37lJbyEHiG9K+Zm4sdrYI2NecCkKnF1rxhRr2fbV/3nrle7Oz9t67Mq398027A4UCGQl9oF3loK8DJ5223fdAxb16
5UP30zO2xMiNKtd4Offc0P7Qh++4pFK/HCsf9kd+hbsfNpwSA9IuXroEZBG+f/0Dr53htelqtRBwBIT3p5/xvGEE1EvaGq8EL0ss
wpDXALN4Jvk8vRz+hwBouAn073xUXE9Rhu/S2GVE/B3cRDluIvirk73wD3XPOye3W7riq0TMmy77AFsdooRET4KSQ25h/+vWfXve
2nS6G69btJXFc7si+vPwQI+869YN9qx+niuH2c+Hk+ctTklIVTcPD3h67+G3A11XkWKvagVQBCYSTWZYYw/GRmCwxiipWk6KACBt
gMuEmQhXODH8/LUugs3euw42tzq7BxAQS7dNVQhIPzxckUV+Rup6LR+GE7h2etsP0rjYJgwcatSd8Ogy6++I4EF9kRUqCnc/JfSs
iFGTDgprI62QQl7OWR1Bm3Xw1/eX7jfxQ0DySrGfPDz8bHaWldVV+ASAYP7IRkmciqFduBm8y8OIv763aQjQpFY3zfzsSIB6qdyn
/oTe9B4LZbcRcL1waZOCWqqTGGT8grbInkAMzlJORJjT5kkRK50dMxCuMyA21EsenyMUYRfx3JDtATJSbLdlhfvEKHuiU/bg4Ene
d6GDWa28Px2XrBlbp0gcuy/ajwlBgw84OnBwwKBGGYMItuALM3LKHVSQEm2tUJ1A55KykgRIXY1fekweeOoLFa2E9fx82ac3+2IP
Dl23ccjvnkFDlZJNRB/Vkh62Zvy4Tcw95y98+QIQor8R7ibRttg6H7dObKnpyVA7qqy5S4GRJVJSjQBhG2tdZGm68lw5CE9w7RXn
odfvrwEcMQokzkqQ29UdAXdrqrRMm6duUFUuQKqP0FYMyLEUkSUeElKzAiyIVoQM+82YHX1bqbiGkfvuXoFAUbgWnGIEh6sd1gUE
FXBQ0yd63FN/p6QrdBCVBKsAXkkJvluxPkdqw4g7AAQIaVnXhKgvuP6g2oCUDIKVEWRH3E8oqSGqk7onRWYzx2J0PNrCQFaVfLhd
bQ76vm7yEZ0XrvSEt0UAbaTSZWwoftNivZHKTMcUQmFqLJdz3PqCPQ1KjUo8ji2kCWYxGzeFXNTVZZQOi4xKKO4BgBBE7Dna7rc7
yAyN6Dzn6hzCrHgm9eI4jTZCw+5tbrZSKCLbOW7MncVLVJRZ5MpTFUOunHxNJHIk/oAKqpMFBe1lW4EDpLl5RBkIEV0pB3AoAiJ5
YiksJQXBowWlwgU/MAg+TQUfZN8ClZOvBTcUdQIl3wvPEHckdxDpSvd0zR5TOYXhBGoZ2F4AeTB88Y9L7+Wg80/1Ryl+jUWf+yiK
1Fwhgbf883abzLL4x8ODRgZDxtAgCPPhP9VpS3e62mt3D9TpXEq6TUsvbPvLc/XHWX/sYT4AufWOOMqXljdsf3YDAGLFlw+NMe/k
cQFDnKfSanqhTig/Yjj7kisQxGqTNy7+7lzSx7Lt+emCiRRVnFrKzforSmgoOLEacZaDg993u5IjvlA5wU8Z+17AjJEqOslZAJdz
JejSJnGkSJ4/+r6xR9khGyhxpaJA5mXnfQt6RWEbopQtP1PsC40PKxEwoqo+1ZmUnTzh345gPgJeaKd89lpAybjuQdgvEcVB1LEi
wxIE0awwstJGU6dsZ5SS4m4l7hOJok5sye7cm75TI6Hm2C+YWLnIZTyk5iztqCZHy2q/admKaeZL1dRGBZxiCJQmYUTUrxwD8C0x
FqhCWZwglUuQpp8jEzzSEjRDkkiN37DIlxZKtnb7WJ2QjIC2uLDNPlE9kUxJQ8QGNbt/RGeleyBgXemL0fgHX3Bv7qm/7Z9yBC6z
Sgdgd6iOMEJiCi1y55ASP6/K60fIDDdRWBBYuXZ+ycWYI1YaJ3W4XC0uA6zi2gj42ajA73mIuhTmw6nEmaTZOyBspUyKAFuK4Zki
PokmalyJ2Xc6yhqOyjW9q2+cpbju4opJUiQi64cM6YbKkE8IEG51BzpruI/JMhBpJhcVRPIeMY6K7U234Lyy5pUr8bGZNaZbAmjo
ESmyig7GDBJFKswglcLPxSTXdsQvArcAnGgFYsHOSzYb9YfT9vNxwMvNp73hcAieN/UnxjuUTvaSEhPFRLFd4gWGmqTWlamUOB+f
ecX6lh0Fnq/F1Nw+bWatLSqjWHKKg05uNVM6DHLyFNfqQw5eyolGxCXnyFfXb68vL6isyJgOcQ3RaLhWAMw9SbsjvgBo5JqmCtmc
z2ioDwmlLalUO50PeqCxk9nheHhIhwmHs/FsPKGyLZODB3bcpuqGPd8fHc4mE9+fTkeTwdHYeChW6io6gEm48ysbrRvJrr3riGXb
sX9XA/K3WlgQKpBEkvNeXUwEklYleWD2D6HHh4PRiDcoOAWqtFfUSK+5CDC10g/NrERMM9qKFlw6BWNy3QW2j4Cs55J12QJAAKnL
+bDbw78B/T8YKr3OjBFwKEO8qSmQwn8Ne4fGG/oEh87PHXi3VnEqnYWAuG8c10cEXNcFRYx9sijHJS9DsOBfRcrarKd6h/WmhMnJ
yYSW6jtVjrQEINKXCHJAdUIN/YqOxiQWcc4slQMs8Cu4Sk7krjpFDWlsvheGNuID2vpQlpzZqwVCUZabA+qH1n12a6hF76VZSKTS
dbRTG0SkAMTB/tmzzju1n2+o9GlBb8oVOG0HAAKkzbjjtUgVEUPdfr5/Bq923LE8PVObvpACFtKqP54u7wWpbTHCvqO/opbvyETf
fQlsq59/rnsgVFj11BuTF4krhrhsGgt/86mYewtUk2M9jaSh12Wa3TFqlb2UuXoQIdtUKFMy6oz775AJpdFKh36YyHxe0OdRXIjB
xGm9Rtpo2TyEHYBOS7g2sifKNkjcLs9uqoN4Bzjwjg8MLblZZ86Ztjqn4k3IeBoXEjdASFiT3bQ6BUUhfptvhB5GtrIXpRq4zKsY
AOqAj1l5fSOAfeUFRekT/s0Jy3PEW/GJP5eyNQWnFEbtRq7jVatz3+3ssb2WR0NQ5Mnvfdt13qWnmNDZMcDC8kFWWSpUSL40ZQiY
O4QQEtPaLBFKgUwl76LSr3EGRfks4QK4TIosEAWew3Y+FGq4+o0gRx0bj2vHrvq4cEvNuY/I/b0OdRpvwD/eqRuPfhcuHzX4T70i
FqQWkbjLZr+jTgD4d3k4nMEQYUUzK5USDiHMCyqif9EFdWlFjvKcjk0Ew30rgfaHQkxyMJ2diAeBHRyo+2fP5t5v994Vag16V+uu
Db1xZ5lNetraeP6+3bl78m3h+Tftz13Chrn3bt8B4N/wx5tOgWLnbn51393wQdbdX9+7xdxX9PnhzrVDzZ4pVpkFretoNI8NkVbz
uhRks5TGEDbLvezbtOF1JZcjfVAx/PS0rwSg31vDNkLFcKpz/kVxX86/nJ+rs23r/jnU0/H3z7HLtqo7RmSfi8rpnatLvVElOUkg
SOj5rQGmV03WChG7NywmG5yjz4KVJJHdHKt7RF6upbUm3Vc5UijPOaV4veQLM46caGLg/Azev9N8R4BdcE3647XcSBeS7qSd++6Z
ZkXkG53gjZbck5szu0ISINErw30QU55ge+ku54QXCv2hCY1c58goZeIMHyFtA/1KVvQoN1KHat4byqkRSiBA4JMsyFg9oyTCZ88w
7FfuA5PBuCB5yr6ufhtP6BqE0TmqOroYoy1vjt63o89Q0jt91+h28FUaKwXCsDcGTTgC2mWptV4JvnC6Lebg6QxPpSlYK6Opg3IG
vn5KmCyTpdlsdMgbxh+T8XhyXCrrkWakr21U72g2OzzyekdHoIWoZjbS1oAPAIgpY3Amj6tjTccsRW8YGqa3vF3OhEgCfJEISMid
yJL6upNucjqrfp6PehNikqAUDlMInlnk2hnF4WTLlfKPUffmmzK2BNQlJB5fAJNzfeyh0ZSKoW6ELF1Tiey2QcRrjyTc5gxaH0zB
lqeP0xewBMFFmCVYWx5oOhIkUUQoIxmELOjY55nQcmQj0ACUaEZuNfEBR309Ti0LuZfzY0ONbovUpnh0t+5RDQG+dmUaF+7eLx+f
ObKIdAMI/I5IGd9/gfAvUD6BS+rcW0Xx//fizksIfSP3ai5iOk+pLra0gnQXNa6yyPurfFrf70Mq5z9oEqOYoAn9SaRab019m4lv
76j3Fyfnf3v76npx/vu7xYdfr05evbmeD9VuT/cjlFfU6znheN3/c1bjxdWmrpDiIsqT58X2Yq+ug4h+7vG5al4K/Sqv7oApyjLc
jqVajoWhhoGDDz4Hq9GjvOLz+DpP5iwJBUrR3bgBxNolX6muC8ldHR2TJ7PWdgUcOWgquc4WQuR2wGm10hFVLO5Sk9x/kltOchZP
xQKVFxlfpGxcKqOrRe7clu8Z1pevxMz1nUK5jVj2NOj1cnFPYhrVYO5asnVf2fDtM8ZGudTWBOKs4eI8ZWs0MRkKzT4VMxCpnxNS
5GX+Ee5cB4ILPqxUVOF+Dhr4wjEmajfUtUeNwdUlRGkiNsKZzqjvZBBn1+pUB56xThlZBRKp/hRKUaV/Vl8UdxklaChYLKMo0Zkm
axHgIjLDaGDLs3ev8hw6ZNk8ysArZE3uEepsGeV8XzRybtDMC7R/U14l0UsuAaTa6/PtJy5aS5htIGd5tzBwWPfOGWxHjRzz9L4Y
3T7ZN/o2ktcJThuYl60LuYkQptJGwdcrPs7PxCXghz9e+SUTvorjH+4l0hd8BicVcmJu2ZOZDzhfPqZ7wu7OoUX6y9MiIJc4+B9Q
SwMEFAACAAgAFSuJXU/O/fqICgAAlxQAAAgAHABzb2x2ZS5weVVUCQADGuYYaxvmGGt1eAsAAQQAAAAABOkDAAB9WH9v2zYT/l+f
gsCAV6RNKbbrdF00Fn7ftd3abEHTtSkwzzBoi7KVyJIiyY7lod/9fY6SYjfrhqIWeTwej/fjuWPiTZ4VFUu3m7xmumRpLsu6lGtd
rpN44URFtmG5rmjC4ob3PabNQrmM89pP4lQnq27VxKu1LLNkZ055sryKN/HBdFybOLVzp9APigRynOrrYrWbDmfCL4wO54u6MiUX
AdQqDfa0OvnlWg/5wl0k2YK5/bIqeGJSDkFC+CZdZqHhor9w/xy4fSL6a7MP45UpKy6Ucr+PRsPF4twMwuV4rBeDhX6uv1+8GA8H
z82z8Th6sRz8MHo2fuE6aan++hKYvVly98/U9W+zOOUJi7KCJSxOGYT7oWnO88s8iSvufsf+myRsPPjhOaOFh6wIS1dMB7OGAaai
K7E4YmlWscQvK11U5UMMA3D3lUkqrVzpGvoIIWRaCueVSsup+8qdBXG4V9PYKrAiBYi+MtnGnfk7nWytZFqMG+3SleGrqZtFUWkq
dyZPxn2Mb9yZmAWXA8VfTV71SdZPiyIOVwb0aZr78X7OcaLEf/B9GFg1fnJnE/q+p5voAkq9fybfn8tP8he10TlPS39lKgmGZ7jH
+3P8fFrj55dFXJUQHFxZMVfYWNgRiajWdGGa2REoD/JGUSDxy4EIbko1nTl0MW1vnfvbNL7fGv7gF9k2DfkLIS4c9lrdTC+kXpT8
wdPix6Hxvp8Fc1nKXaWwp4lSv9yF/MNg8lpG2ySZb3RVxEtTqjc6KQ0d5es8N5D5erKrpuVLSBnCeR+Fc0NCllmy3aRzeG15x29K
EVwSNYz1it/4HyeXg8mNCD4oHHATvPnbhqm90nuBEIem3vhiZt31nm7FrR0FLPQb7StMbnTFp8MXvhw+92dyLIJ0pyjQLzFaqxdO
mxXHq6VZseEcc1Mbfj4Q3s0ESonJhwF+f7Q3YToNn+4gpcHa3eNSnPIiT0F5OXDyqpSRJlORn3KkAvlT0sSS4bTPpPjBFFnJ+Wgg
RwMhgqVJiaqLQtd8CiHTCKmw3XC9j0s1aOI1IgNYKbi+8ySCIQbOJeLtkRj3h7JZYMulQkhzu30az8R/jrNbEsco2chuyyXSf3jx
eRrL2xkpVcarlJNKqdlXPK5MQTxiRqZY4hYlh/YQKekDWSL4PL2V8Ux5jQznnfp8RnLui4oPz0XwDx4ZnvdapzwfC+8X0eOfJu8m
n8g1nzwMz0aNxUfBO/UGUfRu8sbJCxiYu6mu4p1hyMvVunJlupPuZWMCV1765BxBX73Ht00eaT8ySrblWn0stkY437HqIQMe5bEp
JcvyPCtxW7ZcA29N6bMrNRr77BIZXcVLlmRLnbCf9bYsO5iGFlnKCKVYkVXknxQXjTUb+s6vatRd70p4FLpZkvBHihzK1tXfWPMe
F50/1G/Tqyw18mLWH/cK/LMeSok7j3s2hqzrr8TZlUD6EPOs1xs55MaTGBv6EOvPOpaGz8mRfyrRm0Wo2UHWUl+QNvPpgUpN4hd6
ZxLY8ODHG716nNZfr9Zfr+qZkx5w+6teugvSuhmtHSc0EdumdCKvKEQLU20LZHg1vUgPs/7wtldN08MFzHawpQ71LEecyyv4V0iw
0Ypd7qd1y9/OGip+6qc710JWU284a47Pcr6X91LT8TkZx+xzDkH3PbJWT4ugVYoMzUe9vZf3OvfsO5cNhUcAlt5ycbLoPa6K5qxQ
n5xVmN23jvuW8FMVsLwLs4pDD0jAGY97aW77gaQ5LdqmvJLXMor3yvo3RLTHSQvgUMF6Vz3aH92D0gQB2MDiktEeZsBLBIft1WHy
wf8YrNUesTR5E2wVpxKyF3YqTrEqsFeLosqP8cPbMQ23XRif/dGNGpXZ3UFd9g59+ONANxfBXa1+69VEqOUIBIfd5Fml/PMe74xw
kHeHZn+/I9Xyrm5Iou+Pzh/ttZbrhuwdOVvKV3xbuW35/FNiZ1n2trn1gW59cueRQC7alfpvK0Go3qKv8d6imgXILGV7Pv5rvysk
b09tJ2QoAY/bjZmjtQEAuSKITRSphkt44QQygmyDLLo+o5XAAGNWtSLzIOKvcb6loxYoPvQoOJDiF3Iw62Fnhx2kpsNWB3V36PN9
F72cr71RrxYTwKvo7zHfYr5r5iiQXrbBvl5kBTbAcoCUWt3V3tob9/6+XGNZK4R+49Y+Ro0/vxlqA98hehOqVLS+a1G2hWDWtNlo
cA0rc2PCMkA7syp0yFrMQvcMtmxjVrrBYbQpRYYqoQHkIWoExKRLYHqW7kxKcI1TGlEK2v+LwYJ79bbXHmoiy4zlR7DGGOmI2odD
lIke6SaSw2Nr/qTkgdfj9xQd99TOP2k+qFxRTN0fAwRQc92xQfFWKjFRYvBOwccYFH0TTUwkvJPAOG5fbosCRrBAFKfE7+oylvEt
QvDWe4kaWbeRIQE0qL+yTS5bzUmnLuKbbOZoNoB2DG7SS3XKYw06bsLulPdfBVFP0mJfGC8r/lo1oS6te+EBCVvezW04KC3XWZKl
2aa2NS5dJYYfAfYK2Cpkfq5IM7/KkpheOfJWtSY4kmD0+Ypq+jyKTRKqKMm0xbDOG7AmPTjgvvlBPfHn4VT9o0zLXD9lrr/NvETE
3813mkIW4XlU4KuDvIO/MTpto0LeGZOH8aZsGhlr1q/YoTFlSUze/qZAWwVWBwnrrmAq8mJr+tbmXzM46JUQGWFMKiI/kckmbLPU
Z7/TY63JVdQXtOi6wCrakrDLXqRogbUY7SpevghZrCfZgxcVBg+WdFmzBbgDnJLoCg0nwYQmXDAFtVol9V82hY/pXCHdmszBg7E0
iVlWEJqv6zJelr6tiQVq4rWk445lsVXiWBeLdGUfFlZbvFsjvU2qOaicNiKVD4pjZs2mE17ica66pkRQE/KPi6LnD0YBq/9p//rf
9q+b/RCgle1cTwCUbnwEURxiUbS9GcHoYXoxUwdKQtSgmiZ1O7FEefmyeb/0gQwvZj3lDx0rq4FgHYZkYLzN0so6i1UZ07ssDhlB
aGGSGrib1uh2EQ+IhrcSKh19kBUUd7oF20NffeOGQ2uhntW9UjbYbIMi0Gg8Za98+mDl7GlKbUVgcuSD8c5xAblSJ12QCKJQcUvo
g6m3bcmEvpbqPaGKMzR8oD2+Vyj7o9BbTbbixxFezRIzSTPnSTFrzAYUWRmWmyLOQjbK47MrlIEEUQ7PWHMWGs+DEHGtSwaXsrKx
kS5q1v0ZqGBLjSdfnBIbpVcF0Tn0QZwWqvvjEN1KVhLJBzhp9Je3QGACA7kx1ToLlfur9783P//u/c+VJDyjP9q4wDR6zrkXw/PB
QLoRQAhjVIexdFfd5AdJfEnpXpwPvoggW5TWrEXh7xtjSQs6QfsUu3ZBdSlM3CbVXAsOruV0T3Pe7ZJPuggcV0IivtgLO2xLO0cx
L/XKSBx6+lLrPALy1O2AzZ2RV8byCfGxfSZ9seY4cNZ8nmq0WHOl3Pl8Az/M5277er6m1zO9jsb+jBxJtA4yOoUtC4DbIojVSFKW
0qzBEcmfte/LZm4lsYrOV1+jUCdSBFQK8WLi9q98c5SfBAoKn8Azrc4i9/6v6y/z8i/a+MVP8xovWOH8H1BLAwQUAAIACAAVK4ld
cqQ2PT0LAACAFgAACAAcAGNoZWNrLnB5VVQJAAMa5hhrG+YYa3V4CwABBAAAAAAE6QMAAJ1Y6ZITORL+X0+hYH7U0XLZ5W4zYKMO
YIEYduiGbvcSRDi8HeUq2RbURR3G9npfikfgyfZL1dHuZmZnY4EZS6lUKpX55aF69OjRNPajqBes/Xwl2SJXq3WJHz8J1mMWpEmo
SpUmfsTiNJQRZ4lfqo1kmUoSGbKVTGNZ5jv30aNHhoqzNC9ZkUZg8AtWtJSkirMdUZKsY9o1pKmxzNOYFYHKdm6alSpWe8karlgl
en7Mo5JSrnK/7Jj0ebdqk9VcmV+uI7VoVz9g2h669gtaMn5hl/UtICdbsyKTQZlXMQtkXqqlCiC8mDC59YOS6eNkjt9AhTIJJEyQ
lmwZpX7JpFrJZONHlWSxXwZrlaxcYyum7nQXL9LIMremPWGZsLyTqVt8zUtrZNv9oZGl0a4Qs61jbXtntuOccj0c0rCj0eCxzbcP
CI4z1DQHE2d70q3Q5hENTjE4o8GIBi2vNwDzcHAsZzQ3lmnOrMSPJV/ZnLTCPdleZVbhJsXMJPeac1eVMi6smqGwxwZb4IoXfpmr
rbWamQsPPH5R7jJpwVw2rvxOLJyFe2PAwwWMyqau3GZ+ElrvXEIaCbK2Njbdgp5bdo8othADTsrAQa+18UMFumRFtSgyP5AFC9Yy
+ALcbZQPcKZ5qBJyFtOeL9eyhScwoUKGdZlrn2heWHxmeRx/bY7fHv3DqEekdkQTe84jVZTW7W2Nm9tby4QJ8jJNo8K03SxPwyoo
Lb3T5rnMpF+KU9vmJH7AB7WoejCA8Pq31w4GWgH6xanzuVGsxP9x3pDsXN+LnQg2q4czb34yg2y/n/GFk9mMPOzzBfm1WNFaswJd
/mCN6HzR/2kf1zL/TOJfyXu4MjciPxazMz7kZ/y014UGH92NH2Az4NF/hWZ9ew65/xM+P94xBHaHUiRCCwrAC5Fa7ixJgNSqSzpb
I9r52Iucj3YN0zt0d3usj8Rjz+DduX0+YMD8X4jVG3rH+xxEy05aABQCoQ0BJKZlIouCvep53j9vOHt1PuAsSwvk540qEbjLJQIl
Zl7/FXvGPNcIxSw6IYte+3UKt57ys9oV2paw1XzCfHGkmteDBMvrbzTXhrhCMldrn/OBkSGgSsuUx/G58jPkv3wFdiTFp/0zE1gx
hcl1lrR8XOTetmUVRWwDiXLbJF/UFxKS4g5BGsdpwr7IPJGRtl+UfpMFihKNz4UH8WSYfxSoQrncqLQq2syNzPC18jEM9KacLdIq
CTn7pso10jZbqrIET5DKJdK8kkmJ1CCOLPTrk+HwKR8O2j+4+y9MIzKwz70+FozGFsH50TaPn2luqPUGhitKP/jCptbeFtb6hK97
vLI5OxyI0ptaG/twYM9ELRdp20PaPhz2h8PJ4bA5HGwHkx4GLsT9bZ2muGjenMS0DoMBy2VUZ7okzWMsh6oqxmzo3MlsGAGFPpRz
W72todPEWM01dd/WFc7S/Lb97OG96FYf8vQz/ARqfeC5YACLzIof322n5E3foPGJJa8/wskOw2noIHDsptY1J28gH9uuga3i3kHD
xtytmlo6ap1N9+jdV9rB0n3zj2o1M7gcASHH7DUsVKiwgsmgELDVH0KhwwEIOxx+fGcnUPIx+41M/HbZ0okVorUvOKtg96XKi3LC
UpSW/JsCgYi/EV/543t/OCKlScYUgZdumtPhCKloB0VDJJF50HlES1amJdQh+0EBxMrSb/g5Sx/yYjmR7bprRCoRtT363uMJgTy8
b77HTq0MKn/hXnbxtorSBc48tgV6KstEgUu4Cc+ZnGTREJ7krBRIALj+j+9oWyIE1uGwI3vpiHun47Cn4zCXKEl34eayl36hmjqc
AgyKwKrbI92e5fwoRLt+y1/AZq4R+8UX4S8KZPbf0cY882TvyYRdi8K9no05rSJPvcH0zYRd4Odiwi7xcwm/xHLliyRrsdGCnPa4
lMqQakfGC+EORz131Lcuek8AsZft/MIwQrlkVYLm4otV2uNcllWesHI29gZzF1Zb+6gZQz6yT7zPTjnzBuP7ZL1f7953u6FOfjvb
g8+P3NzfyAj1ae+q2F+107neV6RVjqaGthrsk9g/v3ZvJqyR8ol/grefv+EWWeaTrSe2vpS/VYUY1Gfr5pNUN9hedBeZfOJrXom7
AyYboeWsSY7zopZjn5DlMHjpVE6FMrgS6Bs/uYjZz5btWNYanM/fuDf2ySfMKudlPbOfXxutmhuuj1zZRoD2KlRoU6jOClN+Rfqv
EoEqswh9VnIl1Lg5jzTpdJ2pOSlloxfSVUcR9vH+WMHCMFSerMjBIIRp7OLKfhWVt6BaT4fkTKR0HFx3C0dbT4e1ScDoUsQhSAo8
JIT2mvbmH69M9n06LiL81uvWnmuDezbAeJkmcm4gTBqfTzZ8JVofTMKfjkPDPQl/khjak7aiwhJWs/8EuB85IXqAea8h9e5IyIMY
91bPQx0gv5IHCtE+kGoZvOSf/UDc5BhS4kVdRRYoRFBwvNLWaSjM6bvp1QeT00MLDOJf5rJMI3MMid4pN2PcFI2nOX4yGPy7UxIH
wW0BkFRwGscY+Cs5IdO7fpZJ9PWg20ajkUUL/Ivctc5Px6kLLMBbHUZJzvYPcMp2Yt3G6RvIEsSIvZO6aAui9VHD7lJcW/BPh1R3
87KgDIcMsDU5MSN/bC19vEZXqhMv9LO5edQGsAD4UiHeEibXZKx2+Uq3Em0zc5R1T7mHZ1TgnNUK3XU59X3QnGFfYfIj1K+BofGZ
BnyLqofLZ+N7y53QjcpLSuFrFeIdyrIRkq2vS/L9I3Y/y+gfL9872yzUit7xQZXnMEMtSaqEuLHG1WdefO6dg75r0gJH6BTu3/tD
vrN1ivtT4Xb3jDv+jLBUWxm2nxvglaCho7NAO64ZZBQWLnubhJKgRd6hiqGoTqKHkwn8GOguLvlcrbQzXB3+V+Tbmedy1+PugP4b
eHPKAnsKwL3MUwTbkF9yvCA29GRA1ysBwv2evFIXGrFvopyP505bWK761qWjaw01w7sdiStVJLWtG2Z6UV7ieWY7R9wGey00fFHa
6oyx57sdPQOv8D9E9YQVgR/JUFiv0ePoTc6V3b+CGQ3WOP7KBLdZG6fmZnJLwWjyesrNEG2wNkRL6mkQ371sauq5+EsMO+5TA08J
diUEmW98lKfuSa5zEHoC6VNHx8IdXkQqqHuNjJq+cfshKGhgW5RpvmNpEagIvSul6+QeMhCCaaJFlAqPPghv4ghNhKQPPiFb7PQj
v/1MFELEHUgQpnVvQl+qignWIBnSdmJnCt2l3UAJhn8vU1QuJK483aIq0/HNRx16l0AJ5GrqveQmjSrd81J7hnDOqqiB2/tYNO6a
sKTqOpCLuijrV85RP6Ez2vuYqpxjUYBtMwthBEpp9zAPAMykoomm9jEmicikmloLzdeFVfJvD9qMbzPvMYFv7TyUe+F8Qxvz+Lhf
eWLbdx0I6kJdlvSnFTzvhwO00R4AnlZlVt1V1bp06NgyX73/8GR0anLz+vezkUnBBWbRfYGzoCSfkag570LudNiFGi9vJSqVKLuC
VP/wHFVIoMB5A+7TkOrRsCtAOKMtQAaTeS4opz+oqcSzowtzdf/KvdYbTXvB6ZseskgVa1BZKAXdQZBdd5+NCdrqpoXbXUT+jGWz
uY8uoc2Xw7bpNjnEdmkcCqM/LtcxlagjHlyHbkWB1hxOfUA79OZUXr5JemUVoku1juW5oxONLIrfC9ykOUZDPEqTVY+CCT70E/Zh
xCiSVrte3aLoCPLp6V9WoezKCbP0Ew9hsLNN3pxZFxWd6FFPGmIzxaXpQwFgmSAVwBQauDYQ3936xbt37MV0+vr65u37yyn7QONX
eFT8B1BLAwQUAAIACAAxK4ldHYwlhlcFAABnCgAACgAcAGR5bmFtaWMucHlVVAkAA03mGGtO5hhrdXgLAAEEAAAAAATpAwAAlVZb
b5tIFH7nV4yyD1w84EuSbWUWKc3Wu+q2dew0fagQiiYwBhwYyAwQw8P+9j0zgJ00WmlXSmD4znXO1WdnZ99Zuit4jv4ktRA2o3XF
SYZCwgqWhiSzqzSniB4qykRaMPScVgmKWkbyNEQjd06jlFQFd7TbmqGyrRLgHJicskWsaN7B20W1oAKVnDZpUQsUJjR8RIRFqEoo
KlPGaIQYqdKGoqKkXKoUjnZ2dqaleVnwapQA0RERRQbcgIgRYXUOJgFhpbbjRY5EmJatk7KKxqCSopeS92lTagznnnBYg+GRuGgN
H2tNi+gOiTJLK+PZXGqI06rmcH9/yQL87LMlm+TqMMnhuLDywOGUZAqBr+XC6lEAhqOCzk8QHJe90GCMh0YnTR287ko4t86dOxg9
4IN1AOgPvLDIgzAOpmUt5HcvyBNhVFh52eEWNzjqcNTiqPFG/90DTnDt9RY0FHdwxc9WNzEOTliwvWFahpHYC6s1pVbnzpwcAKkB
aUZEvm9BtAXRr1ZrQ6DiRp0buz6Gh5UOv/dH+9iOO/hv4b8Jel8LcP9/eLry1pYBSpuoqAzJ3JkqYpMjBtLtgDmXlhE1V1FjSrKk
wi2xDFgnA/YC/arQtkdBbNSW4KTXBTcfsXbEJs4CDNRX9Sgy6mogSnZ91YC/W/AXKGlO4qPbyuvJS4XgsemijQcI4Zy0hn+k+cuL
AKtnbxSfKBdLSYFnTwlAxd47KZ3vLeH8ddVOFz39mJMV3uIN3ktNWcpIFjsMGt7o/L9DJyfiMZBheEOVoKZVwusJoiQhNWb4vfyb
g2nOYkni0L5F7kBqSZ1V94AaFwtTK3hKWeX5odP5syDQYMSgR5QyBPwxNc5lBRAPuJU1khki7ah3aU7gFm9Rt1fnkLKkLDLI9Cdn
iWkqC1tpwXfmeO4EYEAZxUSCFKaCHCjU6FVJ+6iTF+goL4TBcFjkZUYPptv5Q1g8IlMmnnhlbKfG2gqdIqcxkalrT5L5SbJ5gZru
s9c3Q1/ocK9B3lJAAPZXM7ydYeve65vCJUJQGEyyNLcze2v+Nqf2fAGMRV15x3FlQLtjX6YBBgmu7mlDMq8SOKcwdiNP/3izeX95
rmNeFZl3DhpmmMjjQioD3wcroNMRdRhSIcBCRCBZ0o3aVGGrZdAkS+vcBS604alUI0io4okkDwjKQgwTwmMqXrHN37JtXjEs3jDs
X9HP3yrIKHkkMX3FdhFMI//yDS/cinLJmJODIWO6slcz05yuZi56ekUYnIeIm9PtmAVJpBw/cZWGd6At3aFHz5vJykEFbCz+33Ny
+/ni8l8zMiZEqnyREhSlu91LN1U67J5NDpBBTrJJF391Sw5LztB3dZbBymXQIZRwCEhEZdtA1aNxCcpNvtVhLuigXGnQsXzCBEO/
oOsCpoasaqJWsAqsIPAzQFSEVymLUUyhlCveYliuJIOVysKsjmjkoO+CHq3IbQ7tKTC8Klj7xQN5SGHMtw6YSWbDkIc6cWFpe2Ov
wUSFRN/k3mLsGOD+4SUzf10wipfBVLLY7021GOihNKC3bnKrEv4SS5bAtIEQQheeIIvVpq34pqxWbZ2yn8jy7teeDPQPOftctOMk
9DbAMg8gLblhTjf920UPinYNNBjHA/F6JO5VG8iP/VEEdA/ZOSWmT0A/j1RKdPyIdcooj9tpX5MwwkUa1STTsapFrG8uVUyVc72M
PGFd5kzHD/2H+s32IgthzTkY0fFe9BlvoHDoYewmHcsSGz7MniNJI6gYZUvHY2r6y8xNU9UkRGy404cvX9DHH+sPXz/9jj58+7a6
vft0s/6GNvL8UTe1fwBQSwMEFAACAAgAFyuJXbpgdk7nAgAAHgUAAAsAHAByZXN1bHRzLnR4dFVUCQADHuYYax7mGGt1eAsAAQQA
AAAABOkDAACFVE1v3DYQvetXzNEOslpy+I3CAVIkhyBB4sa9BT7QEldLVKI2FOXYwf6q/IT8so5kZ9saQcPTDCm+mff4RsmXeBvg
JsduXwAtvIXsUxeA1+4/yyLYp1tQ9qF4wFpQpgWiM2i1ElW4802BNh7GPkDnDzD43MUEvoDbSkDnhJFObJGhQ22dgQ0gR8ueTZ9z
OVPnW+GU0g4ugNUMDQrDueVGcCuNfYTfzX0PtyGXcAfTITQl+34tNu520IzDMCb4K+QUevCphX78EqYCN0v84oJvZdX14w1dyWGK
7UzBiwsYYjoDvtWSPS54Vp7TBpfylH//dv4cysU0D8evx+/ffoNDP09wPN4fKas+zz6X2IBAmAqF04JJ/O8WJowpayQ3TDFrrLRS
rbsanZKaSCIqa1FQ92G3i00MqUBDDcfWl+VJkL6xSiFqLRRzMmyYgoYkiLsYHihm0DXnnBhoVHRuqmmccxPgsBxO8GltQ1NBOEXX
8AlrzgSnzgzd0fCQolF6Sa+r25jLItE+tm1IcFCwy/QGcUyPiNIwITicQnENU+wSNdXMORMP+m6DNVp6QpJgaQw2qiZVjXJsza+r
P4gig5IjVZoa39PtcNeEaTpR19wKZwVzdqXehtvoly7A1coIaam64MxxETZcEB6r+f/iKSIplWWIT/BsrSz5GS0ZmjnHHQHKFZD9
ApEL66hRo58gbmxttHT0+pobxZUW/0D+AlMopGFAK8VTTF4bRj4g39CUKEcmIlCs9nEqY76HcWpi33uK4dWHSwJajfgwPifbI0ln
lOSSHoKGd6XKfwbx8S359ScAurY0rTSawhljmHwA8H035lj2w3rlX9U4acCFQ2paSqNJJ86q38ecyL+p25Q4BBiCT3CpIKSQu/tN
GvPg+/iVpPHDoY9lbsPJgXC2HMOY+vvzH2Y01v4wI4VkxmUI21DmFFNHunLDFf2rDAkrLHOmevnuHby8unr98c83H95fweUSv6r+
BlBLAwQUAAIACAA0K4ldwmxVrhMGAAC5DgAAEwAcAGR5bmFtaWNfcmVzdWx0cy50eHRVVAkAA1TmGGtU5hhrdXgLAAEEAAAAAATp
AwAAnVdNc9NIEL37V/QRKKzM9Hz11FaoYpc9ULDAwl62qByEPXFUyLKR5GxC5VfxE/hlvJEdh81ahtocUiNp1Jp+/d7rdlP21WWi
D221uOiJhV5QWzaLRLqI//oTJrl/i/qL1JfEhcGVN8wxsHhnJumqnPU0r9arOtGiXNOybBdVQ2VP8cQSx2iCjeaEFUf2EgNNiTWL
etR9avsH7uGJic75SKekCsWBTdBadDBabJBd+PNNXdNlavt0Rd06zfq2rIePrc7PabZaLlcNfUxtk2oqmznVq39S19OHvH5yqk/s
ZFGvPuCVNnXVfIPFk1NaVs0D0ifeqt0fPeof44a2dn/99cvDx9Sfdpvlzeebr19+oXW96ejm5voGV5NPm7LtqxkZpq7Hsssxkf9V
zkQpJ8HqoJySIFasG+56js56JMnsRNjg9On8vJpVqelphgNX87LPJWHsEeeYvTdORZumytEMEFTnVdqm2JIvtNbIwLPD8zDpVpt2
lmidH3b0fjiGxwdpvzqj91xoZTROFvCOp+0lB+fz5dnksmr7DNFFNZ+nhtaOzlvUoFo1u4g2KGM07ZfmjLpq0eBQs03bIg/sm3LB
ghICgnwwmroCqAYX1XB9NvkTKSrq2wpf6mZljbfT1Sx13T51r8VEMSrKkPo8XVZlPgXFwgVjBV83WkVt0lQbxFOFPhrPIUnrRDHf
iyeFE/CZBYRWMeqIgHYIqH4QURuJOGjw9yJOpQjeRlTf6+C08+Yu5A9iGscQA4s192PqIijwALyBSlwEiRCUJxdV16/aa1p1s6qu
S6zp2es3CDQQcSufPe0Z0AVntUUhIN4hVX0oxNsX4OuBAL4QqBXSNDGEoOw2QFkvVm3VXyyHV777mgYG2kTGoa0NHjhpNfl11Tbg
b7OY9tUy0TKVDb1xlJrULq6nzapdlnX1GdCUy3Vd9Zt52jOQHuTHtGrq64e3ZAwit2TEEmTMIpynftNUzQK46qAdvCoAWCMqhsnT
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
BASE64_END
