*From [URT_lighter_mode.zip](../files/URT_lighter_mode.zip), `URT_lighter_mode/README.md`.*

# Can two successive URT shares lower the rest energy?

**What is exact.** Across a closed five-step history, neighbouring changes in log shares are negatively correlated in the sense of their summed products. Pooling consecutive changes before squaring always reduces the result compared with adding their squares.

**What is conditional.** To turn this reduction into a lighter mode I applied it to the local rest cost and kept the D4 circulation cost phase by phase. This changes the long-wavelength mass coefficient. The scalar recurrence does not specify a rest cost or a D4 kinetic law. The extension has no adjustable numerical coefficient and involves a modelling choice. It applies to interior histories with positive shares. It says nothing about reducing the gravitational weight of ordinary matter.

## 1. A bound from the original recurrence

Use cyclic indices, with each share strictly between 0 and 1. Set $u_i=\delta\log x_i$. Differentiate $x_{i-1}x_{i+1}=1-x_i$ to get

$$u_{i-1}+u_{i+1}=-\frac{x_i}{1-x_i}u_i.$$

Multiply by $u_i$ and sum. Each neighbouring product occurs twice, giving an exact identity

$$\sum_i (u_i+u_{i+1})^2=2\sum_i u_i^2-\sum_i\frac{x_i}{1-x_i}u_i^2.$$

The left side measures the squared changes of the logs of the successive products $x_i x_{i+1}$. The first term on the right is what those changes cost if the two steps are measured separately. The subtracted term is positive for any nonzero allowed perturbation. The statement concerns the whole cycle. A given pair need not have opposite signs.

There is a sharp limit. For the five-cycle shift $S$, the matrix $(I+S)^T(I+S)$ has characteristic polynomial $(z-4)(z^2-3z+1)^2$. Its lowest eigenvalue is $2-\varphi$, with $\varphi=(1+\sqrt5)/2$. Thus for every nonzero allowed change the ratio of the left side to $\sum_i u_i^2$ lies in $[2-\varphi,2)$. The scalar fixed point $x_i=1/\varphi$ attains the lower bound on its entire two-dimensional tangent space. There the sum of the five changes vanishes, so the two-step log change equals the negative of the complementary three-step change. This last equality need not hold away from the fixed point.

The interval also bounds the same ratio for finite log differences between any two distinct interior histories. Apply the mean value theorem to $\log(1-e^y)$ at $y=\log x_i$. Its derivative is strictly negative, so each term in the subtracted sum still has a positive coefficient. This finite statement is about the scalar histories. The pole calculation below is linear.

## 2. Translating the identity into a test

The starting model is the [D4 link extension at 02878e5](https://github.com/con123-gif/URT-Enhanced-v2.0/tree/02878e55c5ef741524ad99886fa090b8b232072b/research_archive/2026-12-20_urt_d4_cancellation). The included tri.py is the same 32-triangle operator. Let $D$ sum oriented link values around triangles. At each oriented link put the five linearised relative changes of a loop, with the same background history everywhere. Choose an orthonormal basis $T$ for its two allowed variations. Each phase is a signed link field. The previous model duplicated on these two directions has quadratic form

$$2\sum_i\|u_i\|^2+\sum_i\|D u_i\|^2.$$

Replace the first term by the squared consecutive sums. Each individual phase still occurs twice. The local cross term is new. The two resulting kernels after orthogonal diagonalisation are $K_m=mI+D^*D$, with $m$ an eigenvalue of $T^T(I+S)^T(I+S)T$. The symbol $m$ in the code denotes a dimensionless coefficient, not the rest energy. The bound applies to both eigenvalues. Each is positive, and $D$ kills every link gradient. The two site-plane reflection proofs in the linked archive hold for each kernel. In the crossing-edge argument with $n$ triangles the one changed factor becomes $m/(n+m)>0$.

For axial spatial momentum $p$ and coordinate time $k_4$, put $c=\cos(ap/\sqrt2)$, $C=\cos(ak_4/\sqrt2)$ and $b=c(m+16)+3m+32$. Inverting the same spatial readout as in the D4 archive yields a contact polynomial of degree at most one in $C$, plus $W/(A-C)$ where

$$A=\frac{m^3+24m^2+172m+320-c(12m+128)}{4b},\qquad
W=\frac{(1+c)(m+8)(m+12)^4[m^2+12m+16(1-c)]}{144m b^3}.$$

Here $b\ge 2m+16$ and $W\ge0$. The derivative of $A$ in $c$ is negative, and $A(1)=1+m(12+m)/16>1$. At zero spatial momentum the dimensionless rest energy is

$$E_0 a=\sqrt2\,\mathrm{acosh}\left(1+\frac{m(12+m)}{16}\right).$$

It increases strictly with $m$. With the same link length the old value is 2.36162214 and the lightest possible value for this prescription is 1.06222356. The 55.02% reduction has a floor. Iterating the same five-cycle cannot be claimed to reduce it arbitrarily. The derivative of $(Ea)^2$ with respect to $(pa)^2$ at rest is 1.00096322 for the lightest branch. It remains different from one. No common relativistic speed, spatial trapping, or physical mass in standard units follows.

## 3. Controls and replay

Run `python3 lighter.py` with Python 3, NumPy and SymPy. The script regenerates comparison.csv and backgrounds.csv. The archived stdout is results.txt. Seeds select test momenta only. The comparison uses 441 direct inversions per case on the two-polarisation 24-component matrix, 512 gradient checks per case and two sets of 102 reflected matrices for the lightest branch. The asymmetric scan uses 4,851 ordered interior pairs on the hundredth grid. It computes only the two-dimensional projected mass coefficients and converts them using the exact pole formula.

- Using the same normalised pairing on both terms leaves the original energy unchanged. A uniform rescaling cancels from the pole condition.
- Combining the two factors in the original complement $x_{i-1}x_{i+1}$ gives 2.67578 at the symmetric point. These factors are separated by one step. They differ from the successive factors in the telescoping product.
- Using neighbouring differences gives 3.09972.

Only the scalar cancellation and its bound follow from the five-step equation alone. A physical derivation would have to explain why a rest measurement combines consecutive transfers while circulation resolves individual phases. No experimental masses were used.

---
