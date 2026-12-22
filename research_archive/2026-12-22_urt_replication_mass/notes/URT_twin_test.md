*From [URT_twin_test.zip](../files/URT_twin_test.zip), `URT_twin_test/URT_twin_test.md`.*

# Can the 144° pattern start a trapped rotation?

**The saved Cathedral can sustain a trapped rotation. Minimising the number of broken phase matches does not force it to start.** Two opposite sites have identical neighbours. When the sites push in opposite directions, the neighbours feel no sideways push. The same symmetry also prevents the surrounding wave from creating that opposition from equal initial states.

![All best local assignments and the phase comparison](../files/URT_twin_test.png)

## The local restoring response

The original rule is $u_{t-1}u_{t+1}=1-u_t$. On its regular interior put $q_t=\log u_t$. The exact second difference is

$$q_{t+1}-2q_t+q_{t-1}=\log(1-e^{q_t})-2q_t.$$

The right side is zero at $q=\log[(\sqrt 5-1)/2]$ and has derivative $-2-e^q/(1-e^q)<0$. It points back toward the fixed value. This gives an internal restoring response, with no neighbouring site in the equation. The five-step map and its derivative are exactly the identity. A small change in the two starting shares returns after five updates. The rule supplies no growth of that change over a cycle and no conversion to a physical force.

## The exact phase test

I kept the previous 1,317-position cell and the exterior phase labels fixed. I varied the eight 16-cell labels through all $5^8=390,625$ possibilities. A step connects labels differing by one modulo five. This is the spatial matching criterion used previously. Treating every miss equally is a diagnostic, not a derived interaction energy.

There are 24 edges within the 16-cell and 32 connecting it to its surroundings. At most 32 of the 56 carry the step. All 65 maximisers give each site an incoming and outgoing route and keep the cell strongly connected. Among them 17 leave all opposite pairs equal, 32 split one pair and 16 split two pairs. This is a count of configurations, with no probability assigned.

The 48 cells can choose independently among the 65 options because intercell links attach elsewhere. All $65^{48}$ choices retain the same exterior and connectivity. This is a local optimum with the exterior fixed. No global optimum over the entire network is claimed.

**A local change can persist.** In four explicit checks on the 63,216-position graph, all 319,254 selected directed links carry the step. The first two configurations differ at just one position. Swapping the two members of a split pair produces differences only at spin indices 194 and 198 (zero based) in one cell. The two changes are exactly opposite. In one member the five successive differences are $(5,1,-7,9,-8)/70$. Every other position has identical values across the two histories. The incident routes change, so this compares different allowed solutions. It does not show that one evolves into the other.

The invariant $P=(1-x)(1-y)(x+y-1)/(xy)$ of successive shares stays exactly $3/35$ at every position in every history. The local difference stores phase information and carries no excess of this invariant.

## Why the tie is significant

For those two nonadjacent sites the archive is unchanged by exchanging them. No term couples the pair directly. With the remaining variables fixed, the cost of any identical additive interactions at the two sites has the form $C+f(a)+f(b)$. Consequently

$$\boxed{E(a,b)=\tfrac12[E(a,a)+E(b,b)]}.$$

I checked that both equal alternatives and the two split alternatives work on the connected graph for the example above. The split pair cannot cost less than both equal alternatives for that whole class of local costs. This comparison assumes both equal alternatives are admissible and no independent global constraint fixes the pair difference.

## The connected dynamics

I rechecked the swap symmetry for all four pairs and compared the reduced equations with the full spin derivatives on 36 states. The largest error was below $8\times10^{-16}$. The existing nonlinear trap requires opposite transverse components and equal axial components, including the corresponding symmetry for each hidden spin. With the aligned background the exterior torque cancels. Motion on the pair remains confined by symmetry. The motion can have arbitrarily small energy as the tilt decreases.

I then launched the earlier optimal 20-vertex dodecahedral pattern in both directions and integrated the coupled 11,234-entry cell through model time 32. This includes 190 complex geometry and 64 history variables with velocities, all 1,063 visible and hidden spins and the E8 octonion pairs. The visible 16-cell pairs responded together. The largest norm of the visible differences over the four pairs was below $4\times10^{-18}$. Exact swap symmetry and uniqueness imply zero for exactly equal initial twins even with evolving surroundings. Linking cells at the 50 external vertices leaves that symmetry intact.

To check spontaneous growth from tiny imperfections, I integrated the four independent tangent directions of each opposite pair, including its hidden spin. The largest squared gain at output times spaced 1/8 apart was 1.000000107 in a fixed reference norm from the aligned quadratic energy. The full derivative check gave an absolute error below $3\times10^{-10}$. The tighter forward run conserved energy to a relative range of $1.2\times10^{-12}$. This finite-time test cannot exclude later amplification. The norm is a diagnostic on the time-dependent background.

**Timing check.** As a separate trial I set the opposite visible tilts equal to the two phase differences, started the hidden spins aligned and used one model time unit per update. These identifications are extra assumptions. All five possible starting phases confined the excitation with zero recorded outside tilt, but none reproduced the next scalar value or returned to its initial spin state after five ticks. The small-amplitude spin frequencies are approximately $6.78449$ and $-6.92323$ in model units. Neither completes an integer number of turns in five units. Their five-unit return map has no unit multiplier in the reduced transverse space, excluding a nearby family of nonzero period-five solutions there under this clock choice.

## Physical conclusion

The construction admits a local phase change and the saved spin dynamics admits a confined excitation. The scalar rule does not connect them uniquely. The eight-state density in the archive responds at equilibrium. A general time evolution for arbitrary hidden coherences is unspecified. The pinned excitation has neither a selected nonzero energy nor a demonstrated translational response. Stable particle mass and inertia remain unestablished.

## Reproduce

Run `python3 defects.py` for the exact graph tests with NumPy and SciPy. Run `sh replay.sh` on Linux with Python 3, g++, NumPy, SciPy, SymPy, Matplotlib and mpmath for the rest. The archive includes the earlier URT spatial model, the twin symmetry checks and the saved pair trajectory used for comparison. New calculations are in census.py, defects.py, drive.py and phase_link.py. The physical integrations use one coupled cell. The 48-cell checks in this report are exact graph tests.

---
