# URT replication, energy and inertia

Research archive for 20–22 December 2026 · Newton’s Cathedral · **Physical status OPEN**

The five-step copy rule preserves the product of five successive values. A prepared rotation can remain confined in the coupled model. The calculations do not derive spontaneous formation of a stable particle or its translational inertia from replication alone. A growing graph and its contact changes need separate justification.

## Start here

| Question | Record |
| --- | --- |
| What is conserved, even at zero? | [Five-step identity](files/URT_closure.md) · [Exact check](files/URT_closure.py) |
| What does the 144° phase do? | [Rotation](files/URT_phase.md) · [Spatial transfer](files/URT_spatial.md) |
| What happens across the connected hierarchy? | [Coupled energy model](files/Cathedral_joint_test.md) · [Stability](files/Cathedral_stability.md) |
| Does frustration create the confined mode? | [Paired spins](notes/URT_twin_replay.md) · [Formation test](files/URT_twin_test.md) |
| Can the confined rotation move? | [Mobility tests](notes/Cathedral_mobility_replay.md) |
| Can growth change the outcome? | [Changing contacts](notes/URT_growth_transfer.md) · [Conservative transfer](notes/URT_conservative_transfer.md) · [Fourteen to fifteen sites](notes/URT_site15.md) |

## Download and restore

112 original files are in [files](files/). The other four ZIPs are in [parts](parts/) because of a transfer size limit. After downloading this folder, run `python3 restore.py` here to reassemble those ZIPs in `files/` using only the Python standard library. The script checks SHA-256 digests and leaves existing files in place. The four inventory rows link to the individual parts in order.

## Reproduce the archive checks

From this folder run `python3 verify.py` with Python, NumPy and SymPy. The script checks the SHA-256 manifest and ZIP integrity, then runs the scalar closure certificate and checks the saved 15-site data. These checks ran locally during archival. They do not rerun every simulation or validate physical identification.

The originals include 60 replay and analysis ZIPs, 37 figures, 12 reports, five Python files and two HTML demonstrations. Each ZIP is an independent snapshot. Extract it into its own folder and follow the included instructions. The [reading copies](notes/) collect the Markdown inside each ZIP with figure links adjusted for browsing. Some intermediate results and logging paths are historical. The [checksum list](SHA256SUMS) covers the 116 originals.

## Inventory

### 2026-12-22

| Original | Reading copy | Bytes |
| --- | --- | ---: |
| [Cathedral_joint_replay.zip](files/Cathedral_joint_replay.zip) | [Read](notes/Cathedral_joint_replay.md) | 3,196,243 |
| [Cathedral_joint_test.md](files/Cathedral_joint_test.md) | — | 14,130 |
| [Cathedral_mobility.png](files/Cathedral_mobility.png) | — | 140,304 |
| [Cathedral_mobility_replay.zip](files/Cathedral_mobility_replay.zip) | [Read](notes/Cathedral_mobility_replay.md) | 2,150,111 |
| [Cathedral_transport.png](files/Cathedral_transport.png) | — | 177,348 |
| [Cathedral_twin_mode.png](files/Cathedral_twin_mode.png) | — | 255,453 |
| [URT_closure.md](files/URT_closure.md) | — | 3,954 |
| [URT_closure.py](files/URT_closure.py) | — | 1,961 |
| [URT_conservative_transfer.zip](files/URT_conservative_transfer.zip) | [Read](notes/URT_conservative_transfer.md) | 3,703,502 |
| [URT_dynamics.png](files/URT_dynamics.png) | — | 152,246 |
| [URT_dynamics_replay.zip](files/URT_dynamics_replay.zip) | [Read](notes/URT_dynamics_replay.md) | 241,331 |
| [URT_growth_transfer.zip](files/URT_growth_transfer.zip) | [Read](notes/URT_growth_transfer.md) | 4,290,029 |
| [URT_phase.md](files/URT_phase.md) | — | 6,875 |
| [URT_phase.png](files/URT_phase.png) | — | 186,186 |
| [URT_phase_replay.zip](files/URT_phase_replay.zip) | [Read](notes/URT_phase_replay.md) | 285,339 |
| [URT_site15.zip](files/URT_site15.zip) | [Read](notes/URT_site15.md) | 503,110 |
| [URT_six_sites.png](files/URT_six_sites.png) | — | 199,037 |
| [URT_spatial.md](files/URT_spatial.md) | — | 11,556 |
| [URT_spatial.png](files/URT_spatial.png) | — | 195,891 |
| [URT_spatial_replay.zip](files/URT_spatial_replay.zip) | [Read](notes/URT_spatial_replay.md) | 3,294,785 |
| [URT_twin_replay.zip](files/URT_twin_replay.zip) | [Read](notes/URT_twin_replay.md) | 1,559,604 |
| [URT_twin_test.md](files/URT_twin_test.md) | — | 7,084 |
| [URT_twin_test.png](files/URT_twin_test.png) | — | 189,350 |
| [URT_twin_test.zip](files/URT_twin_test.zip) | [Read](notes/URT_twin_test.md) | 2,209,473 |

### 2026-12-21

| Original | Reading copy | Bytes |
| --- | --- | ---: |
| [Cathedral_circulation.png](files/Cathedral_circulation.png) | — | 116,788 |
| [Cathedral_copying_replay.zip](files/Cathedral_copying_replay.zip) | [Read](notes/Cathedral_copying_replay.md) | 4,291,810 |
| [Cathedral_copying_test.md](files/Cathedral_copying_test.md) | — | 10,970 |
| [Cathedral_copying_test.png](files/Cathedral_copying_test.png) | — | 289,284 |
| [Cathedral_cubes.png](files/Cathedral_cubes.png) | — | 241,454 |
| [Cathedral_energy_bound.md](files/Cathedral_energy_bound.md) | — | 7,291 |
| [Cathedral_energy_bound.zip](files/Cathedral_energy_bound.zip) | [Read](notes/Cathedral_energy_bound.md) | 1,608,055 |
| Cathedral_formation_replay.zip · [001](parts/Cathedral_formation_replay.zip.001) [002](parts/Cathedral_formation_replay.zip.002) [003](parts/Cathedral_formation_replay.zip.003) | [Read](notes/Cathedral_formation_replay.md) | 21,518,194 |
| [Cathedral_from_rest.png](files/Cathedral_from_rest.png) | — | 159,813 |
| Cathedral_pair_test.zip · [001](parts/Cathedral_pair_test.zip.001) [002](parts/Cathedral_pair_test.zip.002) | [Read](notes/Cathedral_pair_test.md) | 15,902,837 |
| [Cathedral_pairs.png](files/Cathedral_pairs.png) | — | 244,355 |
| [Cathedral_quartet_controls.zip](files/Cathedral_quartet_controls.zip) | [Read](notes/Cathedral_quartet_controls.md) | 1,768,220 |
| [Cathedral_response.png](files/Cathedral_response.png) | — | 186,108 |
| [Cathedral_reversal_test.png](files/Cathedral_reversal_test.png) | — | 341,545 |
| [Cathedral_reversals.md](files/Cathedral_reversals.md) | — | 12,301 |
| [Cathedral_reversals.zip](files/Cathedral_reversals.zip) | [Read](notes/Cathedral_reversals.md) | 10,207,115 |
| [Cathedral_rotation.md](files/Cathedral_rotation.md) | — | 10,510 |
| Cathedral_rotation_replay.zip · [001](parts/Cathedral_rotation_replay.zip.001) [002](parts/Cathedral_rotation_replay.zip.002) [003](parts/Cathedral_rotation_replay.zip.003) | [Read](notes/Cathedral_rotation_replay.md) | 19,158,868 |
| [Cathedral_stability.md](files/Cathedral_stability.md) | — | 13,274 |
| [Cathedral_stability_replay.zip](files/Cathedral_stability_replay.zip) | [Read](notes/Cathedral_stability_replay.md) | 2,227,324 |
| [URT_balance.png](files/URT_balance.png) | — | 222,555 |
| [URT_balance_replay.zip](files/URT_balance_replay.zip) | [Read](notes/URT_balance_replay.md) | 3,969,687 |
| [URT_collision.png](files/URT_collision.png) | — | 149,827 |
| [URT_collision_choices.png](files/URT_collision_choices.png) | — | 92,315 |
| [URT_collision_test.zip](files/URT_collision_test.zip) | [Read](notes/URT_collision_test.md) | 156,540 |
| [URT_confinement.png](files/URT_confinement.png) | — | 169,299 |
| [URT_confinement_test.zip](files/URT_confinement_test.zip) | [Read](notes/URT_confinement_test.md) | 204,238 |
| [URT_conservation.png](files/URT_conservation.png) | — | 108,390 |
| [URT_conservation_replay.zip](files/URT_conservation_replay.zip) | [Read](notes/URT_conservation_replay.md) | 464,016 |
| [URT_contact.png](files/URT_contact.png) | — | 163,542 |
| [URT_copy_bridge.zip](files/URT_copy_bridge.zip) | [Read](notes/URT_copy_bridge.md) | 9,705,219 |
| [URT_copying_proof.zip](files/URT_copying_proof.zip) | [Read](notes/URT_copying_proof.md) | 2,341,263 |
| [URT_diagonals.png](files/URT_diagonals.png) | — | 214,223 |
| [URT_direction.png](files/URT_direction.png) | — | 136,554 |
| [URT_direction_balance_audit.zip](files/URT_direction_balance_audit.zip) | [Read](notes/URT_direction_balance_audit.md) | 165,842 |
| [URT_direction_test.zip](files/URT_direction_test.zip) | [Read](notes/URT_direction_test.md) | 158,806 |
| [URT_exchange_search.zip](files/URT_exchange_search.zip) | [Read](notes/URT_exchange_search.md) | 132,505 |
| [URT_exit_supply.zip](files/URT_exit_supply.zip) | [Read](notes/URT_exit_supply.md) | 619,190 |
| [URT_exit_transfer.png](files/URT_exit_transfer.png) | — | 128,519 |
| [URT_four_sites.png](files/URT_four_sites.png) | — | 140,177 |
| [URT_growth_feedback.zip](files/URT_growth_feedback.zip) | [Read](notes/URT_growth_feedback.md) | 6,321,710 |
| [URT_inertia_contact.zip](files/URT_inertia_contact.zip) | [Read](notes/URT_inertia_contact.md) | 171,736 |
| [URT_link_split.png](files/URT_link_split.png) | — | 134,087 |
| [URT_link_test.zip](files/URT_link_test.zip) | [Read](notes/URT_link_test.md) | 2,007,367 |
| URT_next_route.zip · [001](parts/URT_next_route.zip.001) [002](parts/URT_next_route.zip.002) [003](parts/URT_next_route.zip.003) [004](parts/URT_next_route.zip.004) | [Read](notes/URT_next_route.md) | 26,799,794 |
| [URT_open_line.png](files/URT_open_line.png) | — | 146,977 |
| [URT_open_line_test.zip](files/URT_open_line_test.zip) | [Read](notes/URT_open_line_test.md) | 159,056 |
| [URT_packet_replay.zip](files/URT_packet_replay.zip) | [Read](notes/URT_packet_replay.md) | 413,309 |
| [URT_packet_test.md](files/URT_packet_test.md) | — | 10,576 |
| [URT_replication_routes.zip](files/URT_replication_routes.zip) | [Read](notes/URT_replication_routes.md) | 2,491,790 |
| [URT_reversal_threshold.zip](files/URT_reversal_threshold.zip) | [Read](notes/URT_reversal_threshold.md) | 169,242 |
| [URT_route_interactions.zip](files/URT_route_interactions.zip) | [Read](notes/URT_route_interactions.md) | 1,609,900 |
| [URT_routes.png](files/URT_routes.png) | — | 146,273 |
| [URT_turn.png](files/URT_turn.png) | — | 164,586 |
| [URT_turn_test.png](files/URT_turn_test.png) | — | 141,948 |
| [URT_two_routes.png](files/URT_two_routes.png) | — | 131,998 |

### 2026-12-20

| Original | Reading copy | Bytes |
| --- | --- | ---: |
| [2026-12-20_orientation_and_closure.zip](files/2026-12-20_orientation_and_closure.zip) | [Read](notes/2026-12-20_orientation_and_closure.md) | 1,462,837 |
| [Cathedral_defect_line.zip](files/Cathedral_defect_line.zip) | [Read](notes/Cathedral_defect_line.md) | 1,215,364 |
| [Cathedral_ring.png](files/Cathedral_ring.png) | — | 165,867 |
| [D4_check.md](files/D4_check.md) | — | 4,478 |
| [Five_steps.png](files/Five_steps.png) | — | 174,636 |
| [Flat_replication.png](files/Flat_replication.png) | — | 188,888 |
| [Flat_replication_checks.zip](files/Flat_replication_checks.zip) | [Read](notes/Flat_replication_checks.md) | 207,107 |
| [Replication_and_D4_checks.zip](files/Replication_and_D4_checks.zip) | [Read](notes/Replication_and_D4_checks.md) | 2,227,398 |
| [URT_2_3_routes.zip](files/URT_2_3_routes.zip) | [Read](notes/URT_2_3_routes.md) | 139,782 |
| [URT_D4_cancellation.zip](files/URT_D4_cancellation.zip) | [Read](notes/URT_D4_cancellation.md) | 479,906 |
| [URT_beta_audit.zip](files/URT_beta_audit.zip) | [Read](notes/URT_beta_audit.md) | 2,303,713 |
| [URT_closure_and_rigidity.zip](files/URT_closure_and_rigidity.zip) | [Read](notes/URT_closure_and_rigidity.md) | 34,180 |
| [URT_closure_audit.zip](files/URT_closure_audit.zip) | [Read](notes/URT_closure_audit.md) | 732,160 |
| [URT_coupling_and_mass.zip](files/URT_coupling_and_mass.zip) | [Read](notes/URT_coupling_and_mass.md) | 835,578 |
| [URT_energy_generator.zip](files/URT_energy_generator.zip) | [Read](notes/URT_energy_generator.md) | 223,245 |
| [URT_exchange.png](files/URT_exchange.png) | — | 174,926 |
| [URT_first_exit.py](files/URT_first_exit.py) | — | 7,348 |
| [URT_five_return_bound.zip](files/URT_five_return_bound.zip) | [Read](notes/URT_five_return_bound.md) | 2,987,525 |
| [URT_frustration_tests.zip](files/URT_frustration_tests.zip) | [Read](notes/URT_frustration_tests.md) | 5,994,119 |
| [URT_hidden_D4.zip](files/URT_hidden_D4.zip) | [Read](notes/URT_hidden_D4.md) | 216,287 |
| [URT_imbalance_test.zip](files/URT_imbalance_test.zip) | [Read](notes/URT_imbalance_test.md) | 1,367,332 |
| [URT_inherited_memory.zip](files/URT_inherited_memory.zip) | [Read](notes/URT_inherited_memory.md) | 3,953,838 |
| [URT_joint_rotation.zip](files/URT_joint_rotation.zip) | [Read](notes/URT_joint_rotation.md) | 3,016,781 |
| [URT_lighter_mode.zip](files/URT_lighter_mode.zip) | [Read](notes/URT_lighter_mode.md) | 185,804 |
| [URT_mass_audit.py](files/URT_mass_audit.py) | — | 19,944 |
| [URT_ordering.zip](files/URT_ordering.zip) | [Read](notes/URT_ordering.md) | 5,313,486 |
| [URT_pentagon.html](files/URT_pentagon.html) | — | 5,936 |
| [URT_response.png](files/URT_response.png) | — | 122,448 |
| [URT_return_modes.py](files/URT_return_modes.py) | — | 14,179 |
| [URT_return_modes.zip](files/URT_return_modes.zip) | [Read](notes/URT_return_modes.md) | 206,925 |
| [URT_slow_mode.html](files/URT_slow_mode.html) | — | 6,779 |
| [URT_slow_mode.py](files/URT_slow_mode.py) | — | 10,925 |
| [URT_slow_mode.zip](files/URT_slow_mode.zip) | [Read](notes/URT_slow_mode.md) | 16,739 |
| [URT_trapped_response.zip](files/URT_trapped_response.zip) | [Read](notes/URT_trapped_response.md) | 725,562 |
| [URT_trapping.png](files/URT_trapping.png) | — | 175,800 |
| [URT_two_frames.zip](files/URT_two_frames.zip) | [Read](notes/URT_two_frames.md) | 303,278 |
