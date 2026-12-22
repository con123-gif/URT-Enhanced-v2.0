*From [URT_D4_cancellation.zip](../files/URT_D4_cancellation.zip), `URT_D4_cancellation/README.md`.*

# Does the four-dimensional cancellation survive?

The original nearest-neighbour mirror model fails at fourth order. A link model on the same D4 lattice preserves the gradient cancellation exactly and removes the previously exhibited negative spectral weight. The field and the action change. There is no fit, and the original scalar recurrence does not force this change.

Read **Derivation.md** for the proof and limits. The archive is an independent experiment. No Cathedral engine is used. No change to the source repository is needed.

## Replay

Run `bash replay.sh` in a fresh extracted copy with Python 3, NumPy, SciPy and SymPy. It uses the supplied graphs and writes logs and CSVs. Use `bash replay.sh --grow` to regenerate both 4,000-site graphs with a C++17 compiler. Computation is in units of a unit link. Random seeds specify diagnostic samples only. Growth tolerances, tie orders, sample sizes and Fourier grids are numerical choices. They do not set the coefficients in the model.

- `old.py` reconstructs the original 24-direction operator, both old reflection failures and the original dispersion table.
- `tri.py` builds all 32 triangles per D4 cell, the full 12-link matrix and a local vector readout. `algebra.py` verifies the integer expansion, the axial block and the symbolic inverse. `test.py` checks gradients, propagators and reflected matrices.
- `pent.py` tests an alternative that penalises every five-cycle. Its negative test is intentional.
- `growth4.cpp` adds a site at an intersection of four unit spheres, counting all contacts without requiring mutually adjacent centres. Overlaps are rejected. More contacts take priority, then smaller radius from the initial vertex, then first or last candidate in the enumeration. Tolerance is 1e-9 for distances, with radii rounded to nine decimal places. Nearly dependent and tangent cases are subject to floating-point tests. This is a numerical growth model, not a proof of unique geometry.
- `growthcheck.py` checks triangle incidence at several sizes. `loops.py` compares unfiltered families and a preliminary local chord or common-neighbour filter on the two independent graphs. Its column “largest_component” counts links connected through selected loops. The final, stricter rule is in `shortest.py`. It tests signed rows against the span of all strictly shorter loops using exact integer operations. It verifies the incidence identity and stops at full cycle rank. Enumeration beyond length five is unnecessary for these inputs. On other graphs an unresolved result is flagged if full rank has not yet been achieved.
- `points.csv` and `reverse.csv` are the two independent point clouds. `faithful_D4_N3000.npz` contains points and edges generated here using the author's Python code at [commit 25b9e9f](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/25b9e9fec0b23e7684528cfd1c95f577d341ea64/claude_team/proposals/2026-12-20_replication_orientation_closure/faithful_growth_nd.py). To regenerate that input run `python3 faithful_growth_nd.py 4 3000` in a separate directory and copy its NPZ here. The same commit includes `d4_line.py` for the mirror convention. The upstream generator uses 1e-7 contact and 1e-9 overlap tolerances. Use the actual edge list it exports.

Numerical ranks refer to exact integer elimination on each particular discrete edge list. Floating-point growth can change a graph even where the macroscopic rule is the same. Files `rp_axis.csv` and `rp_bond.csv` contain diagnostic eigenvalues, with small negative roundoff possible. The proof in the note is independent of the sampled grids.

---

*From [URT_D4_cancellation.zip](../files/URT_D4_cancellation.zip), `URT_D4_cancellation/Derivation.md`.*

# Four dimensions, exact cancellation and the sign of the pole

## What is forced

There are three levels of assumptions. The five-step scalar equation is $x_i+x_{i-1}x_{i+1}=1$. In the positive interior, $\log(1-x_i)=\log x_{i-1}+\log x_{i+1}$. This compares one route with two consecutive factors. At a zero the logarithmic representation can fail. The scalar relation supplies neither a four-dimensional lattice nor a free vector covariance. It cannot uniquely decide the sign of a vector pole.

For the reported mirror experiment, assume the D4 contact geometry, the vector reflection rule and a Gaussian covariance given by the inverse quadratic kernel. Under these assumptions the unwanted pole is fixed. The alternative below makes two further choices. Use an independent signed quantity on each link, and charge the sum of squared circulations on the specified loops. Matching the original long-wave coefficients then fixes the relative weight. No measured numbers enter.

## 1. The unchanged mirror kernel

Let $q=ak$ with link length $a$. The 24 unit directions $n$ are all signed permutations of $(1,1,0,0)/\sqrt2$. The mirror matrix is $I-2nn^T$. Summing the contacts gives

$$L(q)=24I-\sum_n(I-2nn^T)\cos(q\cdot n)
=12I+2(q^2 I-qq^T)+O(|q|^4).$$

For $q=te$ along any unit bond, the longitudinal eigenvalue is exactly

$$\lambda_L=12+4(1-\cos(t/2))^2=12+t^4/16+O(t^6).$$

The other three equal $24-8\cos(t/2)-4\cos^2(t/2)$. For sufficiently small nonzero $t$, none equals 12. Even redefining the direction of the lattice gradient cannot produce a missing eigenvalue. Within the symmetric, identical nearest-neighbour ansatz $\alpha I+\beta nn^T$, the quadratic term is $(3\alpha+\beta/2)q^2 I+\beta qq^T$. This follows by summing the second and fourth moments of the 24 directions. Matching both tensors forces $\alpha=1$, $\beta=-2$, and matching the constant forces the original diagonal 24. This obstruction is specific to that family.

Take coordinate time along axis four, spatial momentum along axis one. Write $u=ap/\sqrt2$, $w=ak_4/\sqrt2$, $c=\cos u$, $C=\cos w$. In the 1,4 block the determinant divided by 16 is $(5-2c)(5-2C)+(1-c^2)(C^2-1)$. At $c=1/2$ the spatial covariance is

$$G_{11}^{\rm old}=\frac25\left(\frac1{11/3-C}-\frac1{7-C}\right).$$

For $A>1$ the temporal Fourier coefficients of $1/(A-\cos w)$ are $\exp(-|j|\,\mathrm{acosh}(A))/\sqrt{A^2-1}$. Thus the second term has negative weight. For $H_{ij}=g(i+j)$, $i,j=1,2$, the determinant equals the product of the two signed weights times a positive squared Vandermonde factor. It is strictly negative, numerically $-2.9444067\times10^{-9}$. Discarding the pole by hand changes this covariance.

## 2. A matched extension with an exact identity

For an oriented edge use $A_{ij}=-A_{ji}$. Set $(Bf)_{ij}=f_j-f_i$ and let $DA$ be the sum around each chosen cycle, once per unoriented cycle. Then $DB=0$ by telescoping, for every function and every graph. This is the discrete curl of a gradient. For

$$K=2I+D^T D,\qquad K Bf=2 Bf,$$

the derivative contribution to any gradient vanishes exactly. This protects the lattice gradient, which differs from continuum momentum at short wavelengths. There is no claim of exact Lorentz symmetry. The identity itself works in any dimension.

On infinite D4 take all elementary triangles. There are 12 independent oriented link variables per primitive cell, compared with four site variables before. In midpoint Fourier conventions a link has gradient $2i\sin(q\cdot n/2)$. Let $U$ have the 12 positive integer directions as rows, $S=U/\sqrt6$. Then $S^TS=I$. The 32 triangle rows give

$$D(0)^TD(0)=12 I_{12}-2UU^T,\qquad D(0)S=0.$$

The other eight directions have eigenvalue 12 in the curl part at zero momentum. Write $D_1$ for the part linear in $q$. Direct integer summation gives $D(0)^T D_1 S=0$ and $3(D_1 S)^*(D_1 S)=q^2I-qq^T$. To check, multiply the linear term by $\sqrt{48}/i$ and use the signed row sums of integer doubled midpoints dotted with $q$, multiplied by $U$. The four basis directions and their six pairwise sums determine every quadratic coefficient. See algebra.py. Inversion symmetry removes odd powers in the projected kernel. Eliminating the other eight fields first changes the result at fourth order or higher.

Consequently the matched operator is $12I+6D^*D=6K$. The 12 comes from the mirror value at zero, the 6 from dividing 2 by 1/3. Calculations below use $K$, omitting the overall multiplier. The normalisation of the readout also affects amplitudes. Neither changes a pole position or its sign. This matching imports the mirror mass term. It does not generate mass from the scalar recurrence.

## 3. Exact check of the same spatial channel

Use the local site readout $v(x)=\sum_{24}n A_{x,x+n}/6$ in link units. It returns a constant vector when the links hold that vector's projections. In midpoint variables let $a_{i|j}$ be the sum of the two fields on $e_i\pm e_j$ divided by $\sqrt2$, with signs set by orientation. In the basis

$$((a_{1|2}+a_{1|3})/\sqrt2,\ a_{1|4},\ (a_{4|2}+a_{4|3})/\sqrt2,\ a_{4|1})$$

put $x=\cos(u/2)$, $y=\cos(w/2)$ and $h=\sin(u/2)\sin(w/2)$. Summing the 32 signed triangle outer products gives a closed block with diagonal $(6,10,6,10)$, symmetric entries $K_{12}=-4\sqrt2 y$, $K_{34}=-4\sqrt2 x$, $K_{13}=-4h$, and no others off the diagonal. The readout row is $(\sqrt2 x,xy,0,-h)/3$. Eliminating entries 2 and 4 leaves determinant $4[96-19c-(19+9c)C]/25$. Inverting gives

$$G_{11}=P_0(c)+P_1(c)C+\frac{12005(1+c)(11-4c)}{18(19+9c)^3}\frac1{(96-19c)/(19+9c)-C}.$$

The polynomial only contributes at separations zero and one. For every $-1\le c\le1$, the pole location exceeds one and the weight is nonnegative. At $c=-1$ this readout loses overlap. At $c=1/2$ the pole term is $(72030/103823)/(173/47-C)$. The original negative contribution at 7 is absent. This is one specific readout and momentum line, not a count of every excitation in the 12-link theory.

The axial rest energy is $E_0 a=\sqrt2\,\mathrm{acosh}(11/4)=2.36162214$. The derivative of $(Ea)^2$ with respect to $(pa)^2$ at rest is $1.01854631$, compared with $1.19666268$ before and 1 for the reference scalar. The difference matters. The new dynamics still distinguish the lattice scale.

## 4. Why a hidden negative reflected norm is excluded in two D4 tests

Consider the free real Gaussian with action $(2\|A\|^2+\|DA\|^2)/2$ on a finite reflection-symmetric D4 region with free boundary. Reflect oriented links by their endpoints, including the sign if their stored orientation reverses. Test the expectation of $\overline{F(\theta A)} F(A)$ for functions supported on links wholly in the closed positive half. Coordinates below are integer D4 coordinates with even total sum.

**Coordinate time.** Reflect $x_4$ to $-x_4$. No link spans more than one layer. A triangle cannot touch both open halves. Conditional on links in the plane, the two sides are independent mirror copies. The reflected expectation is an average of absolute squares.

**Bond time.** Put $t=x_3+x_4$ and reflect $(x_3,x_4)$ to $(-x_4,-x_3)$. The only strictly crossing links run from layer $-1$ to layer $+1$ and join reflected partners. A third vertex of a triangle on such a link must be on layer zero, since only one displacement increases $t$ by two. For a crossing link $z$ with $m$ triangles, orient the remaining links from each plane vertex to the two reflected endpoints, with values $b_j^\pm$. Up to an overall orientation sign, each circulation is $z-(b_j^+-b_j^-)$. Integrating out $z$ leaves the interaction

$$\exp\{-\tfrac12(b^+-b^-)^T [I-\mathbf 1\mathbf 1^T/(m+2)](b^+-b^-)\}.$$

The matrix has eigenvalues 1 on the orthogonal complement and $2/(m+2)$ on the constant direction. The resulting Gaussian of a difference is a positive semidefinite kernel by its nonnegative Fourier transform. Each crossing link integrates separately, and products preserve positivity. The remaining half actions are reflected copies conditional on the plane. This proves the desired inequality in both cuts. It persists in the infinite-volume limit for fixed local observables. The positive mass term bounds the inverse uniformly and finite-range polynomial approximations to it converge on increasing free regions.

These are site-plane reflection results. They exclude the old negative reflected norms for admissible observables. They do not establish a positive single-step translation operator, arbitrary reflection planes, an interacting theory or a relativistic continuum limit. An observable that itself straddles the plane is excluded. The numerical checks used 102 momenta in each cut, three layer offsets, 12 edge directions and 128 temporal samples. The most negative reflected eigenvalue was about $-2.1\times10^{-16}$. Independent gradient tests gave a maximum relative residual of $7.2\times10^{-15}$ over 4,096 momenta. The axial formula agreed with 1,681 full inversions to $2.7\times10^{-16}$.

## 5. How far must a loop go?

A counterexample explains why the identity $DB=0$ alone is insufficient. Penalising every simple length-five loop on D4 obeys this identity. There are 2,976 such loops per cell. The projected curl coefficient is 151, so for comparison we use $2I+D_5^*D_5/(3\cdot151)$. At zero spatial momentum the spatial readout has a four-time reflected eigenvalue of about $-4.90\times10^{-9}$. At $u=\pi/3$ the reflection-odd time component has a two-time determinant of $-7.13\times10^{-11}$ after accounting for its sign. This numerical negative control uses 256 frequencies. Counting every pentagon does not preserve the D4 result.

**A rule without a length cutoff.** Take every simple cycle whose signed edge row lies outside the rational span of all strictly shorter cycles. Keep equal lengths together with equal coefficients. This adapts the relevant-cycle idea to oriented real circulations. It is an added choice. On a finite connected graph every omitted cycle reduces to shorter ones, so induction gives the full cycle space. A field with zero sum on those cycles admits a potential given by its path integral from any fixed vertex, independent of path. Hence $\ker D=\mathrm{im}\,B$. Full rank eventually follows by construction. The nontrivial measurement is the length at which this happens. The rule can be nonlocal on other graphs.

**Why this returns exactly the triangle model on infinite D4.** Use the basis $e_1-e_2,e_2-e_3,e_3-e_4,e_3+e_4$ of the even-sum lattice. Every root step can be replaced by a path of signed basis steps through triangular moves. For differences split at intermediate indices. For sums $e_i+e_j$, first increase $j$ to 4 by splitting off $e_j-e_{j+1}$, then increase $i$ to 3 in the same way. Negatives follow by reversal. A closed basis path has zero net count for each step type. To cancel opposite steps one needs to interchange adjacent steps. For distinct nonorthogonal basis directions their parallelogram has a unit diagonal, giving two triangles. For orthogonal directions with disjoint supports choose one signed coordinate from each and add them. This apex is a neighbour of all four corners. For orthogonal directions on the same support use their common signed coordinate plus a third axis. This too gives a four-triangle fan. Thus every finite loop lies in the span of triangles. Global winding on a finite periodic quotient would need separate treatment.

**Measured signed cycle ranks.** The number below is $E-V+1-\mathrm{rank}(D)$ on the indicated connected graph. It counts independent circulations invisible to the chosen loops. It is not a count of zero-energy states, because the mass term remains.

| Contact growth | Links | Through 3 | Through 4 | Through 5 | Five-cycles kept / tested |
|---|---:|---:|---:|---:|---:|
| Author's updated code, 3,000 sites | 12,001 | 5,187 | 134 | 0 | 1,641 / 71,046 |
| Independent first tie, 4,000 sites | 16,002 | 7,162 | 208 | 0 | 2,249 / 86,432 |
| Independent last tie, 4,000 sites | 16,002 | 7,129 | 180 | 0 | 1,943 / 86,704 |

All links were covered at length five. The two 4,000-site runs differ only in their final tie order and need not be statistically independent. The five-cycle count kept is larger than the rank gained because equally short cycles can depend on each other. A five-cycle compares a two-link route against the other three links. The sampled graphs need this comparison even after all shorter loops have been accounted for. The scalar recurrence does not prove this length is universal. No time-reflection symmetry was established on the irregular samples, so the D4 positivity proof does not transfer to them. These tests do not establish physical particles or energy trapping.

## Context and reproducibility

- [Updated replication code and proposal](https://github.com/con123-gif/URT-Enhanced-v2.0/commit/25b9e9fec0b23e7684528cfd1c95f577d341ea64). The rerun used the four-dimensional growth code with 3,000 points.
- Desbrun, Hirani, Leok and Marsden, [Discrete Exterior Calculus](https://www.math.ucsd.edu/~mleok/pdf/DeHiLeMa2003_dec.pdf), for the boundary and coboundary identity.
- Philippe Vismara, [Union of all the Minimum Cycle Bases of a Graph](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v4i1r9), for relevant cycles. Here orientation and rational rank are used explicitly. The span arguments above are independent of results for binary cycles.

The lattice formulas, the proposed action, its checks and their limits are given here for audit. No claim of priority is made. See README.md to rerun.

---
