# Can the original copy rule force a free massive particle?

**The attempt fails for the fixed-site rule.** This is a statement about what follows if the entire evolving state consists of regular copies of the scalar rule and quantities reconstructed from them. It does not rule out other dynamics on the Cathedral.

## An invariant that covers zero shares

Write six consecutive shares at any one site as $a,b,c,d,e,f$. The four recurrence residuals are $r_b=b+ac-1$, $r_c=c+bd-1$, $r_d=d+ce-1$ and $r_e=e+df-1$. The following identity is polynomial, so it requires no division.

$$cd(a-f)=d r_b-r_c+r_d-c r_e.$$

All four residuals vanish. Multiplying by $be$ gives $abcde=bcdef$. The product of five consecutive shares at each site is exactly constant, even at a zero. In the regular domain it equals the previously identified invariant $P$. An initially uniform distribution of $P$ stays uniform. A nonuniform distribution can be prepared but stays wherever it began. This argument does not identify $P$ with physical energy.

On the regular interior $cd$ is positive, so $f=a$. Every fixed site and every time-independent observable of those sites returns after five updates. Adding more copies, or a fixed window of past shares, preserves the return. A separately evolving routing or memory variable would need its own equation.

## Consequences for formation and inertia

Equal regular histories cannot separate. Infinitesimal disturbances have the identity as their five-step linear map. In the interior an initially absent feature can appear transiently within a cycle but cannot become a permanent new feature that survives the return.

At a zero, two histories with identical pasts can branch. For example $p,1-p,1,0,1,q,1-q,1,0,1$ is legal for every $p,q$ between zero and one. Nothing in the equation selects $q$ or forces two replicas to choose different values. This is freedom in the rule, not a prediction of broken symmetry.

On an unbounded lattice a finite, nonzero, nonnegative energy profile cannot repeat after five ticks while translating uniformly by a nonzero displacement each tick. Its spatial translates by all multiples of five times this displacement would have identical values, contradicting finite total energy. More generally, if an observable position returns every five ticks, it cannot have nonzero long-term drift. On the saved periodic $6\times2\times2\times2$ lattice, $5g=-g$ for every displacement $g$. Invariance under $5g$ therefore implies invariance under $g$ itself. A rigidly shifting profile would look stationary there.

For a free object of finite inertial mass near rest, with one time unit per tick, its position response after five ticks would have derivative $5/m$ with respect to initial momentum at fixed initial position. The five-step return gives zero. This excludes that free response for positions reconstructed from the regular states. It is not a measurement of infinite mass, nor does it exclude internal oscillation or a pinned excitation.

## Separate check of the saved spin equations

Those equations include independent spin dynamics. A separate symmetry applies. Interchanging both visible and hidden spins in one opposite pair leaves the equations unchanged. If a pair begins equal, uniqueness keeps it equal. A prepared difference can remain confined but cannot turn an exactly equal receiving pair into an unequal one. This conclusion concerns that particular mode.

I reran the supplied mobility data checks, not the time integrations. In the 48-cell mixed launch, the largest remote pair difference was below $5\times10^{-20}$. In the seven-cell directional pulse experiment the outside energy differed from the pulse-only control by at most $1.71\times10^{-9}$ in model units over the sampled time. Energy transport in other channels is possible.

The companion Python file verifies the algebra, 441 zero joins and all 48 lattice translations. Run it with Python 3 and SymPy.
