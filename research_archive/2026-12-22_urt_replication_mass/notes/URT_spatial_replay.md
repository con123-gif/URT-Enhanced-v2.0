*From [URT_spatial_replay.zip](../files/URT_spatial_replay.zip), `URT_spatial_replay/URT_spatial.md`.*

# Where the 144° turn can travel

**A copy can move one site per update. The original conserved quantity stays uniform along that route.** A separate test with the saved coupled energy model shows energy spreading. Neither result establishes a stable particle or fixes its inertia.

![Phase routes on the dodecahedron and measured energy across 29 coupled cells](../files/URT_spatial.png)

## 1. What the scalar rule forces

For three successive shares the rule is $b+ac=1$. At interior values $0<a,b<1$ with $a+b>1$, the pair update is $F(a,b)=(b,(1-b)/a)$. Direct iteration gives $F^5=1$. The previously derived uniform phase moves by $2/5$ of a turn on each nonconstant regular orbit. This is an angle in the space of successive values. Moving one vertex round a physical pentagon would instead subtend 72° at its centre.

The rule alone names no spatial neighbour. Independent sites can all obey it with zero transfer. To test the most literal extension, ask whether the **same relation** can hold along fixed spatial triples and across successive updates. This is a conditional test of compatibility. No fitted constants enter.

Put a centre $b$ between past $a$, future $c$, left $l$ and right $r$. The centre obeys $ac=lr=1-b$. In a three-by-three patch the four corners have product $(1-a)(1-c)$ by the top and bottom rows, and $(1-l)(1-r)$ by the two outside columns. Expanding gives $a+c=l+r$. Equal sum and product give the key equation

$$
\boxed{\{u_{j,t-1},u_{j,t+1}\}=\{u_{j-1,t},u_{j+1,t}\}}.
$$

Pairs here count multiplicities. This local identity even holds at zero. The phase analysis below uses the regular interior.

**Direction.** Define $R_j^t=u_{j,t+1}-u_{j+1,t}$ and $L_j^t=u_{j,t+1}-u_{j-1,t}$. The sum equation gives $R_j^{t+1}=R_{j-1}^t$ and $L_j^{t+1}=L_{j+1}^t$. The pair equation gives $R_j^t L_j^t=0$. Opposite streams on a five-ring must meet since two is invertible modulo five. Only one can survive. Every nonconstant pattern therefore shifts exactly one edge each update. Both directions work. An unbroken regular row repeats every five sites, precluding an isolated bump on an infinite row.

**What moves.** A dimensionless measure of contrast $e_j=R_j^2+L_j^2$ obeys exact conservation with current $J_{j+1/2}=R_j^2-L_{j+1}^2$, since $e_j^{t+1}-e_j^t=J_{j-1/2}^t-J_{j+1/2}^t$. Absolute values work in place of squares too. The rule leaves this choice open.

**What stays equal.** The earlier invariant is $P(a,b)=(1-a)(1-b)(a+b-1)/(ab)$. Symmetry and $P(a,b)=P(b,c)$ imply $P(l,b)=P(a,b)=P(b,r)$. For an endpoint sequence $v$ paired with centre sequence $u$, the local identity at consecutive times gives $v_0=u_{\pm1}$ and $v_1\in\{u_0,u_2\}$. If $v_0=u_1$, the invariant agrees immediately. If it equals $u_{-1}$ instead, reverse time and use $v_{-1}$ in the same argument. Thus the temporal invariant agrees across every covered edge. Consequently $H=\alpha^5-P$ with $\alpha=(\sqrt5-1)/2$ has no local excess there. A constant density allows circulation but cannot identify a lump. More generally every site on a connected route samples the same five values in a different order, giving the same five-step average for any common function of its local time history.

The sum equation gives $\cos\omega=\cos k$ in lattice units. The underlying wave equation has no rest term. The nonlinear rule further restricts its solutions. This relation supplies no physical energy–momentum calibration.

## 2. Where the routes go

In a regular nonconstant pattern, every covered edge must connect time series shifted by $+1$ or $-1$ step. To see why, let the first sequence be $u_t$ and the other $v_t$. The pair identity gives $v_t=u_{t\pm1}$. If $v_0=u_s$ with $s=\pm1$, the common invariant at $u_s$ restricts $v_1$ to $u_0$ or $u_{2s}$ (the two roots at that share). Uniqueness then gives a shift or $v_t=u_{s-t}$. In the reflected case take $2t=s$ modulo five. Then $u_t=v_t=u_{t\pm1}$. Two consecutive equal values make the sequence symmetric around their midpoint by reversibility, reducing that reflection to a unit shift too.

Label phases modulo five. An edge can pass the step if its labels differ by one in either direction. A triangle cannot close with three such steps. Each pentagon must go consistently around all five phases. At a dodecahedral vertex each pair of its three edges lies on a pentagon, so all three pairs cannot simultaneously have opposite signs there.

Exact minimisation over all labels gives the following counts. The search eliminates one vertex at a time, keeping the minimum cost for each assignment of the remaining neighbours. It reconstructs and checks a witness. These are edge counts. They do not require every pair of neighbours to be used.

| Solid | Edges | Minimum incompatible edges |
|---|---:|---:|
| Tetrahedron | 6 | 2 |
| Cube | 12 | 0 |
| Octahedron | 12 | 4 |
| Dodecahedron | 30 | 3 |
| Icosahedron | 30 | 10 |

For the dodecahedron, the 27-edge solution also gives **every vertex** a predecessor and a successor. The three dashed edges in the figure are one possible choice.

For E8 use $z_v=\exp(4\pi i k_v/5)$. The degree is 56. The adjacency matrix satisfies the integer polynomial with roots $-4,-2,8,28,56$ as verified by multiplication. Its Rayleigh bound gives mean edge cosine at least $-4/56$. A compatible edge contributes $c=\cos144^\circ$ and the others at most one. Thus at least $\lceil6720(-1/14-c)/(1-c)\rceil=2740$ edges must miss the step. The 64-history graph similarly requires at least 162 of 480. These lower bounds concern phase compatibility, with no assigned energy cost for a mismatch.

## 3. An exact route across the hierarchy

I used the saved graph of possible connections. Its 1,317 positions comprise 190 vertex, edge and face entries, 64 history entries and 1,063 spin sites. Edges represent incidence, history adjacency, possible nonlinear source paths, 50 shared vertices and spin links. This scalar graph abstracts the physical variables. It does not represent a separate scalar for every spin component or a measured spatial lattice.

I found phase labels giving a strongly connected directed graph of 6,463 compatible links within each cell. Separately, 171 directed steps connect the 48 cells using their simple adjacency. Adding the two labels modulo five and connecting corresponding vertex positions gives **63,216 positions and 318,774 directed links**. I verified reachability in both directions between every pair, and checked every selected link at all five updates using exact integers. This is a witness of possibility. It leaves other links unused.

For an explicit flow, close each selected arc in each graph with a shortest return path and sum these cycles. Write $f_{ij}$ for the resulting positive integer weights on the combined graph, with incoming and outgoing sum $w_i$. For a phase profile $s$ and label $k_i$, set $u_i(t)=s_{k_i-t}$. Every selected arc sends its value to the next vertex. With $g_m=(s_{m-1}-s_{m+1})^2$,

$$
e_i(t)=w_i g_{k_i-t},\qquad J_{ij}(t)=f_{ij}g_{k_i-t},\qquad
e_i(t+1)=\sum_jJ_{ji}(t).
$$

Outgoing flow equals $e_i(t)$. The exact example $s=(42,49,35,50,40)/70$ has $P=3/35$. The weighted contrast sum stays $77142120/4900$ at all five steps. The unweighted sum changes. Any balanced flow must give the same total weight to all five phase classes, since each sends everything to the next. Uniform positive weight per site is impossible here because five does not divide 63,216. The route, return paths, weighting and definition of contrast are additional choices. The scalar rule cannot fix a unique energy by this construction.

## 4. Release in the saved energy model

This is a separate numerical diagnostic. The model already supplies interactions, kinetic terms and a clock. No coefficients were fitted. I released the 20-vertex optimal dodecahedral pattern in one cell and let all saved dynamical coordinates respond. I did not enforce the scalar routes during evolution.

The displacement on each excited vertex is $s_k-\alpha$. The velocity is the derivative of the shorter continuous interpolation, $\frac25 T(P)(1-x)[y-(1-x)/y]$ for $x=s_k,y=s_{k+1}$, or its negative. Other fields start at the reference state. Time is in model units. The saved joint Hamiltonian couples the 254 complex positions to the spin hierarchy by $\sum_v |z_v-(n_x+i n_y)_v|^p/4$ at 50 matches, normally $p=2$. Adjacent cells have unit springs on these vertices with half the energy assigned to each end.

| Whole dodecahedron release | Initial share in launch cell | Final share there | Largest final share in any cell |
|---|---:|---:|---:|
| 29-cell line, time 12 | 92.73% | 11.60% | 17.26% |
| Reversed, time 12 | 92.73% | 11.49% | 17.11% |
| 48-cell gauge network, time 3 | 67.41% | 31.40% | 31.40% |
| Reversed network, time 3 | 67.41% | 31.01% | 31.01% |
| Linear response, 128 cells, time 32 | 92.73% | 0.89% | 8.45% |

The best five consecutive cells anywhere retained 51.44% at time 12 and 25.93% in the separate weak-signal calculation at time 32. The latter calculation agreed between 96 and 128 cells to within $3\times10^{-12}$ on the recorded central and spread statistics. Relative energy drift stayed below $3\times10^{-10}$ in the four nonlinear runs above. Energy spread beyond the launch region. These finite tests leave open a smaller bound remnant or other initial states.

A single pentagon control showed signed spring circulation of $-0.04759$ at launch, $+0.04759$ on reversal and zero at rest. The released face missed the ideal next copy by 0.06958 in Euclidean norm at time one. Changing only the internal penalty to $p=4$ changed the peak spin share in the single-cell face run from 0.884% to 0.000777%. The force law matters.

**Inertia.** The lowest positive branch of the coupled linear response has frequency 0.66969 at zero wave number and inverse curvature $1/\omega''(0)=0.67755$ in model units. A second calculation by elimination agrees. Only 0.0833% of the whole-solid launch's zero-wave-number energy lies in this branch. Doubling the internal quadratic stiffness changes the inverse curvature to 0.92779. This response is model dependent. It does not measure the inertia of a self-bound particle.

**Scope.** Each nonlinear cell contains 11,234 real entries including both hidden quartets inside the histories, visible and hidden spins, the five solids, all six regular four-dimensional polytopes, E8 octonion pairs and 12,968 spin links. The network run includes 528 gauge links and 481 transverse coordinates with velocities, totalling 540,194 entries. The eight-state density responds through its equilibrium free energy. Independent evolution of arbitrary hidden coherences and a physical time law for the 24 Euclidean slots are unspecified. The gauge stiffness is the archived transverse Hessian with an assumed kinetic term. This limits any claim about the entire hidden sector.

## Replay

The archive includes the saved phase and joint model sources, input Hessian, routes, data and logs. Run `python3 certificate.py` with NumPy and SciPy to check the stored route without a compiler. Run `python3 law.py` with SymPy for the local proof and 4,851 rational starting rows. Run `sh replay.sh` on Linux with g++, Python, NumPy, SciPy, SymPy, mpmath, threadpoolctl and Matplotlib for the numerical tests. The script verifies the stored route against the model. The optional `route.py` searches for a witness again and can overwrite the labels. The supplied graph ordering and numerical basis matter. Use `verify.py` before interpreting regenerated results.

---
