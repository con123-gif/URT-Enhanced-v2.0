# Mass as local dimensional lattice transformation — Cornelius Lytollis
2026-12-10
Correction: the Cathedral is the organizing framework; the proposed local dimensional lattice transformation is a mechanism of mass, not a transformation of the entire Cathedral.

Minimal conditional model: cubic propagation lattice with two internal sites and unit bonds. H(k)=2 sum_j(1-cos k_j) I + [[1,-1],[-1,1]]. Eigenvalues omega²=2 sum_j(1-cos k_j) and 2+2 sum_j(1-cos k_j). Internal eigenvectors (1,±1)/sqrt(2). The antisymmetric mode has rest frequency sqrt(2) and low momentum dispersion omega²=2+|k|²+O(k⁴). No fitted parameters, but unit bonds, internal doublet and product lattice are assumptions. The doublet is present everywhere in this model; no local dimensional transformation, self-trapping or physical mass threshold has been derived. Internal parity prevents mixing in the exact symmetric model, not under arbitrary perturbations. An optical branch can exist in lower spatial dimensions too. This is a conditional analogue, not proof of URT.

Executed NumPy eigenvalue check at k=(k,0,0): k=0: 0,2; .01: .0000999991667,2.0000999991667; .1: .00999166944,2.00999166944; 1: .919395388,2.919395388. Reproduce with np.linalg.eigvalsh(np.array([[1.,-1.],[-1.,1.]])+2*(1-np.cos(k))*np.eye(2)).

Next gate: derive a mobile localized dimensional defect from the organizing dynamics rather than impose a uniform internal fiber. Preserve existing archives; RH remains suspended.
