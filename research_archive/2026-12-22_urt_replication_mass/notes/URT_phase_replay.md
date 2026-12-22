*From [URT_phase_replay.zip](../files/URT_phase_replay.zip), `URT_phase_replay/README.md`.*

# The exact turn in the URT copy rule

**Every nonconstant interior cycle is a rigid rotation in suitable phase coordinates.** The shorter turn is 144° per update. Five updates make two turns. The phase describes a pair of successive shares. Concluding that spatial energy or a particle rotates would require a further argument.

![One five-cycle in two coordinate systems](../files/URT_phase.png)

## From discrete copies to continuous motion

Work with $0<x,y<1$ and $x+y>1$. The update and the product invariant from the conservation calculation are

$$F(x,y)=(y,(1-y)/x),\qquad P=(1-x)(1-y)(x+y-1)/(xy).$$

Direct substitution gives $P\circ F=P$ and $F^5=1$ as a map. Under $X=-x,Y=-y$ the map becomes $(Y,(1+Y)/X)$, the classical five-periodic Lyness map on the corresponding negative real domain. The five-cycle itself is known. See [Hone and Kouloukas, Deformations of cluster mutations and invariant presymplectic forms](https://doi.org/10.1007/s10801-022-01203-5).

Put $\alpha=(\sqrt5-1)/2$ and $H=\alpha^5-P$. The maximum of $P$ is at the unique fixed point $(\alpha,\alpha)$. The log-coordinate area element $dx\,dy/(xy)$ is preserved because the Jacobian determinant of $F$ is $(1-y)/x^2$. With coordinates $(\log x,\log y)$ the Hamiltonian equations of $H$ become

$$
\frac{d}{dt}\binom{x}{y}=
\binom{(1-x)[y-(1-x)/y]}{(1-y)[(1-y)/x-x]}.
$$

Call this vector field $V$. Its only interior zero is the fixed point. Every other positive level $P=p$ is one smooth closed oval. To see this, at fixed $x$ the two possible values of $y$ have product $1-x$ and sum $2-x-px/(1-x)$. Their admissible interval in $x$ is bounded by the two roots given by $p=t^2(1-t)/(1+t)$, $t=\sqrt{1-x}$. The single maximum occurs at $t=\alpha$. The two branches join at both ends.

Preservation of both area and $H$ means that $F$ commutes with the flow of $V$. On each oval, $F$ therefore moves every point by the same fraction of its period. Five updates return to the start, so this fraction is a multiple of 1/5. It varies continuously across the regular ovals and must be constant. At the fixed point the derivative has determinant one and trace $-1/\alpha=2\cos(4\pi/5)$. An initially rightward displacement points downward after an update, fixing the clockwise orientation. The fraction in the forward Hamiltonian direction is **2/5**.

If $T(p)$ is the period of $V$, an explicit equation reproducing the shares at every integer time is

$$\boxed{\dot{\boldsymbol{s}}=\tfrac25 T(P(\boldsymbol{s}))\,V(\boldsymbol{s}),\qquad \boldsymbol{s}=(x,y).}$$

This is an exact interpolation within the regular domain. Additional complete revolutions per update would give the same sampled values. Only the shorter branch is used here. Boundary joins through zero can be multivalued and are excluded.

## Calculating the period and action

Along an oval,

$$\dot x^2=[(2-x)(1-x)-px]^2-4(1-x)^3=x(x-a)(b-x)(c-x),$$

for the unscaled field $V$, where $a<b$ are the two turning points and $c=2(1+p)-a-b$. The substitution $x=a+(b-a)\sin^2 u$ gives

$$T(p)=4\int_0^{\pi/2}\frac{du}{\sqrt{x(c-x)}}.$$

The action coordinate $I$ is the log-area enclosed by the oval divided by $2\pi$. By integrating the thin strip between adjacent ovals, $dI/dH=T/(2\pi)$. Thus the interpolating Hamiltonian is $K=(4\pi/5)I$ up to an additive constant. Its phase advances at the same rate at every amplitude. This also explains why a fixed time interval with the unscaled $H$ alone would fail.

The total available area is

$$\int_0^1\frac{-\log(1-x)}{x}\,dx=\sum_{n=1}^\infty n^{-2}=\pi^2/6.$$

Consequently $\sup I=\pi/12$ in this normalisation. This gives the numerical ratio $2\pi/\sup I=24$. An action and a phase step are different quantities. Multiplying the area form and Hamiltonian by the same positive constant changes $I$ without changing the motion. The ratio therefore supplies no evidence of 24 discrete positions. For regular nonconstant copies, $F^{24}=F^{-1}$, so ordinary 24-step closure fails. A twisted clock is a different condition.

## Numerical checks

The saved invariant test verifies the algebra and checks 4,851 rational cycles plus 9,801 boundary joins. I then integrated the continuous equation from all 190 interior pairs $(i/21,j/21)$ with $1\le i,j\le20$ and $i+j>21$. The largest absolute share error against the recurrence over five steps was $4.11\times10^{-12}$. Unscaled periods ranged from 13.99 to 30.61. The quadrature uses the turning points, with no fitted clock duration.

## Does it explain energy transfer in the Cathedral?

The conserved scalar product $P$ and its action $I$ are local in an independent-site reading of the rule. Each site keeps its own value. A change of coordinates alone cannot transfer that value between sites.

I separately tested the previous joint model on its copied-row launch from rest, for four model time units. This is a test of the extra coupling in the earlier model. The new scalar equation is not silently substituted for the Cathedral equations. Write $D$ for the centred-cube projector and $w=Dz$ on the dodecahedral vertices. The original five-solid dynamics gives $w''=-5w$ even with all 64 histories. Its bare oscillator energy is $(|w'|^2+5|w|^2)/2$. In the joint trial, the 50 matching links add a force $-Dg$ on these vertices. The instantaneous change in the bare energy is exactly $-\mathrm{Re}\langle w',Dg\rangle$.

| Coupling in the 11,234-entry joint cell | Peak absolute power into the cube oscillator | Peak spin-sector excess energy |
|---|---:|---:|
| No matching links | 0 exactly | 0 analytically |
| Squared discrepancy divided by four | 0.34145 | 0.02824 |
| Fourth power of discrepancy magnitude divided by four | 0.03193 | 0.00125 |

The table uses the same launch in all cases. Total initial energy differs because the two potentials assign different costs to its initial mismatch. Peak power is sampled at 257 times. The unlinked spin energy showed numerical drift of $1.45\times10^{-9}$ or less. Both links conserve the total to numerical accuracy. The two values of peak power differ by a factor of about 10.7. This is direct evidence that the energy transfer depends on the added interaction. The cube energy change need not all end up in the other vibration.

**Conclusion.** The exact phase rotation is mathematically established. A unique energy scale, transfer law, stable spatial mass and physical inertia do not follow. Values of the invariant vary continuously down to zero.

## Replay

Run `sh replay.sh` in this folder on Linux with Python 3, NumPy, SciPy, SymPy, mpmath, Matplotlib and g++. The included invariant check comes from URT_conservation_replay.zip. The joint engine sources come from Cathedral_joint_replay.zip. The scalar derivation and 190 integrations need only phase.py and invariant.py. The exchange experiment uses a separate full cell without an external chain or gauge network.

---
