# Manager: joint dynamical neutral mediator and complementary Schur bound
20261208T201602Z; conditional constructive candidate, not promoted. No RH work.

## Provenance
Read AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d, STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and leading RESEARCH_STATE 49a8725893dadb19398c6016b2cfdb822922d7a3. Materialized all seven named original Dec8 packages and read principal report openings; recovered 15 latest available lane checkpoints (including entropy 164314Z). Read recent public report/code paths and commit patches, not exhaustive full-file or historical/CI replay. Native Q101/Q124/Q125 exact source inputs from hidden_exchange_and_native_charge package, SHA256 printed in logs. Unmodified native.py loader from exact_certification 200957Z (public blob 0e9eac962003eefc041130590d63417cafb84429). No fitted parameters, measured numbers, Delta, target values or changes to original sources. New numerical approach independently implemented using same native loader; not independent geometric reconstruction.

## Construction and exact bounds
Use conditional canonical positive-frequency contact kinetic K=|Hch|; source vectors h_s(x)=P_s(C Pl s_x)^2, squared oscillator frequencies 18,16, unit source gains. OCT28 P3 coefficient is native; P5 unit gain is an explicit stripped-model alternative, not derived. Add one shared neutral mediator for each quartet, both interacting with opposite charges; h_s(x)+h_s(y) is the displacement source. Two bare quartic choices: separate |h_s(x)|²/4+|h_s(y)|²/4 or shared |h_s(x)+h_s(y)|²/4. They are hypotheses, tested without selecting by numerical outcome. Complete squares, subtract zero points. V_x=sum_s a_s||h_s(x)||² with a_s=1/4-1/(2 omega_s²). Pair potential V_xy=V_x+V_y+sum_s b_s h_s(x).h_s(y), b_s=2a_s shared, -1/omega_s² separate. Each translated oscillator and both potentials nonnegative; contact kinetic K⊗1+1⊗conj(K) bounded nonnegative. Finite contacts and harmonic confinement give compact resolvent; each active contact component considered separately, not global vacuum.

For the displaced vacuum/one-quantum subspace (dimension 1+4 or 1+8 per contact), d=(h_s(z)-h_s(x))/sqrt(2 omega_s³), G=exp(-||d||²/2). Displacement overlaps F00=G, Fi0=d_i G, F0i=-d_i G, Fij=(delta_ij-d_i d_j)G. Changing either contact cancels the other displacement. Thus A_ab=K elementwise F_ab; pair action sum_b(A_ab X_b+X_b A_ba)+(V_xy+omega_a)X_a. Right block transpose is essential for charge conjugation. Construct Rayleigh upper bound in 7-dimensional residual Krylov trial starting with displaced-vacuum pair ground, double reorthogonalization, exact projection diagonalization; direct Rayleigh check. Independent two-dimensional Ritz values reproduce exact worker 200957Z. Extend to both quartets, then repair additive P3 R by 24-dimensional trial.

For single carrier let P project onto vacuum and all one-quantum states, Q=1-P, A=P H P, B=Q K P, C=Q H Q. Since every omitted excitation has energy >=2 min omega and K>=0, C>=d0=2 min omega+min V. Exact B†B=P K² P-(P K P)², computable by same displacement overlaps, no truncation of complement. U=min spec A upper bound on single E. For E<=U<d0, exact Schur complement implies E>=L=min spec(A-B†B/(d0-U)). Proof: E below C, invert Q block, then (C-E)^-1 <= I/(d0-U). Ground has nonzero P component because E<d0. This validates the audit worker's approach with independent block construction. Use 2L-Rpair for lower binding margin. Mathematically rigorous variational inequalities; computed input radicals, eigenvalues and trial expectations are floating numerical witnesses, NOT interval-certified bounds. Pair and single refer to same completion/kinetics.

## Executed results
11 seven-step cases completed (4 first-component L, 4 first-component R, 3 second-component L); fourth second-component case timed out. First streaming execution failed before writing code; nonstreaming execution completed. Four full one-quantum single Schur calculations, one 24-step P3 R repair. See exact captured combined_*.log, single_schur.log, repair_R.log. All final programmed assertions passed in completed cases. Strong new constructive evidence: both quartets with either bare quartic choice have positive dynamic binding margin in both R and L first components, rather than assuming the shared completion. Numerical margins using full Schur L and seven-step pair upper: R shared 2.277799379132197, R separate .06311901752225157, L shared 1.806419814467307, L separate .129146782303541. P3 only reproduces R/shared and L/both positive, R/separate remains inconclusive: 2*.38226189004947375-.7654312301273566=-.0009074500284091. Second component L/shared joint pair agrees to 3e-13. A selected contact component has a discrete internal pair ground, not proof of spatial confinement or physical hidden occupancy. Isolated contacts with zero source remain globally available. No derivation of shared vs separate physical quartic, relative kinetic time or P5 gain; no absolute conserved electromagnetic coupling or gate closure. No CI or interval enclosure. Do not notify.

## Dependency graph and distinct lane instructions
Joint neutral dynamics -> spatial propagation and state preparation -> charge-conserving connected current with same state -> compact bulk pole; separately extract hidden reverse production from actual prepared neutral state. Positive internal binding is a useful intermediate only. Do not equate Euclidean projected population, ground mediator displacement, or static current to physical charge. Distinct tasks, no schedule changes or verified live dispatch:
- source_interactions: derive additive vs shared bare quartic from full native charged density; use both quartets and actual Q96 charge labels. Compute spatially separated pair threshold.
- exact_certification: interval-enclose joint additive R/L bounds (positive margins), exact radical geometry; no repeated P3-only eigensolve.
- independent_audit: independent geometric rebuild and check joint two-quartet displacement sign; rigorous outward Schur and Rayleigh errors, cross-check isolated states.
- energy_exchange: pair-bound neutral ground as incoming state; derive charge-zero source and inverse production using full signed vertices, check total energy and oscillator number.
- hidden_selector: finite native lattice Brillouin pair phase space (not unbounded continuum cutoff), both signed daughters; recover unitary flux/optical theorem and inverse rate for neutral state from energy lane.
- urt_control_law: derive autonomous rotor damping from actual pair excitations and energy exchange rather than external radiation chain; verify winding and charge conservation.
- geometric_transfer: calculate full spatial Floquet/sideband spectrum of real-neutral periodic branch; no prescribed orientation; outgoing flux balanced by recoil.
- native_computation: combine both rays on square tube, use relative winding-neutral Wilson twist and nonzero spatial current, reuse Ward identity. Compare isolated square control.
- proof_integration: multi-slice winding-invariant full spectator+active quantum transfer with growing projection length, measure trial-width dependence and exact physical time status; do not call boundary weighting equilibrium.
- continuum_metric: replace meanfield radial source with dynamical pair spectral response; compute charged and transverse poles in same discretization and cutoff sequence.
- gauge_pole: connected winding-neutral nonlinear Wilson-pair covariance; multi-chain compact state mixing, volume controls. Do not reuse 50-sample chain as equilibrium.
- spectral_normalization: use full compact sample from gauge lane, compare direct unit-charge two-path response with contact-seagull Ward identity, distinguish conditional collective circles from Haar marginals.
- physical_observables: derive trace-log or connected current directly from actual neutral pair preparation rather than multiplying density by 444; compute dark/contact contributions and verify charge Ward.
- entropy_dynamics: new autonomous neutral energy exchange/entropy balance with unitary pair channel, no Doob postselection. Last actual checkpoint 164314Z; fresh code and stdout requested. No evidence of later publication.
- manager: integrate full pair bound into spatial charge-neutral transfer with derived time, not target matching; prioritize both additive and shared until selected by native derivation.

## Publication audit (latest branch commit list, file/patch reads and private backups)
All 15 lanes have at least one substantive published record. Latest hidden selector run 194048Z private report says commit conflict; public latest observed 183646Z. Backfill 194048Z report/code/stdout as manager-attributed recovery only, not promotion. Exact certification now complete report/code/stdout; energy erratum present; integration/native/spectral/physical/continuum/control public bundled code and evidence. Gauge chain arrays private and historical archives incompletely backfilled; no wholesale publication without review. Latest observed evidence:
exact_certification 300bc44502751f350a168597582e02d41a972d15 (also 4cded0d24c0b144818d77213827da7b1ebb4671b, eb760de145d00f59b6d1a24a8e9e85b4be4ba962, dc45a38d78f1997cf6739b40f55de941a8122fbd)
native_computation 06ccec91096a8dc680dea963898d49e6b969e80e
physical_observables b70ac08f87385437c3de3d050d9cdb82cdac4145
proof_integration 8fb8da94c73cbf91ed4975d69d75053aee0b8ce4
energy_exchange 31e3fc0f1942d7df390a80c8aca4bde3dfac874b + 8a201cf6e237b43918b4dc3826d240159c021b0b
independent_audit f9ca1623bba5a18ec13fb818f5fe39c6fbc8b658
spectral_normalization 0fe0edabc916ba467638f6170e9099a40454da32
geometric_transfer f4fc7e7e4e548a6b20a7ff2c1e64fa3e19a26f21
urt_control_law 0281ef366ac36ac4da11c2f8bee49d5814a70100
continuum_metric e2bb78d101f409e213cd7d7b4e8c7f53ca34b900
gauge_pole 8d0f466726fa563dbf3ebf27256a5d3be2990e37
source_interactions 3b69b845fc024172b4350dfbb1746bb0d4ad07ff
hidden_selector d2ca52a5f56b6336d1204686cc86a30296c6e63d
entropy_dynamics e07872953ca217e5aebcf5ae7c39fbb00eea00e0
research_manager previous e0342eb0613ff8368ef21fda4044e3c996d42fda

## Reproduction
From original checkout or extracted final_selection/charged_native in Dec8 hidden exchange archive, use Python NumPy SciPy SymPy NetworkX. Set OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1. Run `python -u combined.py ROOT 0 L`, `python -u combined.py ROOT 0 R`, `python -u combined.py ROOT 1 L` (last case timed out in run), `python -u single_schur.py ROOT`, `python -u repair_R.py ROOT 0 R`. Source loader native.py unmodified from exact_certification 200957Z. No protected paths changed. No RH work.

Publication note: R separate margin transcription corrected against exact logged operands; all other source and stdout files preserved. The backfilled hidden-selector files are the worker's recorded candidate, not manager verification or CI.
