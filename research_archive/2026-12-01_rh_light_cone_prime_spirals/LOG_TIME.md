# Logarithmic time — exact transform, convergent zero modes, and the cancellation boundary

**Date:** 1 December 2026

**Lane:** Logarithmic Time

**Status:** analytic derivation L1–L5; independent audit pending; no numerical experiment, RH proof, physical identification, or novelty claim

## Intake and prior-work boundary

- Redirected-project intake: newtons-cathedral at 4025be01434577b9f7756696e1d875798f43d1dd.
- Manager board blob c3a5883fe802b5178b4b022c49185b0b08c1f13a.
- Relevant peer inputs read without modification: ZERO_EXCLUSION.md blob 32f19f869901d476572b425ea2e1c7f4d9b2757d, SCATTERING.md blob 03f29894f201e1a6fd4e21851098c410f25a5c8a, ARITHMETIC_SPECTRUM.md blob d35fcc2b56abcd48960d7e37536bce26382a6426, and the later CRITICAL_THRESHOLD.md commit b3b1f1a8ab898dcbc91138b5830ce217c2766fb4.
- Recovered user definitions: \(T=\log x\), \(\psi(x)=\sum_{n\leq x}\Lambda(n)\), and
  \[
  W(T)=e^{-T/2}\bigl(\psi(e^T)-e^T\bigr),\qquad T>0.
  \]
- Existing peer work concerns the separate totient echo \(H(s)=\xi(s)/((s+1)\xi(s+1))\), scattering factors, finite prime-log windows, and unsigned cone geometry. None contains the exact Laplace transform of this \(W\), so the calculation below is distinct.
- The earlier finite two-spiral numerics were not recovered as raw receipts and are not used. No golden-ratio frequency, random-phase assumption, prime-energy threshold, Mertens estimate, or URT premise enters the derivation.

Source anchors checked on 1 December 2026: NIST DLMF §25.16, especially 25.16.1–2, gives the Chebyshev function and its zero expansion; DLMF §25.10 records the critical strip, its symmetries, and the zero distribution; DLMF 25.2.12 records the product over zeros. See <https://dlmf.nist.gov/25.16>, <https://dlmf.nist.gov/25.10>, and <https://dlmf.nist.gov/25.2.E12>. The exact midpoint explicit formula used below is also equation (2.37) in J. C. Lagarias, *An arithmetic equivalence of the Riemann hypothesis*, <https://www.cambridge.org/core/services/aop-cambridge-core/content/view/08E0852CD5B0DC839214E7E1C249C025/S1446788718000083a.pdf>.

## L1. Exact one-sided Laplace transform

Changing \(\psi\) at its countable jump set does not change a Laplace integral. For
\[
s=z+\frac12,\qquad \Re z>\frac12,
\]
Tonelli is available because all terms in \(\psi\) are nonnegative and the Dirichlet series is absolutely convergent. Thus
\[
\begin{aligned}
\mathcal L W(z)
&=\int_0^\infty e^{-zT}e^{-T/2}
       \bigl(\psi(e^T)-e^T\bigr)\,dT\\
&=\sum_{n\ge2}\Lambda(n)\int_{\log n}^{\infty}e^{-sT}\,dT
       -\int_0^\infty e^{-(s-1)T}\,dT\\
&=\frac1s\sum_{n\ge2}\frac{\Lambda(n)}{n^s}-\frac1{s-1}\\
&=\boxed{-\frac1s\frac{\zeta'(s)}{\zeta(s)}-\frac1{s-1}}.
\tag{L1}
\end{aligned}
\]
This is the governing equation for this lane. It is an identity in the honest convergence half-plane, not an assertion obtained from a formal zero sum.

The apparent pole at \(s=1\) cancels. Indeed
\[
\frac{\zeta'(s)}{\zeta(s)}=-\frac1{s-1}+O(1),
\]
so the two displayed terms in (L1) have opposite residues. The meromorphic continuation of the right side has:

1. at a nontrivial zero \(\rho\) of multiplicity \(m_\rho\), a pole at
   \[
   z=\rho-\frac12,\qquad
   \operatorname*{Res}_{z=\rho-1/2}\mathcal LW(z)
        =-\frac{m_\rho}{\rho};
   \tag{L2}
   \]
2. at \(s=0\), hence \(z=-1/2\), residue \(-\zeta'(0)/\zeta(0)=-\log(2\pi)\);
3. at each trivial zero \(s=-2k\), hence \(z=-2k-1/2\), residue \(1/(2k)\).

No two distinct zeros can cancel the pole in (L2): the logarithmic derivative combines equal zeros by adding their positive multiplicities, and \(\rho\neq0\). This is a transform-level cancellation statement, independent of any ordering of the zero series.

## L2. Correct pointwise zero expansion and its convergence status

Let
\[
\psi_0(x)=\frac12\bigl(\psi(x^-)+\psi(x^+)\bigr)
\]
at prime powers and \(\psi_0(x)=\psi(x)\) elsewhere. The classical explicit formula for \(x>1\) is
\[
\psi_0(x)
=x-\sum_\rho\frac{x^\rho}{\rho}
  -\log(2\pi)-\frac12\log(1-x^{-2}),
\tag{L3}
\]
where the nontrivial-zero sum has the symmetric contour ordering prescribed by the explicit formula. Therefore
\[
\boxed{
W_0(T)=
-\sum_\rho\frac{e^{(\rho-1/2)T}}{\rho}
-\log(2\pi)e^{-T/2}
-\frac12e^{-T/2}\log(1-e^{-2T})
}.
\tag{L4}
\]
In particular a zero \(\rho=\beta+i\gamma\) contributes
\[
-\frac1\rho\,e^{(\beta-1/2)T}e^{i\gamma T}.
\tag{L5}
\]
Thus logarithmic time converts horizontal zero location into the real growth exponent \(\beta-\tfrac12\), and vertical location into angular frequency \(\gamma\). This is an exact spectral dictionary, not a physical dispersion law.

The sum in (L4) is **not absolutely convergent**, even if RH is assumed. For fixed \(T>0\), \(0<\beta<1\) makes \(e^{(\beta-1/2)T}\) bounded above and below by positive constants depending only on \(T\). The Riemann–von Mangoldt estimate
\[
N(Y)=\frac{Y}{2\pi}\log\frac{Y}{2\pi}-\frac{Y}{2\pi}+O(\log Y)
\]
and partial summation give, for positive ordinates,
\[
\sum_{0<\gamma\le Y}\frac1\gamma
\sim \frac1{4\pi}(\log Y)^2.
\tag{L6}
\]
Hence \(\sum_\rho |e^{(\rho-1/2)T}/\rho|=\infty\). Pairing conjugates merely rewrites two terms as a real oscillation; it does not produce absolute convergence. Consequently one may not reorder zeros, take termwise absolute values, or infer a pointwise lower bound from a single term of the raw series.

At a prime-power time \(T=\log p^k\), \(W\) and \(W_0\) differ by the normalized half-jump
\[
W(T)-W_0(T)=\frac12e^{-T/2}\log p.
\]
This countable distinction affects pointwise statements but not (L1) or weighted \(L^p\) integrals.

## L3. A rigorous smoothed zero-mode expansion

Let \(\varphi\in C_c^\infty((-A,A))\), and define its bilateral Laplace transform
\[
\Phi(w)=\int_{\mathbb R}\varphi(u)e^{wu}\,du.
\]
For \(T>A\), set
\[
W_\varphi(T)=\int_{\mathbb R}\varphi(u)W_0(T+u)\,du.
\]
Repeated integration by parts gives, uniformly for \(-\tfrac12\leq\Re w\leq\tfrac12\),
\[
|\Phi(w)|\le C_{\varphi,N}(1+|\Im w|)^{-N}
\qquad(N\ge0).
\tag{L7}
\]
Combining (L6) with (L7) makes the nontrivial-zero series below absolutely and locally uniformly convergent:
\[
\boxed{
\begin{aligned}
W_\varphi(T)
={}&-\sum_\rho
  \frac{\Phi(\rho-\tfrac12)}{\rho}
  e^{(\rho-1/2)T}\\
&-\log(2\pi)\Phi(-\tfrac12)e^{-T/2}\\
&+\frac12\sum_{k\ge1}
  \frac{\Phi(-2k-\tfrac12)}{k}
  e^{-(2k+1/2)T}.
\end{aligned}}
\tag{L8}
\]
To justify (L8), first integrate the symmetrically truncated version of (L4). Bound the transformed zero coefficients using (L7) and \(N(Y+1)-N(Y)=O(\log(Y+2))\); dominated convergence then removes the truncation. The final line follows from
\[
-\frac12\log(1-e^{-2(T+u)})
=\frac12\sum_{k\ge1}\frac{e^{-2k(T+u)}}k,
\]
whose interchange is absolute because \(T>A\).

Smoothing does not automatically retain every chosen zero: \(\Phi(\rho-\tfrac12)\) might vanish. But this is avoidable without using RH. If \(\varphi\) has integral one and
\(\varphi_\epsilon(u)=\epsilon^{-1}\varphi(u/\epsilon)\), then
\[
\Phi_\epsilon(\rho-\tfrac12)\longrightarrow1.
\]
For each prescribed zero it is therefore nonzero for all sufficiently small \(\epsilon\). Formula (L8) is the correct setting for termwise mode calculations.

Different frequencies can cancel at isolated \(T\), and even over long intervals when many coefficients interact. What they cannot do is erase the transform pole (L2). The latter is the robust isolation mechanism.

## L4. Noncircular growth implications

### Pointwise exponential type

Suppose that for some real \(a<1/2\),
\[
W(T)=O(e^{aT})\qquad(T\to\infty).
\tag{L9}
\]
Then the defining integral for \(\mathcal LW(z)\) is holomorphic on \(\Re z>a\). On the overlap \(\Re z>1/2\) it equals (L1), so uniqueness of meromorphic continuation forces the right side of (L1) to have no pole in \(\Re z>a\). By (L2),
\[
\boxed{\Re\rho\le\frac12+a\quad\text{for every nontrivial zero }\rho.}
\tag{L10}
\]
Equivalently, one off-line zero with \(\beta>\tfrac12+a\) rules out (L9), regardless of cancellation among the other zeros.

This statement is one-way and noncircular: it does not assume a zero expansion converges pointwise. It starts from the prime-side definition of \(W\), proves (L1) in its absolute-convergence region, and then uses the unavoidable pole.

### Weighted \(L^2\) type

More generally, if
\[
\int_0^\infty e^{-2aT}|W(T)|^2\,dT<\infty,
\tag{L11}
\]
then Cauchy–Schwarz shows that \(\mathcal LW(z)\) converges locally uniformly and holomorphically for \(\Re z>a\):
\[
\int_0^\infty |e^{-zT}W(T)|\,dT
\le
\|e^{-aT}W\|_2\,
\bigl(2(\Re z-a)\bigr)^{-1/2}.
\tag{L12}
\]
The same pole argument yields (L10). In particular,
\[
\boxed{
\mathrm{RH}\quad\Longleftrightarrow\quad
e^{-\epsilon T}W(T)\in L^2(0,\infty)
\ \text{for every }\epsilon>0.
}
\tag{L13}
\]
The reverse implication follows from (L10) for every \(a=\epsilon>0\), followed by the functional-equation symmetry \(\rho\leftrightarrow1-\rho\). For the forward implication, the standard RH consequence
\[
\psi(x)-x=O(x^{1/2}\log^2x)
\]
gives \(W(T)=O(T^2)\), which implies all the weighted norms in (L13).

Equation (L13) is a criterion, not progress on the unpaid estimate. Proving its prime-side norms without using RH or an equivalent zero-free assertion is exactly as hard as excluding off-line poles.

## L5. What unconditional bounds do and do not pay

The elementary estimate \(\psi(x)\le \log(\lfloor x\rfloor!)=O(x\log x)\) gives
\[
W(T)=O(Te^{T/2}),
\]
enough for the original Laplace half-plane but no improvement in zero location. Classical zero-free-region proofs of the prime number theorem give much better subexponential savings, for example
\[
\psi(x)-x=O\!\left(xe^{-c\sqrt{\log x}}\right)
\]
for some \(c>0\), hence
\[
W(T)=O\!\left(e^{T/2-c\sqrt T}\right).
\tag{L14}
\]
Yet the bound (L14) itself only has exponential type \(1/2\):
\[
\limsup_{T\to\infty}\frac1T\log^+|W(T)|\le\frac12.
\]
It therefore does not establish convergence in any half-plane \(\Re z>a\) with \(a<1/2\), so this estimate alone excludes no zero with \(1/2<\beta<1\). (The actual \(W\) could of course be smaller; (L14) does not show that.) Even the sharper classical subexponential PNT remainder bounds have the same limitation. A genuine advance must cross from a subexponential saving relative to \(e^{T/2}\) to an estimate of type \(e^{\epsilon T}\) for every \(\epsilon>0\), or prove the weighted form (L13).

This locates the exact obstruction to the proposed energy/spiral heuristic. The divergence of
\(\sum_p(\log p)^2/(p^{2\sigma}-1)\) at \(\sigma=1/2\) is an unsigned boundary fact. It supplies neither (L9) with \(a\downarrow0\) nor (L11). The prime-power spirals encode the frequencies \(k\log p\) in the Euler/logarithmic-derivative side; only after analytic continuation and contour displacement do the zero frequencies \(\gamma\) and growth exponents \(\beta-\tfrac12\) appear. The missing bridge is a signed, cutoff-uniform cancellation estimate strong enough to continue (L1) holomorphically across every line \(\Re z=\epsilon\).

The independently derived CRITICAL_THRESHOLD.md result reaches the same receiver from the energy side: after subtracting the pole and the explicit prime-power multiplicity correction, its only potentially nonholomorphic term is the signed measure \(d\psi(e^u)-e^u\,du\), with an extra factor \(u\). That agreement narrows the shared obstruction, but supplies no new bound on it.

## Result and remaining obstruction

**Result:** L1–L5 establish the exact prime-side transform, the correct convergence convention for the raw explicit formula, an absolutely convergent smoothed zero expansion, and a transform-pole theorem showing that cancellation cannot conceal an off-line zero from a smaller exponential or weighted-\(L^2\) bound.

**Not established:** no such smaller bound was proved. The known unconditional PNT remainders stop at exponential type \(1/2\). No gauge/scattering interpretation, golden spiral, light-cone physics, or finite numerical fit supplies the missing estimate.

**RESUME HERE:** derive a prime-side representation for one weighted norm in (L13), preferably after a compact \(T\)-smoothing for which (L8) is absolutely convergent. Expand its exact diagonal and off-diagonal prime-power terms and determine whether the signed off-diagonal kernel has any unconditional cancellation beyond the classical zero-free-region bound. Do not replace this with the unsigned prime energy or assume random phases.
