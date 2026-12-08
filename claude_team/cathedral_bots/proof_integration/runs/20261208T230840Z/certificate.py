#!/usr/bin/env python3
"""Full-carrier displaced Gaussian clock–vertex–history vacuum.
Conditional candidate, 20261208T230840Z. Manager reproduction requested; not promoted.
Reproduce: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > /tmp/nov7.py
OPENBLAS_NUM_THREADS=1 python certificate.py /tmp/nov7.py
Python NumPy SciPy. This wrapper checks the executed source hash and runs it.
No RH work, measured inputs, target insertion or physical gate closure.

Provenance: read branch newtons-cathedral AGENTS.md, claude_team/STATE.md and leading
docs/RESEARCH_STATE.md. Seven requested Dec8 packages inspected at report level;
private checkpoint title search yielded unrelated text. Earlier mounted 135855Z
and published integration 200009Z (8fb8da94c73cbf91ed4975d69d75053aee0b8ce4),
185833Z, 165835Z reports read. Sibling energy_exchange 224852Z
(69eef41b27a96c2e1aa5784bc55ec2eb5c1d9dc7) report read; hidden-selector 224356Z
and physical-observables 225602Z bundle headers inspected, not decoded.
Full historical and CI reconciliation incomplete. Source NOV7:
research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py
blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348. Geometry prefix only without Delta/eta.
Literal geom_energy cochain stiffness K (curl edge block plus Cbridge).
All 190+64 complex internal modes on all 24 sites retained including 47+2 flat
channels; source rank 8, both complete history quartets. Unit source gains and
omitted rail-dependent entropy are stripped-action hypotheses. Canonical real
coordinate field kinetic term and uniform-gauge holonomy rotor M=1, hbar=1
(M=2 control) are hypotheses, not derived physical time or inertia. Full
local Gauss projection not established; global neutral and large gauge seam
covariance retained.

Construction: l_q(k)=2r^2[1-cos(2pi k/N-q Phi/N)], r=pi/e, N=24.
Positive wavefunction precisions W_z=sqrt(lambda+l_1+e_z^2),
W_y=sqrt(nu+l_2+e_y^2); positive e_z,e_y are variational widths, NOT Hamiltonian
mass regulators. Conditional normalized Gaussian z and Gaussian history y
with means m_s=t_s h_s, h_s=P_s (C Plinear z)^2 (history isometry implicit).
Multiply by normalized periodic rotor F. Square integrable with all polynomial
moments; no flat fields deleted. E|z|^2=1/W for each complex Gaussian.

Write X=C Plinear on native vertex coordinates, G=XX^T,
C_d=E[f_(j+d) f_j^*], f_j=X z_j, from native K eigenvectors and Fourier
covariances mean_k exp(2pi i kd/N)/W_z. Circular Wick gives
H_s(d)=2 Tr[P_s(C_d elementwise squared)], J_s=Tr[P_s(C_0 elementwise G)].
Exact energy functional within this ansatz:
 E = integral dPhi (|F'|^2/(2M)+|F|^2 [
     E_G+g_Phi/(2M)+sum_s(B_s/4-B_s*t_s+A_s*t_s^2)])
 E_G = (1/2) sum_modes(W+actual_stiffness/W)
 g_Phi = (1/4)sum_complex_modes(partial_Phi log W)^2
 B_s = N H_s(0)
 A_s = N[mu_s H_s(0)/2 + r^2(H_s(0)-Re(exp(-2iPhi/N) H_s(1)))
           +2 mean_k W_ys J_s], mu=(18,16).
Proof: cubic averages to -B_s t, contact B_s/4; displaced quadratic gives
first two A terms. Real-coordinate derivative of conditional Gaussian gives
(1/4) E Tr[J_m^T W_y J_m]; holomorphic derivative doubles real trace and
factor 2 in derivative of f^2 gives final A term. Cross terms vanish by
centering. Normalized real Gaussian metric (partial log W)^2/8, doubled
per complex mode. Displacement independent of Phi in site coordinates.
Optimal t_s=<B_s>/(2<A_s>) for fixed F and widths; F solves periodic
scalar Sturm-Liouville ground problem. Smooth potential and compact circle
give compact resolvent and unique positive ground. Continuum evaluated
functional is variational upper bound, not exact vacuum; FD energy estimates
not certified bounds. Width minimization numerical, not fitted to observables.

Second constructive repair: m_s(k)=(a_s+b_s*l_2(k))*h_s(k).
H_s(k)=FFT_d H_s(d) nonnegative. Per-mode quadratic coefficient
A_sk=(mu_s+l_2) H_s(k)/2 + 2 W_ys(k) J_s; linear coefficient H_s(k).
Additional rotor kinetic cost from Phi-dependent displacement is
sum_sk W_ys H_s(k) (partial_Phi t_s(k))^2/(4M), from variance 1/(2W_y)
per real component. Fixed-F optimum positive 2x2 normal equations per
sector; constant limit reproduces original computation. Actual covariant
Laplacian used, not target matching. Energy reduction .0198551 at fixed
widths confirms nonlocal variational improvement.

Results: full-carrier large gauge scalar checks and independent Wick Monte
Carlo passed; rotor residual <3.1e-11. Grid 48/96, source-off, inertia 2
controls. M=1 source norm fraction P5 .14406979, including Gaussian
background .51166593; dispersive shift .14435275. Norm fractions are NOT
particle populations or reverse rates. Internal sin-loop response .29392653
is frozen conditional matter ansatz response, NOT external conserved Q161
Wilson charge or a fully reoptimized quantum susceptibility. No physical
gate closure. One MC seed, finite grid and variational shape, no certified
ground accuracy or independent reproduction. Next: non-Gaussian vertex
Jastrow/width mixture with full kinetic metric and energy variance; derive
holonomy inertia from constrained gauge evolution. Manager audit requested.
No original files, RH archives or schedules changed.

Verbatim local stdout:
source 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 nulls 47 2 source rank 8
Wick MC [8.63190958 1.3311204 ] exact [8.6363035  1.33605799] relative [-0.00050877 -0.00369564]
case n M source 48 1.0 True widths 0.060295218127304255 0.10226073202071828 t 0.024206187970052178 0.02527160786652836 energy 17354.869469056735 gap 1.8870592911807762 loop 0.8503512686821275 chi 0.2931396951105365 source power 0.005160879539197736 0.0008686768914104029 background 0.8823361454602391 0.9290316498612842 source fraction5 0.14406978380709648 raw fraction5 0.5116659413287846 residual 1.2831158494525652e-11
case n M source 96 1.0 True widths 0.060342024984102176 0.10233736488910793 t 0.024206175430275905 0.025271594236934463 energy 17354.870708317496 gap 1.88633460057099 loop 0.8497451417094767 chi 0.29392653165645416 source power 0.005160867465032179 0.0008686749249366921 background 0.8823358067613347 0.9290312539205773 source fraction5 0.14406979315409985 raw fraction5 0.5116659331671123 residual 1.5379060246105606e-11
refinement [1.23926076e-03 7.24690610e-04 6.06126973e-04 7.86836546e-04
 1.20741656e-08 1.96647371e-09 3.38698904e-07 3.95940707e-07]
case n M source 96 1.0 False widths 0.05884967347775697 0.10228924088824529 t 0.0 0.0 energy 17296.832300097652 gap 1.9019348417459696 loop 0.852778360159911 chi 0.2832489167774255 source power 0.0 0.0 background 0.882336019487473 0.9290315025984865 source fraction5 0 raw fraction5 0.5128895661818093 residual 3.0333744306145803e-11
case n M source 96 2.0 True widths 0.04717194778431755 0.07853135293511831 t 0.024209430598471547 0.02527514725793752 energy 17354.1322318096 gap 1.8003070214144827 loop 0.9080983473900783 chi 0.24194798263753878 source power 0.005163943594369211 0.0008691775244870616 background 0.8824288353072375 0.929140006696014 source fraction5 0.14406764050708062 raw fraction5 0.5116682326987685 residual 1.3954852716520072e-11
PASS
dispersive dimension 1 coefficients [[0.0242061754302759], [0.025271594236934456]] energy 17354.870708317478 power [0.00516087 0.00086867] fraction5 0.14406979315409982 iterations 1
dispersive dimension 2 coefficients [[0.027097558082681567, -0.0010408368902299577], [0.028482865058102252, -0.0011493953380242187]] energy 17354.850853180167 power [0.00526302 0.0008879 ] fraction5 0.14435274895767872 iterations 1
DISPERSIVE PASS
"""
import base64,gzip,hashlib,sys
DATA = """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"""
if __name__ == "__main__":
    raw=gzip.decompress(base64.b64decode(DATA))
    assert hashlib.sha256(raw).hexdigest()=="45e197a234a1e4e0c7ce6be3edb802538be639bcb049dae3db8e8e3a4d8001ab"
    exec(compile(raw,"run.py","exec"),{"__name__":"__main__"})
