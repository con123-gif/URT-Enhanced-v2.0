# E1 — reciprocal compact rotor enables native degenerate dark/bright pair conversion
2026-12-09 16:52 UTC. Conditional constructive calculation for Independent Audit and manager replay. No physical gate closure, no RH work, no target insertion or measured inputs.

## Provenance
Read AGENTS, STATE, opening RESEARCH_STATE, PROGRAMME and registry; manager 133500Z OPEN_PROBLEMS and 151410Z report (cda960dbede6126934461fe1f4fa1e39404e4297); own latest 155207Z checkpoint (fd5bcaed6a7bc62a92c09c09f041899b41f779ad), 125053Z recoil kernel and sibling hidden_selector 133535Z and entropy_dynamics 133319Z. All seven named Dec8 archives materialized and main report openings inspected, Dec9 excitation report text and replay README read. Library title search did not recover prior worker checkpoint, so public records used. Historical and CI reconciliation incomplete. Source NOV7 research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 verified. Only geometry prefix with Delta and eta definitions excluded executed. Prior E2 stress pickup completed in 145630Z/155207Z, so return to E1 quantum rotor repair: fixed-link classical bright/dark splitting and common-rotor work do not seed an exactly zero classical field.

## Native carrier and explicit extensions
The lambda=6 eigenspace of K=(D²+Cbridge)_vertices has numerical dimension 8 and F=C Plinear rank 5; thus 3 dark directions. Choose first nonzero projected standard-coordinate rays b,d in bright and dark subspaces, bright additionally requiring nonzero P5 square (indices 12,4, zero-based); Fd and P3(Fb)^2 vanish to numerical tolerance, g=||P5(Fb)^2||=.3146491287795638. One bright and one dark charge-one species, one charge-two hidden ray along P5(Fb)^2. Projected model discards other polarizations; not invariant under full nonlinear action and not unique preparation.

Conditional canonical time, equal stripped gains, unit masses. Cut native clock ring to a single open two-site bond, retaining two-neighbor diagonal stiffness (zero external coordinate boundary). Gauge away open-link phase. Impose Q0+Q1=0, e=Q0 and zero exterior flux; electric energy kappa e²/2, kappa=1 and 0,2 controls. Electric term is a model extension with unproved physical coefficient. For species X=a_+ + a_-†, z=X/sqrt(omega), omega=sqrt(6+2r²), Omega=sqrt(16+2r²), r=pi/e (native); J=r²/(2omega), Jh=r²/(2Omega). Hamiltonian free occupation energy (common constants omitted), compact electric energy, full coordinate hopping -J(X1†X0+h.c.) in Gauss basis (Jh for hidden), and local literal portal -g/(2omega sqrt(Omega))(Y†X_B²+h.c.)+g²/(4omega²)X_B†² X_B². Gauss electric link changes automatically with matter charge. Positive and negative total weighted charges both m<=M; project only final states of ordered monomials. Global cutoff can introduce spurious correlations. No bath flux, temperature, gain fitting or mixing imposed.

## Second-order constructive mechanism
Portal-off diagnostic: oriented D+_0 D-_1 and B+_0 B-_1 link pairs have equal unperturbed energy E=2omega+kappa/2. Only shared intermediate states in two hops are vacuum (energy 0) and double pair (4omega+2kappa). Each path product J². Hence
G_same=J²[1/(2omega+kappa/2)-1/(2omega+3kappa/2)].
For opposite orientation double pair has zero flux, so
G_opp=J²[1/(2omega+kappa/2)-1/(2omega-kappa/2)].
At kappa=0 both cancel exactly; positive kappa destroys cancellation without any imposed directionality. Same-orientation formula and sparse matrix agree within 1e-13 for kappa 0,1,2. At kappa=1, c=G_same=.001089421463026703, d=G_opp=-.001493700580593435. Individually neutral species sector has isolated fourfold bond-pair eigenvalue. Second-order effective block [[a,b,c,d],[b,a,d,c],[c,d,a,b],[d,c,b,a]], a=.15525075689246834, b=.20425247505993127 at M3. Orientation parity gives exact effective P_B(tau)=[sin²((c+d)tau)+sin²((c-d)tau)]/2, tau=epsilon² t for hopping scale epsilon. Max sampled .729147 on tau=0..2000. M2 omits virtual hidden link pairs and shifts common diagonal a by +.004653758807366626 only. Initial absolute matrix equality assertion failed; repaired to common scalar shift, explained by omitted intermediate, no fit/tolerance relaxation. M3 includes all intermediate states at this order. Finite-dimensional perturbation theory applies to isolated cluster as epsilon->0; infinite Fock limit not proved. This demonstrates coherent pair conversion rather than an irreversible rate or classical creation from exact zero.

Executed exact finite eigenspectrum at eps=.25,.125,.0625: M3 scaled eigenvalue maximum error .0191696,.00514273,.00131015, initial cluster projection .977065,.993653,.998369; max cluster bright transfer .693373,.718845,.726470. Omitted-state probability-error bounds 2sqrt(1-projection weight) .302883,.159331,.080771. Controls chosen for weak-link convergence, not physically selected scales.

## Retain projected portal: actual detuning and autonomous preparations
At zero hopping projected literal local portal splits dominant dark/bright link-pair eigenenergies by .0209560 (M3), exceeding conversion elements. Full finite eigendecomposition yields max sampled dark->either bare bright link pair probability for t=0..2000: at eps=0 <8e-28, eps=.25 .000121760, eps=1 .02853065. M2 values <3e-27,.000116620,.02621089. M3 diagonal-ensemble time averages (numerical grouping tolerance 1e-10) ~0,.0000594767,.0139850. No imposed resonance compensation; no infinite-cutoff convergence claimed.

Three preparations D link pair, B link pair and bare vacuum, 0<=t<=12, rotor-off and portal-off controls, M=2,3,4: 27 state trajectories, max norm error 5.18e-12, energy error 2.12e-12. M4 rotor+portal dark-prep max bare bright count .0203500 and hidden .00364052, but bare vacuum itself gives .02027565 and .00357873, so these short-time bare counts alone do not identify true dark-to-hidden conversion. M4 vs M3 max observable discrepancy .0009451; highest-charge boundary probability <6.9e-5. Preparations have different conserved energies. Finite coherent dynamics is not an attractor, collision/event fraction or physical hidden occupation. Full polarization/all-winding kinetics not delivered.

## Manager register
E1-ROTOR owner Energy Exchange, checker Independent Audit, B1/J1/T1 dependencies: extend to full five bright/three dark lambda=6 subspaces, all hidden polarizations, native portal detuning, matched conserved-energy dressed preparations and translation-resolved 24-link Gauss sector. Distinguish real dressed outgoing particles from bare vacuum fluctuations; derive actual return kernel and residence/event measures. Need same-action rotor/kinetic normalization, physical clock and independently reproduced unforced production with stable occupation and event fraction. E2 remains open; coordinate metric/scale dynamics with T2, not infer cosmological pressure from this finite cell. No gate closure, fresh CI, independent replay or lab observation. Original files, workflows, RH archives and schedules unchanged. No user notification.

## Reproduction
Extract base64 below to code.tgz; expected SHA256 0f50575ba99dc56e736c481021e03ce3bd89f58eead6caeb8f2a45454466ce95. Unpack; obtain original source via git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py. Execute OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u rotor.py nov7.py > replay.txt. NumPy/SciPy; results.txt exact executed stdout, last digits platform dependent. All final assertions passed; initial failed output retained in private backup. No original source republished.

BEGIN_PAYLOAD
H4sIAAAAAAAAA+1ca5PbxpX1Z/4KlP2BAAeE+oXXMHDJjmxpFSuS17Zsh8tSgSTIgcSXAJCaUSr/fc/tBkiQwxlJsZOt1JqxhmSj
0Y/7OOfcBivFuloX3ubms3/hi+EVKKXf8Tp556Fg4WfclyyQTHF8ZpxLxj+z2L9yUc1rW1ZpYVmfFet1dV+/D13/D319/vnnf02r
fJdZZZXPZqusLPuBNS7y+VX1YJoWb6xNsX6dTapsahXZJMe3Sbqw3m7TVbVdWgWFjzXJFgsPI3Xy5WZdVFZ5U7pXaXm1yMduXmVF
tV4vSistrbzqzIr10tqkFV206v4v8LW5d7Vdbm6o72pj+paY9MYrN2lRZs0Nk/X61TKtivzanebpvLzd01vkq3Qxb27IrjfLV8vt
oso3i5vOJqEZbSzTS4v5bshHzsAq0nfJxiuydPpqfFNlpY22tCyxeqvei1depdwed8eL9djqXpRVYS+ylY0bHcfLVpP1NLOdi3H3
f1j3ghq9q+x6ms+zsrKdJOmGM8HHYz9j04lS6ZiN0yANxxFCPsikUrNowmIhVdTtlAlu96aZGRE7WuSV3f3C+vEKbkqXmRUo6yov
Yfo8K7vOkI0GqzL5+z8G2XU2sbv/s+p6r9f5yl5YM3hnYeUrqzSjwCq0MyufWat1ZS08iv6qfJfDHHb3Ubao0qTrdjN6cxzHXZVO
J59eJ6uNN1mvJmmVrfDPHuJ7WqSreWbPh931bFZmVXfktj5f4PPL7sjRK5jTClblsDvP1svuyNuliy0tA2b/S2LThUfd0cP6/YLe
/4wInM4zDEBT5devbKzCxT9nNPg20T3qO17QltKiOxq8c3+idRrHexki2P6LM3iZ/DS8dNNxab/rB86feNaPRoNXbrlzX161upe7
qf3tw5fubLtYmNCaZGXyY7HNnEEdBS/J/5sM0ZIkkZWupla5Xdrl7kuMGcPBfufr5OXDl1fDS3/k/Th4ZL74l/jS+cKaZkiEZb6C
2/JJK6nggBXybNofp2VeIgpvSsue5UWJVFiv3mfF2iLv7L+88K0S2VdkTodM+5pMazzhM+eyY42Trx9+PXyNiGjtbrUulvbY6Wi/
03oj9LTGD5LVwJol2PjY6fXEYH56izawD0vPcC/dPDc3j5Emb/T8b07nnyaPHj4avjkz//Ro/ilNbsap7XvS/duHU+0uLrStz61M
6pW1Os2/ZJ1ChwcFhLVeZvOUllG+LSo7uBC9olc4g+fLfRvfNz5N8PbAFj19E75fNQ3Pl05nU+QrpODKQCX2+6aNkV3Xd6XbzVdT
ipqu+9p943bnftedu109XNfVb273ufn2fOl2n3bdp+5ssS2vTJghRjZXN2VO8LreZKs+totZKCourSx5y1zrLbt4yxPmWW+BgNtV
VVqP3K/dJ9bFg76H22GEJRDDqtdxaZUAX2Y9urAe9a2vL6yv+9aTC+tJ39UXuIYSr7PBEpIhc4Wr3MCNXA40QZxSI8eufDd0Y5dz
5BelVKWbOXrrv6PONJthMcuNvXTflRQANbS8Ky9NyCyThF3e5NliatkURUVWbYtVRwPD9SF6lg8evCuBZBecBtFXqzTX2GWG71/3
dAdMM+SXI6cZ89p1LqhnRy9F28t+RmP8kAxHZprlYZpn9fibMlkgFe1m6WZvjlNPnbpjuievPGTqdDup7E3pFtkmS6tE6AGs9zDa
qMcFfaZbcnfr7uim9/nGNpMFjouBnMv3QzLyMB+Nku3g/VBbV3/b0c0/eOkG/p7a1XazyOz3tAhjJOsHs6n1xk6dy7ptOLRTt8+d
kYsPF/CCMzJeSKev7e/a3XK3P3XqtU31yoaXl30+Gum299TynbmVNmn3WjcTsr13hzV+vz+xBXqOOrXnV6BBanvmai3gEt2mC/dq
vSkRyVnCjSsavwzy6+Tv5WVeL6ukkTNwflYQr/zg/GPwVaLJBUCIr4O3yVeAbzbq0xsfXdCbMN/kCLlr0ydlGnzwyTcs0anWowZE
NUWqRFyHiOx4NPJoY9y5eL40HRTimzMK7/0lvY3e297bB3AtYXap48hYeGpPXJhJN3vZdUVuQ9P7lp2+czp1CL3W4Dy0mfvUcW2h
/yr36ZUzogD6xf010Y516e9FAJ7B8P3Xr3uN7VztFnLrr477i3Ox//qL4/7qGDQ15m4yZsz0jMKN9BTNHGOmJxmzC1HPMt8jXa+B
QsCcczzj6ZyHqfUg8x5GUfUoPdG6+dCXxqBwLmDDwWRCf3e7fV6ubvu/2QnMTJe0oet00/laOoNdMjnknI7r70xc635klOmfmKaD
90gyQp9dwmqqoQ673h7+qcOFPf2SYUv6czLtmCF2eoAmI3X8X18WRZOq+fWwuYagm0ya9hWWt2u+7LDzn5ODVrXt3c61i8KdTGBq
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
END_PAYLOAD
