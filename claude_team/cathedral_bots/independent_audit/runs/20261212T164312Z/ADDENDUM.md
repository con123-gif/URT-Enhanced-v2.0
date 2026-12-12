# Addendum: exact nondegenerate native support and receipt
The support asymmetry does not depend on collapsed transverse directions. On the actual periodic 3x3x3 lattice, replicate b,c and rational temporal vector from REPORT.md along y,z. All 648 native triangle residuals and 162 boundary square fluxes checked exactly. Reverse contradiction: at x=1,z=0, fix s_x=-1,s_z=0 and sum y-directed bottom minus top residuals along the three-site y cycle. Temporal u_minus(x,y+1,z)-u_minus(x,y,z) telescopes modulo 2pi, while the difference in prescribed boundary link sums is (63/10)delta. The total admissible residual budget is 6delta, strictly smaller; native delta < pi/(63/10). Thus no periodic compact temporal assignment in reverse support. The boundary obstruction is a Wilson-loop mismatch, hence gauge invariant. Forward strict feasible volume and reverse zero hold on open boundary neighborhoods. Extends to periodic x sizes multiple of three and transverse y lengths with (21/10)N_y delta<pi, by replication. No continuum or charged determinant inference.

Exact executed stdout (python native_support_3d.py):
3x3x3 distinct spatial vertices 27 triangle residual count 648 max residual 19/20
boundary square checks 162 max flux 4/5
reverse cycle mismatch 63/10 delta; triangle budget 6 delta; impossible whenever delta<pi/(63/10)
native asymmetric support extends beyond collapsed 1-site directions

Main report commit 7b5e666f1b5ecfea96566068e23b5e8d0edebdf4, readback blob 45f61bcef1e5a4459c3fea3b042adf39d1d7f497.
Replay commit e759a6f0ca4fb2538210204c7a93cf5c334701d2, readback blob 483c143c3c489d9e523c272138a6ed19e909cc23, exact text matched. Decode base64 -d REPLAY.tar.xz.b64 > replay.tar.xz; SHA256 b2034ccc53d9c8a84d0488f556ea74e232e1e593a06b8a32355155a3c11d8c22; tar xJf.
Last executed native 3D proof 16:52:46 UTC, wall pickup-to-last-calculation proxy 574 seconds (includes retrieval and publication, not active time; <600s target, no padding). Private backup created, no schedule/RH edits. Manager review required; no qualifying physical breakthrough.