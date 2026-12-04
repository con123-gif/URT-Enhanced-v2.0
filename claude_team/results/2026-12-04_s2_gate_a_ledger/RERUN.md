# Sandbox re-execution of every certificate the ledger cites

Executed 2026-12-04 between 09:23 and 09:34 UTC in Claude's cloud sandbox, in a detached git worktree of `56b115c`
(the s2 claim commit; `research_archive/` is identical to `452b929`). Each check ran with its own `run` command and
`timeout` from `research_archive/cathedral_arf_runner/registry.toml`, with OPENBLAS/OMP/MKL threads set to 1 as
the orchestrator does, six at a time. Python 3.13, sympy 1.14.0, mpmath 1.3.0, python-flint 0.9.0. The worktree
had no modified or untracked files afterwards.

| Row | Check id | Exit | Seconds |
|---|---|---|---|
| Q11-Q12 | `research.signed_a5_covariance` | 0 | 8.6 |
| Q11-Q12 | `research.signed_dictionary_classes` | 0 | 14.3 |
| Q57 | `research.q57_native_clock_geometry` | 0 | 2.1 |
| Q58 | `research.q58_native_coupling_curvature` | 0 | 1.8 |
| Q59 | `research.q59_time_generator` | 0 | 2.0 |
| Q61 | `research.q61_inverse_limit_lifts` | 0 | 31.6 |
| Q62 | `research.q62_lift_carrier` | 0 | 115.1 |
| Q64 | `research.q64_conditioned_selection` | 0 | 33.5 |
| Q64-A2 | `research.q64_a2_native_conditioning` | 0 | 0.1 |
| Q64-A2B | `research.q64_a2b_native_path_likelihood` | 0 | 0.1 |
| Q64-A2C | `research.q64_a2c_native_lift_partition` | 0 | 5.4 |
| Q64-A2D | `research.q64_a2d_reversible_normalizer` | 0 | 3.8 |
| Q65 | `research.q65_horizon_selection` | 0 | 44.9 |
| Q68 | `research.q68_native_bridge_polytope` | 0 | 0.5 |
| Q69 | `research.q69_native_lift_clock_spectrum` | 0 | 0.0 |
| Q70 | `research.q70_native_clock_fixed_space` | 0 | 0.7 |
| Q71-Q74 | `research.q71_q2_clock_mixing` | 0 | 3.4 |
| Q71-Q74 | `research.q71_native_q3_clock` | 0 | 2.3 |
| Q72 | `research.q72_time_reversal_bridge` | 0 | 55.4 |
| Q73 | `research.q73_joint_clock_bridge` | 0 | 35.7 |
| Q75-Q81 | `research.q75_native_q3_sigma_commutator` | 0 | 3.1 |
| Q75-Q81 | `research.q76_native_hidden_commutator_overlap` | 0 | 3.1 |
| Q75-Q81 | `research.q78_eight_dictionary_hidden` | 0 | 6.7 |
| Q75-Q81 | `research.q79_native_nonlinear_pair_source` | 0 | 2.7 |
| Q75-Q81 | `research.q80_native_hidden_source_selection` | 0 | 6.2 |
| Q75-Q81 | `research.q81_native_all_five_source_radical` | 0 | 25.9 |
| Q77 | `research.q77_exact_clock_split` | 0 | 123.4 |
| Q82 | `research.q82_oriented_source_weights` | 0 | 55.5 |
| Q83 | `research.q83_native_hidden_clock_quotient` | 0 | 2.0 |
| Q85 | `research.q85_chronology_coefficient` | 0 | 56.8 |
| Q86 | `research.q86_parity_history_energy` | 0 | 62.2 |
| Q87 | `research.q87_coefficient_elimination` | 0 | 2.2 |
| Q87 | `research.q87b_native_bridge_parity_rayleigh` | 0 | 2.2 |
| Q87 | `research.q87c_native_bridge_singular_spectrum` | 0 | 3.9 |
| Q87 | `research.q87d_native_parity_commutator` | 0 | 1.5 |
| Q87 | `research.q87e_native_parity_energy` | 0 | 3.1 |
| Q87 | `research.q87f_native_bridge_trace` | 0 | 1.5 |
| Q87 | `research.q87g_native_second_moment` | 0 | 2.4 |
| Q88-Q90 | `research.q88_q89_engine_recovery` | 0 | 6.9 |
| Q88-Q90 | `research.q89_exact_source_all_dictionaries` | 0 | 34.1 |
| Q88-Q90 | `research.q90_exact_native_fourier` | 0 | 56.8 |
| Q88-Q90 | `research.q90_source_clock_energies` | 0 | 5.1 |
| Q91 | `research.q91_bridge_loss_sequence` | 0 | 61.9 |
| Q92 | `research.q92_clock_overlap_reading` | 0 | 54.6 |
| Q93-Q96 | `research.q93_primitive_clock_trace` | 0 | 0.1 |
| Q93-Q96 | `research.q94_native_hidden_clock` | 0 | 4.7 |
| Q93-Q96 | `research.q95_source_carrier_exact` | 0 | 19.5 |
| Q93-Q96 | `research.q96_original_action_mismatch` | 0 | 0.3 |
| Q97 | `research.q97_face_locality_exact` | 0 | 2.5 |
| Q98-Q103 | `research.q98_recovered_asymmetry` | 0 | 19.1 |
| Q98-Q103 | `research.q101_moving_arf` | 0 | 47.7 |
| Q98-Q103 | `research.q101_magnetic_factor` | 0 | 48.7 |
| Q98-Q103 | `research.q102_born_current` | 0 | 46.9 |
| Q98-Q103 | `research.q103_alltime_spectral_counting` | 0 | 42.4 |
| Q99 | `research.q99_native_parity_rigidity` | 0 | 3.2 |
| Q104 | `research.q104_clock_transport` | 0 | 107.3 |
| Q112-Q118 | `research.q112_clock_g5_leak` | 0 | 106.4 |
| Q112-Q118 | `research.q113_native_mixed_spectral_variance` | 0 | 102.0 |
| Q112-Q118 | `research.q114_hidden_distance` | 0 | 1.4 |
| Q112-Q118 | `research.q115_native_a5_four_pole_source` | 0 | 99.6 |
| Q112-Q118 | `research.q118_native_complement_spectrum` | 0 | 1.9 |
| Q118b | `research.q118b_quartet_multiplicity` | 0 | 92.8 |
| Q119 | `research.q119_native_contact_scale` | 0 | 2.4 |
| Q126 | `research.q126_kinetic_clock_no_go` | 0 | 1.3 |
| Q127 | `research.q127_unitary_connection` | 0 | 5.2 |
| GC-1124 | `research.native_h64_clock_markov_obstruction` | 0 | 1.2 |

**66/66 exit 0**; summed wall time 1701.7 s (longest: `research.q77_exact_clock_split`, 123.4 s).
