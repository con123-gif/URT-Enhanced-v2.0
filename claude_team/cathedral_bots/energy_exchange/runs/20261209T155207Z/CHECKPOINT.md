# E1/E2 — native portal observability, reciprocal clock work and scale stress
9 December 2026. Conditional candidate for Independent Audit and manager review, not a physical gate closure. No RH work, target insertion, measured input or fitted coefficient.

## Provenance
NOV7 source research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, recovered from Dec9 excitation replay and hash checked. Only geometry prefix, omitting Delta and eta assignments, executed. Reviewed actual original geometry, history and entropy terms; the original entropy feedback contains the target and was not evaluated. Previous lane 145630Z/CHECKPOINT.md blob 6fcb8a7821502772103958cff103dbfeac0b1c7a; manager assignment 133500Z/OPEN_PROBLEMS.md and latest 151410Z/REPORT.md; entropy dynamics 143814Z/REPORT.md and Independent Audit 144636Z/REPORT_AND_CODE.md relevant sections. STATE, RESEARCH_STATE, PROGRAMME and registry openings; AGENTS read in prior run. Dec9 excitation report and replay README/collision notes and Dec8 hidden exchange/charge report read; other six Dec8 archives inspected in prior runs, not reread. Library title search failed, recent listing recovered prior checkpoint. Historical/CI reconciliation incomplete. No lab claims. External canonical time, unit mass, equal stripped gains, internal clock convention remain hypotheses.

## 1. Exact native observation space
K is actual 50-vertex stiffness block, F=C Plinear, and T_a=F^T diag(P_a) F, with P_a eight orthonormal hidden columns. h_a(z)=z^T T_a z. All nonlinear NOV7 history and entropy terms depend on z only through Fz. Maximal K-invariant subspace in ker F is orthogonal complement of span{K^n F^T:n>=0}.

Exact dimension proof: local constants perpendicular to degree-1 and degree-2 moments. Bridge mixes constants and, separately, dipoles of each Cartesian component. Dipole Kd=diag(4,2,4,3−sqrt5,5−sqrt5)+5I−11^T. Degree-1 observation proportional to w=(sqrt4,sqrt8,sqrt6,sqrt20,sqrt12) from unit-coordinate norm sqrt(V/3). Over Q(sqrt2,sqrt3,sqrt5), det[w,Kd w,...,Kd^4 w] nonzero, numerical value 210.7150180694338. Thus all 15 dipoles observed. det(Kd−jI) nonzero for j=2,4,6. Remove dipole component of local trace-free quadratic harmonics: exact ranks and stiffnesses tetra 0, cube 3 at 4, octa 2 at 6, dodeca 5 at 2, ico 5 at 6. At 6 joint rank is at least 5 by ico and at most 5 by dimension of shared quadrupoles; at other stiffnesses ranks 3 and 5. Whitening and C Iico injective on eight shared coordinates, preserve ranks. Remaining local vectors perpendicular to harmonic/constant spans and invariant. Hence maximal K-invariant F-null vertex space dimension 50−(15+3+5+5)=22. Full NOV7 geom_energy uses b2 b2^T on edge block (not full D²), but edge/face blocks do not couple to vertex in potential. Portal-invisible dimension 162 of 190 per clock, 3888 over 24; not physical gauge DOF count. Local rank certificate uses original incidence and exact Platonic coordinates. Numerical common kernel of all T equals ker F, rank 8, not separately exact-certified.

This proves all-orders potential decoupling for any gains, including original target-containing feedback: h(z_B+z_D)=h(z_B). For external canonical unit kinetic energy and fixed clock links, dark and bright Hamiltonians split, including full nonlinear portal, crossed terms, any winding. Same with internal-index scalar hopping. Quantization of this fixed-link factorized Hamiltonian preserves tensor factors; no spontaneous dark-to-bright transfer. Other non-scalar source couplings not excluded. Numerical commutant of K_B and all eight T_B matrices on 28-dimensional bright carrier: nullity 1, smallest nonzero singular value .140938661. This suggests no further common real reducing subspace under arbitrary hidden forces, not a proof of pair collision irreducibility or thermalization.

## 2. Autonomous all-winding test and constructive rotor repair
24 internal sites, all 50 vertex coordinates complex, 8 hidden polarizations, mu=(18 repeated 4,16 repeated 4), r=pi/e. Equal stripped gains. Canonical kinetic plus potential half z*Kz, half mu|y|², r²/2 times covariant squared differences of charges 1 and 2, |h|²/4−Re(y*h). Equations zddot=−Kz−r²L_1 z−Σ T_a conjugate(z)(h_a−2y_a), yddot=h−mu y−r²L_2 y. Complete square in history potential: residual quartic coefficient 1/4−1/(2mu)>0. Energy and Q=Im Σ(z*zdot+2y*ydot) conserved. At fixed links Ed separately conserved. Three inequivalent complex preparations (pure dark, bright, mixed), zero velocities and hidden fields, common diagnostic total energy 10, no prescribed bath flux. Two DOP853 tolerances, fine total relative energy error ≤3.16e−10. Pure dark remains hidden-free; bright last-half mean hidden P3,P5 energy .0228412,.00174391; mixed .00803407,.00061127, initial dark fraction .4095404. Finite-time energies not occupation or event fraction.

Repair: add rotor electric energy Σ E_j²/2 and A'_j=E_j, E'_j=−∂_Aj H, unit inertia an explicit extra premise not NOV7. I_q(j)=q r² Im[e^(iq A_j) Σ x_(j+1)^* x_j], E'_j=−I_1(z)−I_2(y). Local Gauss G_j=Im(z_j*zdot_j+2y_j*ydot_j)+E_(j−1)−E_j exactly conserved by local charge cancellation. Dark energy now obeys Ed'=Σ E_j I_1(z_D)_j; shared clock mediates actual work. Six additional all-winding integrations, same three preparations/tolerances. Mixed max dark energy change .009455; pure dark .064172 to electric field. Fine total ledger ≤3.14e−10, Gauss ≤2.06e−11, integrated dark work discrepancy/total E ≤2.99e−10. Pure dark still cannot create classical bright or hidden fields from exact zero, because their equations homogeneous there even with evolving link; vice versa for zero dark. No assumption of mixing. Need constrained quantum rotor-assisted pair creation to test spontaneous seeding. Previous collision rate equations remain valid only under their earlier closure; this run does not compute a new complete collision integral or event fraction. Absolute electric inertia, physical clock and reservoir preparation unknown.

## 3. E2 metric work derivative
Use 22 dark modes, fixed nonnegative oscillator actions I (adiabatic hypothesis, not selected occupation). Two metric embeddings match native stiffness at a=1: G omega=sqrt(lambda+kappa)/a; M omega=sqrt(lambda+kappa/a²), kappa=2r²(1−cos(theta−2pi k/24)). G treats K and clock as gradients; M K as internal mass, clock as gradient. E=Σ I omega, V=a³, rho=E/V, p=−dE/dV=(1/3V)Σ I k_phys²/omega. Exact within fixed-action assumption dE=−p dV, 0≤p≤rho/3. G radiation; M tends to dust if massive actions populated. Diagnostic I=1 each mode (not a vacuum claim): same rho at a=1, pressure fractions .333333 vs .1144165. At a=16 M .00134987; G remains 1/3. Finite-difference pressure derivative relative ≤2.4e−10. No claim time-dependent dynamics adiabatic or physical FLRW metric. This explains why native fixed-metric stiffness alone does not fix stress. Previous conformal budget different Hamiltonian remains valid. Constant density in either positive-pressure ensemble requires source Q=3H(rho+p), not relabeling carriers. No vacuum subtraction, carrier creation, physical scale inertia or cosmological identification.

## Manager register
E1-DARK owner Energy Exchange, checker Independent Audit: verify exact rank plus all-winding reciprocal work; next constrained quantum rotor pair creation with common J1/B1/L1 current, electric inertia, energy and signed charge, three preparations. Closure actual occupation and event fractions/residence from derived rates, no imposed mixing. V1 can certify bright commutant. E2-SCALE owner Energy Exchange, checker Independent Audit, T2/L2 dependency: vary common physical metric to distinguish internal gap and physical gradient, with stress and scale inertia from same action; closure independently normalized density/pressure evolution. No parent gate closure. No user notification. Original sources, RH archives, workflows and schedules unchanged.

## Reproduction
Extract base64 gzip payload between markers below to code.tgz; sha256 eadb9b3d33c52074059f89ee523fb4828887f610975ffc62acf10bf0bc6b6586. tar xzf code.tgz. Obtain git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u test.py nov7.py > replay.txt. NumPy SciPy SymPy mpmath. Exact local stdout in output.txt, last digits platform-dependent. 12 integrations passed. Initial exact check failed int conversion, corrected via sympify not weakening assertion. No new CI. Native original not republished.

BEGIN_PAYLOAD
H4sIAAAAAAAAA+xabXPbOJKez/oVuMoHkhJIkxT1PpxyMnay2SS+5CozmRqtzkWKkEWbEhWSkiVv7X+/pwFSouWXZPZq9urqznFM
EGigG41+eQCiEHlhrXY//Jk/Nn66nief+Dl6uu2e5/7gdNp21+15Hap38NP7gdl/qlTlzzovgoyxH7I0LZ6j+1b7/9KfeLFKs4Ll
u5yzeZDPkzhszLJ0wVZBQS+sJPiI10ZZXq4Xqx0LcrZcKdp8Gq92VhIvg+Sq6iDiqzkHaZJc5qtgKhpZcOvTKDp4WUF2tRk7E8PK
RBBdhrtC5LoxCvJcoGsph5XPA0cPtTBJQ6a18iLTE7HUMY5hWGI5TSOhG61Q+5uttajSmottFF/BoHXD97XezHXCsCPsaOp5QWiH
QTfohX3Psbui7Xmz/tQeuG2vrzVy/+//GImtmOra35aadZ3GSz1hszRjCYuXDGNbkVDsrHyVxIWuvWCv0Rwsd6xjm9MUU16KZcGo
lIgt22AaeOTTIAkyzRjbE9URKqKJsnjGlmnBEouMr8hvY6hF185EUgS+xjVBD8MweG404q2/XFnTdDkNCrHEf32M9yALlldCvxpr
6WyWi0Kb8Fq5hfKv2sSQc7iiOeRj7UqkC21ibYJkTTJMjNE7X0f9mTY5VY8WHj+HWRxdCXQmNvH2Uo+3PN4ak8Zrn5oV8UeaCGY2
GX1U0iXrxfISk5ne6GNaeRr4o1qza7DCUo+H3PSGEynSNYmkt3mHpPhMI4h4ma8XujYL+Czms2vzpyC+1vhH/pq/NhoR/8WXo74z
RldZul7l1EctxUEZHdvgeLudi0xQdRTPZnpk/OQIs09L0HKM0Zk/noxe4U9jrxo14LDB1v4vEPJqMpr5r0/Xo0ueb/hmTpyUZVv5
JtJnfEYmvQiKLJ6K3P+crYUxggA3UOaGeDk2rARzATMrWK3EMtLXp5v5mGiGE+uzMXp1r35IDbJ+lcVL2FYYLCONQypQROMrSD7h
jmtwLYoXGicXuMIL1ulqXoAOvdEUZDdVm6mq8o1G6lDjYCqQy2icPViuM8jzoPLVXhjwzBmNziqGZ+SXK8FflU8N3j6XrEo1LdNs
oZ9Zn09fQcwbkS1F8qD59ekZGuEuiwdNr9DznWyGvedp9oCgZi4wEn59Q8aC2X/mZ/CZRik4jZ0u2WdG2qiPIZdue0nV+mfEHzkL
3XQ42U+RJr5aw300ekTyHyUJ3D86bq2EVxSNF+x8G0wRF3bTJJ7GxY6lMxaJq0ygmaUhGGyCIoacMMRiLtgs3ggzT5M4YlG8ShPB
lD9ajX2gLmNvvmps/Rxe8DUr9A6cOaK3KA6udI+73ONtc8s75tZodZpoEDs4iGGilFII6hiQbbFOiniV7B6XKNwxOXbboMyQLRKR
51Y5H8xXhFkQTykXhCKD3CKJrMYtyfBBKlgfu9xtVgLCfKti16jVd+ovbYSDMqHQLC3MH6micrUqsZyliyBeKiaNl8Tw0ydrL9Cl
lER/hG/7UOzATH736wNZxPaylPxdZFDApSB+WaT6S2O0eZr49pgWjpT7442KMLFKIBSePGNITZXv/96kt7GJJNj44MsyssRc+Z9q
c4YIj5Eo/A/IP8UhP+Ll3/yX1p3I0srahVyW0mTeZbsk3ZSG/8GSlk7hQ8jULaBNjVRxob+0ivRS6lpHo8GdrkF28T5F3pJrni6x
xGGQx/mQKRb513WQiciMYki6nAoWRNfI7svpjsU5m87F9EZETC4i2TMSFiwaMTZYza3Gah77utPaGieuWue4wHxSzLVa3FWWRutp
0fjV/zvcv8iCuYiydKkNx7rD8c/geJr0i5JJVVWJXowJYso6FNowgXh6OZguCQ2eiZUICr+NvKql0+Le0Da31TCqYGNg9TSrgi2Z
09OUfCLggel+jOf5tcboGJxg+jxs4q9KzAEPyToe7+UaE/Sq9YEY391L0fPw5Lt5cS2epnlNJZD3j8r6z8v5fT3+IT1qGSwEXxU5
kf5qwYAWADPI3r/VQg+aART8PegZU6fJ6H2NhKBT6ADNlE/kXyvIix1SARwK0f9TPZSNg2Zghs2Q49nC03Sb0+YUb1QzxcSnk2oK
fConUeTw3QZcFfF+oS+MYSaKdbZkT8aRxVEcabCzlY+uv0EUWfhkjN4HsvTeGL2lZxnWKevTjCE0YnvZIKN81QI97oOHjhYLjrXM
V2kORNs8WxlWnF9SNFGwZisT2wO6Tw/oGiwJFn4UY7Fqvup7nHzQd/nByVBX9xefclPN4HzKU+UilWJiqpDM989WTTWh/VKA52Ri
SAz9OkhywQT90VUH8wwhXqJuJDfEN6lhFeEo+KMQz3Y6hoC2Hk7nBfsPsUgRr8pAigVBQ7iW+XCfYoIk2Y2YwkuMsn6QxHcqZ0Yp
8hQh++mcYj6iWkC5m2z6mqaiQ7wHul9uZKneQEuuvzWpGym+IWO5/2lVxvIRdg1XyAsPVK/L8CXVD3jtGfUl0F2O1HtvGfQOR4Ks
LwRqkAPuL4Xk7SuWyFHKOkjdn1bmp/vqLi1YL4mR2x7R8r2UldzPNV/XaRFjJwXARn4ukexhMOSml9NijQ4Ewhk5Nya/Y2IpsivA
GAB+keUq+5z9p8uwIgLgiWEHOb2x2M+UnZBzFAH1vqx6ilm8jGkJrcY7Z2D79Z0QZgXzMRrPbKYQf1K+4YLP/KMt2a/qca4er7Fj
Ch0eun4ZdqgydFFLXMfpMG1tuPw7afmhcxo61ueyqbWh6pbg+xKRuKehWyNpCdXUmvF7b5IU0DR0G4+jWjnA/Q2f+a5CseWCSZ1P
U5g2dKB2AydyZ4A9ApA62f8KUHBKyta42+cY03T7SnFqy0e4tGsMq1D0u3kvHEqMyl8aj5rUNZmShEF77POCvZJSVK6JJcVyYosc
EXh9Jw0VzsoIWcBmKiBpMcWPduuLNVAM7duX2KpCkrKr1YhCvg7VplNh+le0T3p1ug5HRegfbUHiG36dYBdyk9Au5BWn7VMQZ3KX
CuNVO9IgzPUoxA7zApF1YqJIBQ6M96PcoY7E12pfGnOpLjmGTG0Yh2ac6zrUCpUao9/GIJr4DnpViFIvwtPfzN9Oi9BAnNiIRAea
yzdHG1gpUhbsdPHVsD5zOrFYF+JyvfFlND3sQpVqDzrar3KuNppSOkApOuIBnoQu8o0yGFTmCIrYMAAvxsurNRaTKVcB4WZsdgjY
lkZwr6PvO+Tj6yJdpot0nUs/N6VFsUxMYwREChcCIDQxr8gOp8GSAgcq/xIs4gQd42DJEYMJfiKoAKUWDCqdJeuthbFfx1ussRoR
WrnJmQ5a9Y7lz4o4MEbSam7jZQThczAupGVwRmvAZKAAP/hBRsG9dgIGxWEnBQOs4Cx2chtxGW9WjQvf9UYZxRU6NYFsRUAvsoCK
xZqWSWEdfez0LWBxa4IIPsqWV7IJxpwu4ACzALu2S9Tqru12HdceGA1CGUmw0rf86x5ouM2tSWa6XenOdfNrU3IymvJEIElA6vBg
G+e+bVRk5uN05p5Q8lHOpN/tGd0/vSlm5k+YEf/I9bvT10BVzaarOmbzXC/4LcXKO8TKHV8fDnFu9/vwC+5gF8LHHeBtm/73J4q9
Y4zm/p756K++29T1OYDYzjj9SHxKfhQwrpEiD9LdOzvbcPPu9J2ZNbMmaewO0Mi0Os2/nr7maz43d83Fet+444SMS+6VS8m5qLSh
l/OgKdVlY199IIwwCth2CP6bKC2gx6087Ewa7NwHQ/2rvjFaVesdh1CtulCKuPVVXx+odpzEa9XFU2QG6ObGiWceKOcVt+jOvzs9
G0Ubf4PHeVQyj2rcozse3Z3KIxs6u9gziA6CAI6ez6nrPnyMIRqC2fXwuuVNajLu6/ihCKnHqnQQ/kBXzaJ2NGjD8pHu2WERs8vx
OT+P+Pmc6wetYRJu8zDpNaENQK5Jg/KSDyexFD7T8/gOkOiCu2DWgp0/0TSS/ejPKbQxUjHQ1x+j7j89EJqMU2SNw37lzqZpjfXy
nI7+YjO5P8NTT6pZUHhSBK2ydkIOY5/4Rxn7zjZGG3ufGS6T+EbIyp1dSxcXvG/w8lS67kCgC/zKim2+sfmOfumY1DxiNCcXPvFG
4bEEVcMLhMIUsJWVR250BrVE4AWcK+GVY3OJihWSa7BgsXJ91z7RA7IbeSRDGyvPboZYgzu76e+rQWmMbh8cgddkfuChcP3ZY3Or
Mg4lYpDQVJFySowjja9I5YH/mPIxl/WkfIri/j6S64hj8oAAUeqWF5cCia3UjPzOIZvwi60rwOk8jXzt7N8/9jttjWd0uoj/PCgL
Tct2DokwTax8PQVAycHzvX/wtHIuzX24/PI94VJtqr9IwIqhd9ZnJF2RZTTwIthKPPIeXjh0JyapA0+jivQnjj1S+e2YGr5ujBZb
n8ru0JuoRtWrgg5AUtdiWqTZroTxNGdp+lXyhC7A0ZmAD9cSwuiZxiEb1xRXjasn1+ZxFIklsNtWGVNMGGKx5dpCBEskvZw+FyUz
jb8f9+1KJDRVMnEk/nxeHtOXmiaRwUwufVeiRMVNvkP39HUGYvu+ctdhrdtiK3u59j2y0o/rhJW+aAtU9njBfgavOCJ8gEwP+DQE
6Y24h0ZqKCfaYXgJbbIUygRu/QXaw3YXugWQreAKxo1zhgQuT5hRgPqxxxKLOBejEryUh3fladw03QRZTJgOFkvLcaIkUPsnsSSM
LNMcCEtYAVQ+3IfjY2hRYYWXlC4qgPttpPHyMdojtHFNWqkEKNl/bVISoc0KQr1eF+SlxC0ERfYDlnCgNm5zu/cQhUsUMPnyKDD5
Mh5eNOFik+8CKC/5uf9lLDvIbv1DN5dfqCx3hGKexTBvfTV/5GHMv6VekPbxMnobVY2nZ7L5KFs+A3zKZVWjmg+gT9ms+DyIrvyc
m2/pcwql3HP+NjImSo3KjfX/ET0+D7hIPPVZYMtX/IZP96aksNDqAF+2/KZV08GWT6GDPQR6gKXUqISfNvcgFBxhBLykmqEICdwA
dEbnRVlJGsJ6gLB1Pn8SvqHhnA7L2Ru/Zu9k4HeljTQ3ldYUEqK2XdW23lt6q3KIcwK853tbOS9KUKUY8Vq0f2MY/At9n1Ba/L+B
ZerY4ymAUuKRR3zsOVRCqqXdLKahtlh8P7OLlmNMqtPn/QQJxewxQOVdt8azMEYmM6r0Jn8c1/wLgM2oDmsOEeM7kYqaqQQntylw
+lGzo3AMHvRGH9Yk6ZuKroQvFUo5ZNo6SikRK7iXgORNsM4BOd6UAIYYq1YqAYYAmMiGsqM6+NX4U7LRxyfqU+Ia1QuIppSPMJhs
32f5Y4r25DlMo6R6Y3wHlCnZ/TfgzLk7ZAHQfhgQ1p+Ru5uAGXQQmObTOElgDpnSGH3evk0ZHdfSnBahiNThCl19YTFUUUikE/hO
/SCHTmwuUhW8WTqdrlfqnD2X6kFpxNaEiUqudPy4SCNBgCio70N02n0EbBNM1+sF8FYQLwyrcYNNiMQSumNKVwYOINc0ZSRdxc3D
3ZIL4+SCgK9bGlO8UCCjjCEivoK35PNDArDVsWeg/M7irsU9dagzpO8Mb4YsTDFzdUip4FeQyQ+lEZ1/5yP2YYhWmghdDihEBkbs
KljxkrqilJeMRM5W812uvk1YyulJEcrttTca1z5o0ucpF57r2/rpjQxv+sKt0NjJFrGQzEGOAHt4o6lvLAcSo3XjVseXkry88gIG
t/5jQwZ/bEgip6s+QeTXRqlRGE+OeDRK635SuUVcnaf+uR7IEdqjlV8mTWJ2cmuc6O0mNSAArXK6CtJpBqNZ5Js6+rRQh+ypByYV
QNttogD64F5UXpmzSB3qNsl3gDyp8hC57R/91QnE+NF3TtotisduFZTO3dJH4PA0Ma4FGg+4BmqE2XnKtVuNy84okWNFIos3CtZn
IpEFje+FOFkZjefv/6XrYrUurGL7J15ufP7+p+PaXvdw/9Pp0v3Pbs/5//uf/4ofumzGTNuy6XyfOeV3HWarpOawfMPGtjVpSDq3
JOtUZB1FZksyx3LcQb/baffYvaLddzrdtu08XtwP3e7bABNtu9P1OpJLu+LSrnNpW3bHtfvd9oA9WizHa5eiekcz8soZseq3pPdK
+seZ2la/37YHboc9UipH6JQj9I849o85sofcO5bb7trd3qDXO5p7OUj73iBlr+4xx06d2LHajtvrewOX1YqQut0DF4c9WWwQk+rn
UNwzbdvQdNvtujbon9OZY3e8ntv12KPFcrzePzX1nuXZPbKfjtPr956VApJ23bbDHimVg/Utr91rI0K5HQz37GCebXd6iE7s0WI5
3uAbtuT1up1BeyB7PixiO31055Lp2CQz1zXKQt9gdOcSPuN6nV7bddoUMQeQHamkw9SVS/JB1HXbiKh2H6ba76DVk4e0aBvAHLxu
D7rHenTbskndtyTftDsDd4BF6ff6/U6nS62NexcqWb/x1JUzssLDTTPmOrbVczq207e7A6/drjo+8eGf1a4zQGH2N6jpqgPU632D
7HANgrms+w3i+hUJTMb9Bnnt+gSou40/8pkca8mcrtt45mMrc2xPXqOnYPzEV1Vyds8e9AewX2HK8IrXdr/b/Y7XBmJfG/bRdfse
Fro7aRzOb8ssALI+q5/fko0wtX2jiNzreOjc70m6+6+T8mxVRnwXFud5A9sedNxeVxrrI+e7bNy1+j2YYM+BQF2bug767c6ADLFr
T9j9o18SwHM6g8HA7knyjoU0AKslDl3n0en8V/tmk+NGDkPh/ZzCJyiIFCWKJ8hqDpFddgNkM9fPR5V/ynbZHiRozKa4aKDdqqKe
SD4+ymgp7+BAKjC7x1x3/+sVTn5cRWoVdwmSO6ur78NhLUFsoD7vD+oRHRFzf09wZPHe8Wkxl+fTjh6S+gTnnDa78QlJknbzVlvR
jmuY74JR6F198Fqbj+rSupARBRcam5BBINWHqhE2K+vB7UJEQExOHdkXS4FISa9naPxNSQ3R01wmbjVeQXqO0VtIdUk9IZEf86gu
UuHz3u8h8TEBs64RrZjWTBl28x5T/0NM8yJsL0rZOaJZIV0Hu2G/Vzhs1EtF0+h8jK7biE+fAbvBCT4WFLSIJfqWaOQlGpHslmuE
ygiPuoumkAd013VZJ1N9H81jgN6iAUzQ9tea8iVYIAj+3O8VjS+dTCt9gAgRmFilfkDTfwfN9kuWG8Hdrn6oue6OuNDGwVqcy2Re
BZFClu6IMn+gS86InO4uh+bzjeyqMagx6WsQ9++Kcmes8RRVPqIHpXh6uiJKkUI1Mh+VYdprX7lk56ro8j4JQ2mlsmptDzFx2CDW
JYZCAXlWnCpyaK64QEbfNCemiPqgymzm2T3mfIM04HYbqTfWOnyPmT3SCNAg6JcdzIYoGtQASqWTWuM/QNZSvEg33UK+48kNaGiQ
ppJS0OHx4jo2cR5L5Eza+rDehli/ZfwGc4OU6FMIm07emiXbvALN6jFC4XJKhKJNRaZjB3cyD77ZT6e10Crohq9wEy7eRqKi5djk
qPvA76MNWdZS6qApdSNPRt1Em0zj0KlAIX+VnJsU+Qi8wJ/GErFR1DJd3gEvRhZSDMoBUBj1E/ComuMchPsJN80Jmib0W9xbxr1L
cu2IEOXlyNqwu2iXYl6BxM8qre5Em4MxRkzrRR294Wvlv87wEtZaNge6FtvUfcCI8+LkTtVGvTICv0Is+Y4xKaXyU3wX8WNZ80o4
hWNN2vBM0GugGaJ4HY1dU/DDdDuBjoX6q8xrWffUwWTsD5gtMqWcdtX2mOyGOWfSnv/++wkyrSMZ96/r9djp2+n7VG0/f/xzElrN
0pgH0bSUASPZvznjPZifXl2YzYlnJT10ECOP+fzu5Obt74/e6MDwPKlNzgKP7H7jDT8Ulg4JJj4O9sFbYtOzt8EwCavR4bO9B63h
K7BdvElLRms9qacEonsFR7N20ZDUGiVFyGt3dEfyfSQ6OmBb6+gBm529cYzwVa7WHESRZF8C7uJOqPHIegQBTRH5sYITKo8WxETM
NiCIN6FrC6qcoBlLq7c2q+ExK/vZXwpD8cap5fRNY7SvwbdxqEkkiBKpsLfo6g9NWmncTkATIoz9Nn6o1zoa8R70k7F+i/h/31Ie
dthhhx122GGHHXbYYYcddthhf2K/AHKK8pkAUAAA
END_PAYLOAD
