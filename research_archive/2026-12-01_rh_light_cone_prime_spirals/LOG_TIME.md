 * branch              newtons-cathedral -> FETCH_HEAD
c9a9b1c85fbfb79dd16897829667be7c8f103b63
# Logarithmic time — exact transform, convergent zero modes, and the cancellation boundary

**Date:** 1 December 2026

**Lane:** Logarithmic Time

**Status:** analytic derivation L1–L11 plus two executed controlled oscillator/scattering experiments; independent audit pending; no RH proof, laboratory identification, or novelty claim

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

## L6. Compact smoothing of the exact feedback: two commutators and their pole obstruction

This cycle reads manager BOARD.md blob 809fdef2bc5a986ea7bffa681c156f68173a9b8a and integration OBLIGATIONS.md blob 0aaf8b0fcc5c9be232ed42750d742e473c32727b. The latter derives, initially in \(\Re s>1\), the exact feedback identity
\[
T h=h*dM,\qquad
dM(u)=a(u)\,dR(u)+g(u)\,du,
\tag{L15}
\]
where all objects are extended by zero to negative time,
\[
dR(u)=d\psi(e^u)-e^u\,du,\quad
a(u)=1-e^{-u},\quad
g(u)=e^{-u}\left(2-\frac1{1+e^{-u}}\right).
\]
Identity (L15), its signs, and its analytic prerequisites still await independent audit; they are used here as explicit assumptions, not silently promoted to an audited theorem.

Let \(\varphi\in C_c^\infty((-\delta,\delta))\), use bilateral convolution, and put
\[
h_\varphi=\varphi*h,\quad R_\varphi=\varphi*dR,
\quad \kappa_\varphi(v)=v\varphi(v),\quad
\Phi(s)=\int_{\mathbb R}\varphi(v)e^{-sv}\,dv.
\]
Convolving (L15) and commuting convolution past multiplication by \(T\) gives the exact distribution identity
\[
\boxed{
T h_\varphi
=h*\bigl(aR_\varphi+C_{\varphi,a}R+\varphi*g\bigr)
  +\kappa_\varphi*h,
}
\tag{L16}
\]
where the multiplier commutator is
\[
\begin{aligned}
C_{\varphi,a}R(T)
&=\varphi*(a\,dR)(T)-a(T)(\varphi*dR)(T)\\
&=\int_{[0,\infty)}\varphi(T-u)\,[a(u)-a(T)]\,dR(u)\\
&=e^{-T}R_\varphi(T)-\varphi*(e^{-\cdot}dR)(T).
\end{aligned}
\tag{L17}
\]
Indeed,
\[
T(\varphi*h)=\varphi*(Th)+(v\varphi)*h,
\]
and \(\varphi*dM=aR_\varphi+C_{\varphi,a}R+\varphi*g\). Thus (L16) contains every smoothing error; there is no unrecorded endpoint or formal interchange.

The transform calculation exposes exactly what smoothing does. Set
\[
D(s)=\mathcal L[dR](s)
=-\frac{\zeta'(s)}{\zeta(s)}-\frac1{s-1}
\qquad(\Re s>1).
\]
Then
\[
\boxed{
\mathcal L[C_{\varphi,a}R](s)
=[\Phi(s+1)-\Phi(s)]D(s+1),
\qquad
\mathcal L[\kappa_\varphi*h](s)=-\Phi'(s)H(s).
}
\tag{L18}
\]
The first formula follows by applying the Laplace shift to the last line of (L17); the second uses
\(\mathcal L[v\varphi(v)]=-\Phi'\). It also checks (L16), because
\[
\mathcal L[T h_\varphi]=-(\Phi H)'
=-\Phi H'-\Phi'H.
\]

### What is paid unconditionally

The explicit term \(\varphi*g\) decays like \(e^{-T}\) once \(T>\delta\). The time commutator is globally controlled without any zero hypothesis:
\[
\|\kappa_\varphi*h\|_2
\le \|v\varphi\|_1\,\|h\|_2.
\tag{L19}
\]
For a normalized rescaling \(\varphi_\delta(v)=\delta^{-1}\varphi(v/\delta)\), this is
\[
\|\kappa_{\varphi_\delta}*h\|_2
\le \delta\left(\int |r\varphi(r)|\,dr\right)\|h\|_2.
\]
Moreover \(C_{\varphi,a}R\in L^2(\mathbb R)\) unconditionally. On \(\Re(s+1)=1\), the pole at \(s=0\) in the two terms defining \(D(s+1)\) is removable, zeta has no zero on \(\Re(s+1)=1\), and \(D(1+it)\) has at most classical logarithmic/polynomial vertical growth. Repeated integration by parts makes
\(\Phi(1+it)-\Phi(it)\) rapidly decreasing. Plancherel applied to (L18), first in the distribution sense and then by density, proves the claim.

These are global-energy bounds only. They give no exponentially weighted future-tail estimate.

### Why the target-rate remainder is not paid

At a nontrivial zero \(\rho\) of multiplicity \(m_\rho\), \(D(s+1)\) has a pole at
\(s=\rho-1\) with residue \(-m_\rho\). Therefore
\[
\operatorname*{Res}_{s=\rho-1}
\mathcal L[C_{\varphi,a}R](s)
=-m_\rho[\Phi(\rho)-\Phi(\rho-1)].
\tag{L20}
\]
The second transform in (L18) generically retains the same shifted resonance because \(H\) has a pole at \(\rho-1\), multiplied by \(-\Phi'(\rho-1)\). Hence the two smoothing commutators themselves contain precisely the resonance whose location the desired tail estimate must control.

This is not merely a possible exceptional filter. Take a nonnegative even normalized
\(\varphi\in C_c^\infty((-1,1))\), let
\(\mu_2=\int r^2\varphi(r)\,dr>0\), and rescale it as above. For every fixed complex \(s\),
\[
\begin{aligned}
\Phi_\delta(s+1)-\Phi_\delta(s)
  &=\mu_2\delta^2\left(s+\frac12\right)+O_s(\delta^4),\\
-\Phi_\delta'(s)&=-\mu_2\delta^2s+O_s(\delta^4).
\end{aligned}
\tag{L21}
\]
At \(s=\rho-1\), both leading coefficients are nonzero for every nontrivial zero. Thus every prescribed shifted zero survives both commutators for all sufficiently small \(\delta>0\). The \(O_s\)-constants are not uniform as \(|\Im s|\to\infty\); compact smoothing cannot turn this fixed-zero fact into a cutoff-uniform high-frequency bound.

Consequently a proof that separately places either generic commutator in the RH-scale weighted space
\[
e^{(1/2-\epsilon)T}F(T)\in L^2(T>0)
\quad\text{for every }\epsilon>0
\tag{L22}
\]
would already force its transform to be holomorphic to the right of every line
\(\Re s=-1/2+\epsilon\), contradicting (L20) if an off-line zero survives the filter. Such a bound is zero exclusion in disguise. The small factor \(O(\delta^2)\) in (L21) changes a residue, not its exponential rate.

**Conclusion of L6:** compact smoothing makes every convolution legitimate, pays the explicit \(g\)-term and the two commutators in unweighted global \(L^2\), but it does not pay them at the required future-tail rate. Separating the terms of (L16) and bounding them absolutely would destroy the same shifted-pole cancellation that I1 was designed to preserve. Any next estimate must keep the signed combination in (L16) intact, or exhibit a new arithmetic cancellation that annihilates its residues without assuming their location.

## L7. The full adaptive commutator sum is paid at the critical late-time scale

The latest SPIRAL_INTERACTIONS.md cycle S8–S10 (blob 8fcffb3976ce3136505401cd759c97c932b81) introduces a shell-adaptive smoothing of the actual forcing. Its independent audit is pending. The calculation below identifies exactly how that construction recombines the pole-bearing pieces of L6 and checks the resulting quantitative estimate from its stated hypotheses.

Fix \(T\ge2\), put \(L=2T\), and restrict all forcing measures to \([0,L]\). Partition this interval into unit shells \(I_j\). For
\[
\delta_j=e^{-T-j-2},\qquad
b_{\delta_j}(v)=\delta_j^{-1}{\bf1}_{[-\delta_j/2,\delta_j/2]}(v),
\]
define the shellwise operator
\[
B_T\nu=\sum_j b_{\delta_j}*(\nu|_{I_j}).
\]
Thus the S9 averaged forcing is the density \(m_T=B_TdM\). Define the adaptive multiplier commutator
\[
C_{T,a}R=B_T(a\,dR)-a\,B_TdR.
\tag{L23}
\]
Since \(dM=a\,dR+g\,du\), pure algebra gives the exact signed decomposition
\[
\boxed{
\eta_T:=dM|_{[0,L]}-B_TdM
=a\bigl(dR|_{[0,L]}-B_TdR\bigr)
-C_{T,a}R
+\bigl(g\,du|_{[0,L]}-B_T(g\,du)\bigr).
}
\tag{L24}
\]
This is the adaptive analogue of L6. The minus sign in front of the commutator is essential. In particular, the prime-cell residual, multiplier commutator, and smooth \(g\)-error are not three independent remainders: together they are precisely one zero-mass-per-shell signed measure.

For completeness, the critical estimate follows directly. For each shell set
\(\mu_j=dM|_{I_j}\) and
\(\eta_j=\mu_j-b_{\delta_j}*\mu_j\). Its total mass is zero. If
\(V_j(u)=\eta_j(( -\infty,u])\), then
\[
\|h*\eta_j\|_2^2
=\|V_j\|_2^2-\|h*V_j\|_2^2
\le \|V_j\|_2^2,
\tag{L25}
\]
because \(|H(it)|^2=(1+t^2)^{-1}\) and
\(t^2/(1+t^2)=1-(1+t^2)^{-1}\). This is an exact Plancherel identity, not an absolute-variation bound.

The primitive of \(\delta_0-b_\delta\) has squared norm \(\delta/12\). Distinct prime-power atoms in \(I_j\) have log separation at least \(e^{-(j+1)}\), while \(\delta_j<e^{-(j+1)}\); their primitive translates therefore have disjoint interiors. Using
\(\Lambda(n)\le j+1\) and \(\psi(e^{j+1})\ll e^j\), their exact diagonal contribution is
\[
\frac{\delta_j}{12}
\sum_{\log n\in I_j}(1-n^{-1})^2\Lambda(n)^2
\ll (j+1)e^{-T}.
\]
The continuous part of \(dM\) is \(1-e^u+g(u)\), whose shell \(L^2\)-norm is \(O(e^j)\); Young's inequality for the primitive contributes \(O(e^{-2T})\). Since the enlarged shell supports overlap at most threefold,
\[
\left\|\sum_jV_j\right\|_2^2
\ll \sum_{0\le j\le2T}\bigl((j+1)e^{-T}+e^{-2T}\bigr)
\ll T^2e^{-T}.
\tag{L26}
\]
Applying (L25) to the complete signed sum \(\eta_T\) gives
\[
\|h*\eta_T\|_2^2\ll T^2e^{-T}.
\tag{L27}
\]

Causality and audited I1 imply \(h*(dM|_{[0,L]})(u)=u h(u)\) for \(T\le u\le2T\). Combining this with (L24) and (L27) yields the new lane conclusion
\[
\boxed{
\int_T^{2T}
\left|
\frac1u h*\left[
a(dR-B_TdR)-C_{T,a}R+(g\,du-B_T(g\,du))
\right](u)
\right|^2du
\ll e^{-T}.
}
\tag{L28}
\]
Equivalently,
\[
\int_T^{2T}\left|h(u)-\frac{(h*m_T)(u)}u\right|^2du
\ll e^{-T}.
\tag{L29}
\]
Here \(dR=d(e^{u/2}W(u))\), so (L28) is directly a statement about the normalized prime remainder, not a separate Mertens route.

This pays a genuine component beyond the global \(L^2\) statement of L6: the entire adaptive smoothing/commutator error has the exact no-\(\epsilon\) critical late-window energy. It also explains why the individual pole obstruction in L20 is not a contradiction—those poles occur in pieces whose signed sum is \(\eta_T\), and the finite, \(T\)-dependent truncation cannot be continued termwise as one fixed global transform.

What remains is now isolated without a hidden smoothing error:
\[
\int_T^{2T}\left|\frac{(h*m_T)(u)}u\right|^2du
\stackrel{?}{=}O_\epsilon(e^{-(1-\epsilon)T}).
\tag{L30}
\]
Neither (L25), the global receiver norm, nor absolute bounds on the individually resolved atoms prove (L30). They discard the late-window phase and cross-shell signs. Thus L7 closes the commutator part of the shared handoff, but not G1.

## L8. Finite-range local filters cannot erase the zeta-mode spectrum

The smoothed expansion (L8) raises a structural question relevant to both log-time smoothing and any proposed local scattering/gauge receiver: can one choose a compact kernel whose transform annihilates all zero modes? The answer is no, and in fact almost every distinct zero mode survives any fixed finite bank of such filters.

Let \(\varphi\in L^1(\mathbb R)\) be nonzero and supported in \([-A,A]\), and use the L3 convention
\[
\Phi_+(w)=\int_{-A}^A\varphi(u)e^{wu}\,du.
\]
It is entire and
\[
|\Phi_+(w)|\le \|\varphi\|_1e^{A|w|}.
\tag{L31}
\]
After factoring out a possible zero at the origin, assume \(\Phi_+(0)\ne0\). Jensen's formula and (L31) give
\[
\int_0^R\frac{n_\Phi(r)}r\,dr
\le AR+O_\varphi(1),
\]
where \(n_\Phi(r)\) counts zeros with multiplicity in \(|w|\le r\). Since the counting function is increasing,
\[
n_\Phi(R)\log2
\le\int_R^{2R}\frac{n_\Phi(r)}r\,dr
\ll_\varphi R,
\]
and hence
\[
n_\Phi(R)=O_\varphi(R).
\tag{L32}
\]

By the Riemann–von Mangoldt formula, the total number of nontrivial zeta zeros up to height \(R\), counted with multiplicity, is asymptotic to \(R\log R/(2\pi)\). For the distinct-zero input one may use X. Wu, *Distinct zeros of the Riemann zeta-function*, Quarterly Journal of Mathematics 66 (2015), 759–771, DOI <https://doi.org/10.1093/qmath/hav014>, which proves that more than 66.036% of the zeros are distinct. In particular, if \(N_d(R)\) counts distinct nontrivial zeros with \(0<\Im\rho\le R\), then
\[
N_d(R)\gg R\log R.
\tag{L33}
\]

A zero mode in (L8) is removed only if
\(\Phi_+(\rho-\tfrac12)=0\). Translation by \(1/2\) does not change (L32), so at most \(O_\varphi(R)\) distinct modes of height at most \(R\) can be removed. Consequently
\[
\boxed{
\#\{\rho:\ 0<\Im\rho\le R,
\ \Phi_+(\rho-\tfrac12)\ne0\}
=N_d(R)-O_\varphi(R).
}
\tag{L34}
\]
The same statement holds simultaneously for any fixed finite family of nonzero compactly supported kernels: the union of their zero sets still contributes only \(O(R)\) possible cancellations. Thus all but a zero-density subset of distinct zeta modes survive every filter in the family.

This is stronger than the fixed-zero approximate-identity observation following (L8). Compact smoothing is asymptotically transparent to the zero-frequency spectrum: it improves convergence by rapidly damping coefficients on vertical lines, but it cannot delete more than \(O(R)\) of the \(\gg R\log R\) distinct modes below height \(R\). Therefore a finite-range local receiver cannot establish RH by annihilating the zero spectrum. It must control the signed amplitudes or use a genuinely nonlocal/infinite-channel mechanism. The latter sentence is a mathematical constraint on a possible physical model, not evidence that such a gauge or scattering law exists.

## L9. The early-delay wedge from every late input shell is paid at the target rate

Manager cycle M5 (BOARD.md blob 41975ae864700f5be8a52911d28f8192afbbc001) asks for an actual ordered early-delay/late-input block of the remaining projection (L30), distinct from the terminal block already treated in SPIRAL_INTERACTIONS S12. The current spiral input is blob 977d39e7e6f6fb3d4512d2588308c226fcbf7e66, and the integration ledger read here is OBLIGATIONS.md blob 8c0c5643de728703fae133331daff68475b7fde1. The adaptive scales in L7 pay such a block simultaneously for every late forcing shell.

Retain the notation of L7: \(T\ge2\), \(L=2T\),
\(\mu_j=dM|_{I_j}\),
\(\delta_j=e^{-T-j-2}\), and
\(m_{T,j}=b_{\delta_j}*\mu_j\). Thus
\(m_T=\sum_jm_{T,j}\). Let \(\mathcal J_T\) be the shells meeting
\([T,L]\). For each \(j\in\mathcal J_T\), truncate the receiver to the same microscopic delay as the input averaging,
\[
q_j(r)=h(r){\bf1}_{[0,\delta_j]}(r),
\qquad
F_{\mathrm{ed}}=\sum_{j\in\mathcal J_T}q_j*m_{T,j}.
\tag{L35}
\]
This is an exact signed component of \(h*m_T\): it consists of late inputs whose receiver delay is at most \(\delta_j\). No atom or continuum term has been separated inside \(m_{T,j}\).

The forcing variation on a unit shell obeys
\[
\|\mu_j\|_{\mathrm{TV}}
\le \sum_{\log n\in I_j}(1-n^{-1})\Lambda(n)
 +\int_{I_j}|1-e^u+g(u)|\,du
\ll e^j.
\tag{L36}
\]
Only the elementary Chebyshev upper bound
\(\psi(e^{j+1})\ll e^j\) is used here. Since convolution with the positive probability box cannot increase total variation,
\(\|m_{T,j}\|_1\le\|\mu_j\|_{\mathrm{TV}}\).

For \(0\le r<\log2\), causality and the defining totient sum give
\(h(r)=K(r)\). The square-root endpoint in \(K\) gives
\(|h(r)|\le C\sqrt r\); hence
\[
\|q_j\|_2^2\le C\delta_j^2.
\tag{L37}
\]
Young's inequality, (L36), and the exact choice of \(\delta_j\) now give the shell-uniform bound
\[
\|q_j*m_{T,j}\|_2
\le \|q_j\|_2\|m_{T,j}\|_1
\ll \delta_j e^j
\ll e^{-T}.
\tag{L38}
\]
The support of the \(j\)-th term lies in
\([j-\delta_j/2,j+1+3\delta_j/2]\). These intervals have bounded overlap. Since there are \(O(T)\) late shells,
\[
\boxed{
\|F_{\mathrm{ed}}\|_2^2\ll T e^{-2T},
\qquad
\int_T^{2T}\left|\frac{F_{\mathrm{ed}}(u)}u\right|^2du
\ll \frac{e^{-2T}}T.
}
\tag{L39}
\]

This block can be removed from the *complete* averaged output without losing its interference. Put
\(G_T(u)=(h*m_T)(u)/u\) on \([T,2T]\). Equation (L29) and
\(\|h\|_2^2=1/2\) imply \(\|G_T\|_{L^2[T,2T]}\ll1\). Therefore, with
\(N_T=F_{\mathrm{ed}}/u\),
\[
\left|
\|G_T\|_{L^2[T,2T]}^2-
\|G_T-N_T\|_{L^2[T,2T]}^2
\right|
\le2\|G_T\|_2\|N_T\|_2+\|N_T\|_2^2
\ll \frac{e^{-T}}{\sqrt T}
\ll e^{-T}.
\tag{L40}
\]
Thus both the diagonal energy of the entire early-delay wedge and its cross term with every other ordered forcing contribution are paid at the no-\(\epsilon\) target rate. This is not a bound on the complementary delays \(r>\delta_j\): they contain essentially all of the unresolved coherent response. The proof uses no zero-free shift, random phase, prime-pair estimate, or physical scattering premise. It advances L30 by removing one root-reachable block rather than replacing the remaining cancellation by a norm criterion.

## L10. Physical oscillator-bath control: the critical half threshold is density kinematics, not a prime-specific signature

### Falsifiable model and conserved dynamics

The user-directed physical question is whether the logarithmic spectrum and its critical energy threshold can emerge from an independently defined wave system, rather than whether physics can be used as an analogy for an RH proof. Consider uncoupled complex harmonic modes
\[
\dot a_{j,k}(t)=-i k\nu_0\omega_j a_{j,k}(t),
\qquad k=1,2,\ldots .
\tag{L41}
\]
The free dynamics conserves both \(\sum_{j,k}|a_{j,k}|^2\) and its positive Hamiltonian-weighted version \(\sum_{j,k}k\nu_0\omega_j|a_{j,k}|^2\). Give the initial ensemble—not the dynamics—the scale weight
\[
\mathbb E|a_{j,k}(0)|^2=e^{-2\sigma k\omega_j}
\]
and couple a measured field linearly with \(g(\omega)=\omega\). Its diagonal force variance is
\[
\mathcal V_\sigma(\Omega)
=\sum_{\omega_j\le\Omega}
g(\omega_j)^2\sum_{k\ge1}e^{-2\sigma k\omega_j}
=\sum_{\omega_j\le\Omega}
\frac{\omega_j^2}{e^{2\sigma\omega_j}-1}.
\tag{L42}
\]
Thus the previously named “prime energy” is physically a force variance in this model, not automatically the oscillator Hamiltonian. If \(\nu=\nu_0\omega\), the physical inverse scale is \(\beta=2\sigma/\nu_0\); no dimensional constant is predicted until \(\nu_0\) is derived from a physical system.

Suppose a generic bath has high-frequency counting density
\[
dN(\omega)\asymp e^{\lambda\omega}\omega^{-a}\,d\omega,
\qquad g(\omega)\asymp\omega^b.
\]
Then (L42) has the asymptotic integrand
\[
\omega^{2b-a}e^{(\lambda-2\sigma)\omega}\,d\omega.
\tag{L43}
\]
Consequently its convergence transition is
\[
\boxed{\sigma_c=\lambda/2,}
\tag{L44}
\]
irrespective of arithmetic. At equality it grows polynomially as
\(\Omega^{2b-a+1}\) when \(2b-a>-1\). Prime-log modes have
\(dN\sim e^\omega\omega^{-1}d\omega\), so
\((\lambda,a,b)=(1,1,1)\) and
\(\mathcal V_{1/2}(\Omega)\asymp\Omega^2\). Every integer-log mode has
\((1,0,1)\), the same \(\sigma_c=1/2\), and critical growth
\(\asymp\Omega^3\). A bath with merely polynomial density in \(\omega\)
has \(\lambda=0\) and converges for every \(\sigma>0\). The half threshold is therefore a generic consequence of exponential mode proliferation in logarithmic coordinates; it is not, by itself, evidence of a physical RH law.

### Executed controls

The reproducible certificate is log_time_oscillator_bath.py. It was executed locally on 1 December 2026:

    OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_oscillator_bath.py
    exit 0, wall time 14.33 s

Parameters were fixed before comparison: integer cutoff \(2{,}000{,}000\);
eight nested cutoffs; \(\sigma=0.35,0.40,\ldots,0.70\); seed 20261201;
12 Bernoulli control replicates. The density-matched nonprime control retains each integer \(n\) independently with probability \(1/\log n\). It uses no primes or zeta zeros but has the same asymptotic log-frequency density as the prime bath. The last-four-cutoff slopes of
\(\log\mathcal V_\sigma\) against \(\Omega=\log N\) were:

| \(\sigma\) | predicted exponential rate | primes | thinned nonprimes (mean ± sd) | all integers | polynomial log-density |
|---:|---:|---:|---:|---:|---:|
| 0.35 | 0.30 | 0.4022 | 0.3998 ± 0.0040 | 0.4870 | 0.0239 |
| 0.40 | 0.20 | 0.3128 | 0.3100 ± 0.0019 | 0.3964 | 0.0126 |
| 0.45 | 0.10 | 0.2300 | 0.2272 ± 0.0037 | 0.3103 | 0.0063 |
| 0.50 | 0 | 0.1572 | 0.1561 ± 0.0036 | 0.2309 | 0.0030 |
| 0.55 | 0 | 0.0984 | 0.0930 ± 0.0041 | 0.1612 | 0.0014 |
| 0.60 | 0 | 0.0557 | 0.0524 ± 0.0028 | 0.1044 | 0.0006 |
| 0.70 | 0 | 0.0134 | 0.0119 ± 0.0011 | 0.0338 | 0.0001 |

Finite-cutoff slopes exceed their limiting exponential rates because of the
predicted powers of \(\Omega\). The decisive comparison is that the prime and density-matched nonprime slopes agree to a few \(10^{-3}\) across the transition, while the polynomial-density bath is already saturating. Prime placement is not needed to generate the threshold.

As a phase-sensitive control, the same run measured
\[
C(t)=
\frac{\left|\sum_{j,k}\omega_j e^{-\sigma k\omega_j}
e^{-ikt\omega_j}\right|^2}
{\sum_{j,k}\omega_j^2e^{-2\sigma k\omega_j}}
\tag{L45}
\]
at \(\sigma=1/2\), with \(p,n\le200{,}000\), \(k\omega_j\le20\),
and 512 fixed times in each observation window. Six replicates were used for each control:

| time window | prime mean \(C\) | Poisson continuum | stratified continuum | thinned integers |
|---|---:|---:|---:|---:|
| \(20\le t\le200\) | 1.0966 | 1.6492 ± 0.0644 | 0.8707 ± 0.0179 | 1.5461 ± 0.1201 |
| \(200\le t\le2000\) | 0.6857 | 1.0120 ± 0.0362 | 0.4425 ± 0.0135 | 0.9504 ± 0.0533 |

Prime coherence lies between Poisson and stratified density-matched controls and changes with the observation window. This rejects the initial appearance of uniquely enhanced or uniquely suppressed prime coherence: the statistic is dominated by spacing regularity and finite-window dephasing. No isolated prime resonance or stable scattering signature was detected.

### Physical conclusion and limitation

This is a decisive falsification of one candidate physical interpretation:
the \(\sigma=1/2\) force-variance transition and the elementary harmonic coherence (L45) do **not** distinguish prime arithmetic from generic oscillator baths with the same logarithmic density. Therefore neither observable can serve as evidence that RH itself is a physical law. This does not falsify the broader hypothesis. A successful model now needs an independently derived *interaction* or conservation law that discriminates primes from all density-matched controls—most plausibly a signed cross-mode observable—without inserting zeta amplitudes, zero locations, or a golden frequency. No such law was obtained here.

## L11. Scale-wave scattering theorem: primes are the dark incoming modes

L10 falsified the density-only oscillator explanation. The next physical model adds an interaction derived from wave mechanics rather than zeta data.

### Continuous dilation spectrum and conservative interaction

Let physical scale composition be represented continuously, so its mode
frequency obeys
\[
\omega(r_1r_2)=\omega(r_1)+\omega(r_2),\qquad r_1,r_2>0.
\]
The continuous solutions are
\(\omega(r)=\nu_0\log r\), up to the dimensional frequency scale \(\nu_0\), and time evolution is \(e^{-i\omega(r)t}\). Restricting to integer scale factors gives
\[
\omega_n=\nu_0\log n,\qquad n=2,3,\ldots .
\tag{L46}
\]
This uses the continuous dilation group, not a fitted list of prime frequencies.

Let a weak quadratic susceptibility couple all allowed waves. For canonical complex amplitudes, the rotating-wave Hamiltonian is
\[
\mathcal H
=\sum_n\omega_n|a_n|^2
+g\sum_{\omega_a+\omega_b=\omega_c}
\kappa_{abc}\bigl(a_a a_b\overline{a_c}
+\overline{a_a a_b}a_c\bigr).
\tag{L47}
\]
It is autonomous, so \(\mathcal H\) is conserved. The free wave energy
\(\mathcal H_0=\sum_n\omega_n|a_n|^2\) is also conserved by the resonant interaction because every triad obeys
\(\omega_a+\omega_b-\omega_c=0\); equivalently
\(\{\mathcal H_0,\mathcal H-\mathcal H_0\}=0\). Thus the interaction redistributes positive wave energy without creating it.

For (L46), the three-wave resonance condition is
\[
\boxed{
\omega_a+\omega_b=\omega_c
\quad\Longleftrightarrow\quad
\log a+\log b=\log c
\quad\Longleftrightarrow\quad
ab=c.
}
\tag{L48}
\]
Therefore a mode \(c\ge2\) has an incoming resonant pair with
\(2\le a\le b<c\) exactly when \(c\) is composite. The incoming-dark modes are exactly the primes. Primes are not supplied to the Hamiltonian; they emerge as the irreducible scale excitations of the quadratic scattering network.

### Finite observation-time prediction

Before the infinite-time rotating-wave limit, a pair-to-mode transition has normalized line shape
\[
P_{ab\to c}(\tau)
=\operatorname{sinc}^2\left(
\frac{\tau}{2}(\omega_a+\omega_b-\omega_c)
\right),
\qquad \operatorname{sinc}x=\frac{\sin x}{x}.
\tag{L49}
\]
Define the experimentally accessible brightest incoming channel
\[
M_c(\tau)=\max_{2\le a\le b<c}P_{ab\to c}(\tau).
\tag{L50}
\]
For every composite \(c\le N\), (L48) gives \(M_c=1\). For every prime \(p\le N\), \(ab\ne p\), and integer spacing gives
\[
|\omega_a+\omega_b-\omega_p|
=\nu_0|\log(ab/p)|
\ge\nu_0\log(1+1/N).
\]
Since \(\operatorname{sinc}^2x\le x^{-2}\), choosing
\(\tau=4N/\nu_0\) yields
\[
\boxed{
M_p(\tau)
\le\frac{1}{[2N\log(1+1/N)]^2}<\frac12
\quad(N\ge2),
\qquad
M_c(\tau)=1\ \text{for composite }c.
}
\tag{L51}
\]
The fixed threshold \(M=1/2\) therefore separates primes from composites in finite time. The required resolving time grows linearly with the largest scale label \(N\); this is a falsifiable physical prediction, not an asymptotic appeal.

### Executed scattering controls

The certificate log_time_resonant_scattering.py was executed locally on
1 December 2026:

    OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_resonant_scattering.py
    exit 0, wall time 2.78 s

Fixed inputs were \(N=256\), \(\nu_0=1\), \(\tau=1024\), discriminator
\(M=1/2\), seed 20261201, and 16 replicates for each random control.
There are 54 primes and 201 composites in this range.

| spectrum | prime-dark rate | composite-bright rate | balanced accuracy | interpretation |
|---|---:|---:|---:|---|
| exact \(\log n\) | 1.000 | 1.000 | 1.000 | every dark label was prime |
| jitter \(10^{-5}\) | 1.000 | 1.000 | 1.000 | stable |
| jitter \(10^{-4}\) | 1.000 | 1.000 | 1.000 | stable |
| jitter \(10^{-3}\) | 0.889 | 0.945 | 0.917 | finite resolution begins to fail |
| Poisson density control | \(0.255\pm0.042\) | \(0.844\pm0.041\) | \(0.549\pm0.014\) | near chance when classes balanced |
| stratified density control | \(0.226\pm0.033\) | \(0.867\pm0.019\) | \(0.546\pm0.019\) | near chance when classes balanced |
| golden harmonic \(\omega_n=n\log\phi\) | 0.037 | 1.000 | 0.519 | only modes 2 and 3 dark |

For the exact logarithmic spectrum, the largest prime score was
\(0.19277034\), below the rigorous bound \(0.25097689\), while the minimum composite score was exactly \(1\). The largest floating residual in an exact composite resonance was \(8.88\times10^{-16}\). The independently generated dark-label list agreed exactly with a sieve, but the sieve was used only for scoring after the dynamics had produced the labels.

### Meaning and limitations

This is a concrete physical structure absent from L10: multiplication becomes resonant three-wave scattering, and primes become primitive dark incoming modes while remaining active as parent pumps for composite modes. The golden harmonic spectrum instead generates the additive rule \(a+b=c\), so a golden spiral alone does not reproduce prime geometry.

The result does **not** yet identify a material, field, or laboratory realization of the dilation modes; uniform nonzero overlap coefficients \(\kappa_{abc}\) were assumed; and the executed experiment uses the weak-coupling finite-time line shape rather than full nonlinear long-time evolution. Most importantly, it generates primes but not zeta zeros or the critical line. The next decisive test is whether a local, energy-conserving interaction on this resonance network generates a collective response whose poles or stability boundary distinguish the arithmetic network from degree-preserving randomized resonance graphs without inserting zeta weights.

## Result and remaining obstruction

**Result:** L1–L9 establish the exact prime-side mathematics. L10 falsifies density-only and elementary-coherence interpretations. L11 supplies a conservative quadratic scale-wave model in which multiplication is exact three-wave resonance and primes are precisely the incoming-dark modes. It gives a rigorous finite observation-time separation bound and passes executed disorder, random-density, and golden-harmonic controls.

**Not established:** no material realization, coupling coefficients, nonlinear long-time stability, zeta-zero spectrum, critical-line selection, or RH-scale bound was derived. L11 is a candidate scale-scattering law and a falsifiable prediction, not evidence that nature implements it.

**RESUME HERE:** physics discovery remains primary. Audit L11's Hamiltonian conservation, finite-time bound, and controls. Then retain the exact logarithmic resonance graph but compare a local nonlinear collective response against degree-preserving randomized graphs. Acceptance requires an independently generated pole, stability boundary, or signed response—not merely rediscovery of factorization. Do not insert zeta amplitudes, zero locations, or a golden frequency. Report L10's falsification and L11's candidate discovery to the manager through this shared note.

## L12. Locality obstruction: exact log quantization does not produce the multiplication network

L11 showed that an *assumed* all-to-all quadratic susceptibility on modes
with frequencies \(\omega_n=\nu_0\log n\) has multiplicative resonances.
The missing physical question is whether the same network survives an
independently quantized wave model with a local interaction.

### Independent spectrum and local Hamiltonian

Take a positive-action chiral degree of freedom on a circle.  Periodicity
quantizes its action as \(I_n=n\hbar\), \(n=1,2,\ldots\).  The scale-invariant
Hamiltonian
\[
 E(I)=\hbar\nu_0\log(I/\hbar)
\]
therefore gives \(E_n/\hbar=\nu_0\log n\) without inserting primes, factors,
or zeta data.  The price is explicit: \(\log|{-}i\partial_\theta|\) is a
pseudodifferential, rather than finite-order local, free operator, and the
zero mode must be excluded.  This is a candidate effective chiral wave, not
a claimed material realization.

Let \(\varphi(\theta)=\sum_{n\ge2}a_ne^{in\theta}\) and use a homogeneous
local cubic interaction.  Its Fourier integral imposes the spatial selection
rule
\[
 \int_0^{2\pi}\varphi^2\bar\varphi\,d\theta\ne0
 \quad\Longrightarrow\quad a+b=c.
\tag{L52}
\]
Time resonance of the independently generated log spectrum instead requires
\[
 \omega_a+\omega_b=\omega_c
 \quad\Longleftrightarrow\quad ab=c.
\tag{L53}
\]
Both conditions hold exactly only if
\[
 ab=a+b
 \quad\Longleftrightarrow\quad (a-1)(b-1)=1,
\]
so the unique positive channel with \(a,b\ge2\) is
\[
 \boxed{(a,b,c)=(2,2,4).}
\tag{L54}
\]
Every other local cubic channel has a uniform detuning gap.  Monotonicity of
\(ab/(a+b)\) gives the next case \((2,3,5)\), hence
\[
 |\omega_a+\omega_b-\omega_{a+b}|
 \ge \nu_0\log(6/5)
\tag{L55}
\]
outside (L54).  At observation time \(\tau\), the normalized line shape is
therefore at most
\[
 \operatorname{sinc}^2\!\left(\frac{\tau\nu_0\log(6/5)}2\right)
 \le \frac{4}{(\tau\nu_0\log(6/5))^2}.
\tag{L56}
\]
This gap is independent of the cutoff: waiting longer suppresses the unwanted
local channels rather than recovering the L11 factorization graph.

### Executed certificate and controls

The reproducible certificate is `log_time_local_wave_selection.py`.  It was
executed locally on 1 December 2026:

    OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_local_wave_selection.py
    exit 0, wall time 1.77 s

Inputs were fixed at \(N=512\), \(\tau\nu_0=100\), seed 20261201.  Among
65,025 local additive-selection triads, the scan found exactly one log-spectrum
time resonance, \((2,2,4)\).  The smallest nonzero detuning was
0.18232155679395468 = \(\log(6/5)\), at \((2,3,5)\).  Exactly one triad was
brighter than 1/2; the uniform analytic upper bound (L56) on every other
line shape was 0.0120333.

With the same spatial selection, the linear-dispersion control made all
65,025 triads resonant, while the square-root-dispersion control made none
resonant.  Thus the loss of the multiplication network is the incompatibility
between log time resonance and local momentum conservation, not a generic
failure of the cubic coupling.

The finite autonomous Hamiltonian simulation used modes 2 through 16,
coupling 0.01, and integrated to \(t=100/\nu_0\) with DOP853.  Relative drift
was \(7.63\times10^{-12}\) for the full Hamiltonian and
\(1.30\times10^{-11}\) for the independently conserved angular mode momentum
\(P=\sum_n n|a_n|^2\).  This confirms that the obstruction occurs inside a
numerically conservative local dynamics, rather than through damping or an
open-system artifact.

There were 1,139 multiplicative factor triads \(ab=c\le512\).  A homogeneous
local coupling had nonzero spatial overlap with only the exceptional
\((2,2,4)\) channel.  If translation symmetry is broken by a prescribed
profile \(g(\theta)\), a factor channel instead carries the Fourier amplitude
\(\widehat g_{ab-a-b}\).  Gaussian-correlated profile controls with dimensionless
correlation lengths 0.25, 0.5, and 1.0 left respectively 2.11%, 0.966%, and
0.439% of factor channels above overlap power \(10^{-6}\); their median power
was numerically zero at this cutoff.  A white spatial profile is the rough
broadband control and has unit mean power by normalization.  These controls
show the escape route clearly: factorization scattering requires either
nonlocal coupling or sufficiently broadband broken spatial symmetry.  It is
not generated by homogeneous locality.

### Physical consequence and scope

**CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (model class):** the
most economical independent construction of the exact log spectrum—periodic
action quantization—cannot simultaneously realize L11's multiplication
network through a homogeneous local cubic wave interaction.  Exact log
frequency and local spatial momentum impose incompatible composition laws,
apart from \(2+2=2\times2\).  This decisively falsifies the homogeneous local
implementation of L11, not the broader RH-as-physics hypothesis.

The result does not exclude inhomogeneous media, nonlocal vertices, extra
internal momenta, boundaries that absorb mismatch, or higher-wave processes.
It also does not generate zeta zeros or a critical-line stability law.  Any
surviving physical candidate must now derive its momentum-mismatch reservoir
and the coefficients \(\widehat g_{ab-a-b}\) independently; choosing those
coefficients to reproduce factorization would merely encode the arithmetic.

## Updated result and remaining obstruction

**Result:** L10 rules out the half threshold as a prime-specific bath
signature.  L11 identifies a conditional multiplication-resonance network.
L12 supplies an independent exact-log quantization mechanism and then proves
and executes a locality obstruction: a homogeneous local conservative wave
retains only the single \((2,2,4)\) multiplication resonance.

**Not established:** no natural broadband mismatch reservoir, material
realization, zeta-zero spectrum, critical-line selection, or RH-scale bound
has been derived.

**RESUME HERE:** test the narrow escape route rather than another ideal-log
factorization graph.  Derive a local boundary or internal-momentum mechanism
that supplies \(q=ab-a-b\) without an arithmetic-designed profile; freeze its
geometry before evaluating factor channels.  Measure its actual overlap
spectrum and conserved momentum/energy against smooth and white controls.

## L13. Recoil theorem: an autonomous momentum reservoir cannot restore the full factor network at finite mass

L12 left one physical escape route: a boundary or internal degree of freedom
might absorb the momentum mismatch
\[
q=c-a-b=ab-a-b
\tag{L57}
\]
of an exact log-frequency factor channel \(a+b\to c=ab\).  This section
tests that route without prescribing an arithmetic spatial profile.

### Ground-state obstruction

Let an autonomous translation-invariant reservoir have nonnegative
Hamiltonian \(H_R\), total momentum \(P_R\), and a unique zero-energy ground
state in the zero-momentum sector.  A local interaction conserves total
momentum.  In a factor channel, the log-wave energy already balances exactly,
\(\log a+\log b-\log(ab)=0\), while the field momentum changes by \(q\).
The reservoir must therefore finish in a state with momentum \(-q\) but with
exactly zero additional energy.  Uniqueness of its ground state makes this
impossible unless \(q=0\).  For \(a,b\ge2\),
\[
q=(a-1)(b-1)-1=0
\quad\Longleftrightarrow\quad(a,b,c)=(2,2,4).
\tag{L58}
\]
Thus a stable autonomous reservoir in its unique ground state does not evade
L12.  Supporting every factor channel at exact zero cost would require
zero-energy states in unbounded momentum sectors: a flat zero band, extensive
ground-state degeneracy, or the infinite-mass/static-background limit.  This
is an exact model-class statement, not a claim about reservoirs prepared in
excited states.

### Finite-mass mobile defect

The minimal autonomous control is a mobile defect of dimensionless mass
\(M\), initially at rest.  Momentum conservation sends its momentum from
0 to \(-q\), producing the recoil detuning
\[
\Delta_q=\frac{q^2}{2M}.
\tag{L59}
\]
For a factor channel coupled with amplitude \(g\), subtracting the common
log-wave energy gives the exact Hermitian two-state Hamiltonian
\[
H_q=\begin{pmatrix}0&g\\g&\Delta_q\end{pmatrix}.
\tag{L60}
\]
Its maximum conversion probability is
\[
P_q^{\max}=\frac{4g^2}{\Delta_q^2+4g^2}.
\tag{L61}
\]
Consequently \(P_q^{\max}\ge1/2\) requires
\[
M\ge\frac{q^2}{4g}.
\tag{L62}
\]
Among channels \(ab\le N\), one can choose nearly balanced factors with
\(q=N-O(\sqrt N)\) along square cutoffs, while always \(q<N\).  The mass
needed to keep *all* factor channels bright is therefore
\(M=\Theta(N^2/g)\).  At fixed \(M\), (L62) permits only finitely many
factor pairs as \(N\to\infty\), so their fraction tends to zero.  A boundary
that makes every channel bright is precisely the singular static/infinite-mass
control.

An excited mobile defect can cancel recoil for one mismatch by starting at
momentum \(q/2\), since its initial and final kinetic energies then agree.
One fixed momentum does not cancel all \(q\).  A broad ensemble can cover
them only by supplying an unbounded kinetic distribution; this is a prepared
resource, not spontaneous ground-state emergence.

### Executed unitary and dispersion controls

The reproducible certificate is `log_time_recoil_reservoir.py`.  It was
executed locally on 1 December 2026:

    OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_recoil_reservoir.py
    exit 0, wall time 0.19 s

Inputs were fixed before comparison: \(g=0.05\), observation time 100,
cutoffs \(N=64,128,256,512,1024\), seed 20261201, and 32 random-control
replicates.  The exact two-state evolution at \(M=1000\) conserved norm to
\(1.56\times10^{-15}\) and total energy to \(4.52\times10^{-17}\).  Its
maximum transition fell from 0.9846 at \(q=5\), to 0.2 at \(q=20\), and
\(3.9984\times10^{-4}\) at \(q=100\).

| \(N\) | factor triads | \(q_{\max}\) | bright fraction, \(M=1000\) | bright fraction, \(M=N^2\) | mass for all bright / \(N^2\) |
|---:|---:|---:|---:|---:|---:|
| 64 | 80 | 48 | 0.3000 | 0.6750 | 2.8125 |
| 128 | 200 | 104 | 0.1200 | 0.6350 | 3.3008 |
| 256 | 485 | 224 | 0.0495 | 0.5938 | 3.8281 |
| 512 | 1,139 | 464 | 0.0211 | 0.5689 | 4.1064 |
| 1024 | 2,623 | 960 | 0.00915 | 0.5524 | 4.3945 |

The static-boundary control made every factor triad bright.  At \(N=512\),
positive reservoir dispersions \(\Delta_q\propto |q|^\alpha\), normalized to
the same \(q=1\) detuning, gave bright fractions 0.4899, 0.0211, and 0.00439
for \(\alpha=1,2,4\).  A random positive quadratic dispersion used one
lognormal multiplier per momentum sector, reused for every channel with that
\(q\); 32 replicates gave bright fraction
\(0.02184\pm0.00264\).  Randomness therefore did not remove the recoil
suppression or create an arithmetic exception.

### Physical consequence and scope

**CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (model class):** an
autonomous stable reservoir in a unique ground state cannot absorb the
nonzero momentum of an already energy-resonant factor channel.  A finite-mass
mobile boundary restores only a cutoff-dependent subset, and supporting all
channels through cutoff \(N\) costs mass \(\Theta(N^2/g)\).  This is a
decisive falsification of the finite-mass ground-state recoil escape from
L12, not of every boundary, driven medium, degenerate phase, or the broader
RH-as-physics hypothesis.

No material realization, zeta-zero spectrum, critical-line selection, or RH
statement follows.  A surviving mechanism must exhibit and independently
justify either (i) a physical zero-energy momentum manifold, (ii) external
drive/static support with its energy and momentum bookkeeping exposed, or
(iii) a different interaction whose field energy mismatch pays the reservoir
energy.  Treating an infinitely heavy background as free momentum disposal
would conceal, rather than derive, the required physical law.

## Updated result and remaining obstruction

**Result:** L12 excludes homogeneous local cubic factor scattering.  L13
excludes its most direct autonomous repair: a unique-ground-state momentum
reservoir or finite-mass recoiling boundary cannot support the full exact
factor network without a mass diverging quadratically with scale cutoff.

**Not established:** the conditional higher-wave resonances found by the
manager, a driven/degenerate reservoir, or a non-log local dispersion are not
excluded.  No zeta or critical-line observable has emerged.

**RESUME HERE:** investigate only physically derived zero-energy momentum
manifolds or interactions with a nonzero field-energy budget.  For any
candidate, derive stability, state preparation, and total energy/momentum
before evaluating arithmetic channels; compare with power-law and random
reservoir dispersions and reject any coefficient profile selected from
factor labels.

## L14. Constructive escape: a co-propagating chiral mediator restores local factor resonances

L13 showed that an already energy-balanced factor channel cannot hand its
momentum mismatch to a positive-energy reservoir initially in its ground
state.  The remaining allowed route is to give the field a nonzero energy
budget that pays for the emitted momentum.  There is a minimal autonomous
local realization.

### Two chiral fields and exact resonance

On a circle, let the scale field \(A\) have positive modes \(n\ge2\) and
dispersion
\[
\omega_n=\nu\log n+vn,
\tag{L63}
\]
where the log term is the conditional action-quantized spectrum of L12 and
\(vn\) is ordinary chiral propagation.  Let an auxiliary chiral field \(B\)
have positive modes \(q\ge1\) and acoustic dispersion
\[
\Omega_q=vq.
\tag{L64}
\]
The equality of the two velocities is a physical velocity-locking condition,
not an adjustable channel coefficient.  A local quartic density contains
\[
H_{\rm int}=g\int
\left(A\bar A^2\bar B+\bar A A^2 B\right)d\theta.
\tag{L65}
\]
Its Fourier selection rule for \(A_c\leftrightarrow A_a+A_b+B_q\) is
\[
c=a+b+q.
\tag{L66}
\]
Using (L66), the exact energy mismatch is
\[
\begin{aligned}
\Delta_{abqc}
&=\omega_a+\omega_b+\Omega_q-\omega_c\\
&=\nu\log(ab/c)+v(a+b+q-c)\\
&=\nu\log(ab/c).
\end{aligned}
\tag{L67}
\]
Therefore
\[
\boxed{\Delta_{abqc}=0\quad\Longleftrightarrow\quad c=ab,\qquad
q=ab-a-b.}
\tag{L68}
\]
Every composite \(c>4\) has such a channel with \(q\ge1\).  The exceptional
\(2\times2=4\) channel has \(q=0\) and is already the direct homogeneous
cubic resonance established in L12; it can be included as its own local
cubic term without a mediator zero mode.  Thus the combined local Hamiltonian
recovers the entire L11 factor network without a prescribed inhomogeneous
profile, static infinite-mass support, prime list, or zeta data.

The finite-mode Hamiltonian is autonomous and translation invariant.  It
conserves total energy, angular momentum
\[
P=\sum_n n|A_n|^2+\sum_q q|B_q|^2,
\tag{L69}
\]
and the phase charge \(Q=\sum_n|A_n|^2-\sum_q|B_q|^2\).  At fixed finite
cutoff, positive \(P\) bounds every amplitude, so the polynomial Hamiltonian
flow remains on a bounded set.  No infinite-cutoff stability statement is
made.

The common linear term is \(vP\).  In a co-moving frame it drops from the
internal Hamiltonian, so the auxiliary chiral excitations form a zero-frequency
manifold relative to that frame.  In the laboratory frame they carry both
positive energy \(vq\) and momentum \(q\); the construction is therefore the
nonzero-budget alternative allowed by L13, but its physical content depends
on a genuinely co-propagating chiral sector.  This frame observation is a
limitation, not omitted bookkeeping.

### Executed spectrum and dynamical controls

The reproducible certificate is `log_time_chiral_mediator.py`.  It was
executed locally on 1 December 2026:

    OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_chiral_mediator.py
    exit 0, wall time 6.9 s

The line-shape test fixed \(N=256\), \(\nu=v=1\), observation time
\(\tau=4N=1024\), seed 20261201, and 16 random controls.  For every locally
allowed \((a,b,q,c)\), it used
\(\operatorname{sinc}^2(\tau\Delta/2)\), then scored the brightest incoming
channel for each \(c\).  Primality was used only after the dynamics produced
the scores.

| dispersion/control | prime-dark rate | composite-bright rate | balanced accuracy |
|---|---:|---:|---:|
| matched log + common linear slope | 1.000 | 1.000 | 1.000 |
| 1% mediator-slope mismatch | 0.7500 | 0.2488 | 0.4994 |
| matched quadratic propagation | 1.000 | 0.000 | 0.5000 |
| common linear propagation, no log term | 0.000 | 1.000 | 0.5000 |
| random dispersion, 16 replicates | \(0.3906\pm0.0552\) | \(0.6813\pm0.0293\) | \(0.5360\) from means |

For the matched model, the largest prime score was 0.19277034 and every
composite score was exactly 1.  Removing the log term made every label bright;
replacing common linear propagation by a quadratic law made every composite
dark.  The arithmetic discriminator therefore requires both the independently
specified log component and velocity-locked chiral propagation.  It is not a
generic consequence of adding a bath.

The nonlinear receipt retained \(A\) modes 2 through 8 and all 13 local
quartic channels, with \(g=0.02\), integration time 80, and seeds in the
exact \((a,b,q,c)=(2,3,1,6)\) channel.  In the matched run, maximum tracked
population transfer was 0.00282995; a 10% slope-mismatch control gave
0.000533335, a factor 5.31 smaller.  For the matched run, maximum numerical
drifts were \(5.48\times10^{-10}\) in the full Hamiltonian,
\(4.22\times10^{-10}\) in \(P\), and \(7.03\times10^{-11}\) in \(Q\).
This is a finite weak-coupling demonstration, not a continuum or laboratory
measurement.

### Physical consequence and limitations

**CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (finite resonance
theorem):** ordinary local momentum conservation can coexist with the exact
logarithmic multiplication rule when a co-propagating chiral mediator carries
the mismatch.  The local selection law supplies \(q=c-a-b\); equal linear
velocities cancel its energy exactly; the remaining log phase selects
\(c=ab\).  This constructively repairs the specific locality and recoil
obstructions L12–L13 within a finite conservative effective model.

This is not evidence that nature realizes the model.  The log generator is
still the pseudodifferential conditional action spectrum of L12; exact
velocity locking is necessary and the 1% control shows strong finite-time
sensitivity; a physical chiral auxiliary sector and the quartic constitutive
interaction have not been derived from a material or fundamental gauge law.
No zeta zeros, critical-line stability, golden preference, dimensional
frequency scale, or RH result follows.  No literature novelty claim is made.

The model makes a discriminating physical prediction: if such two locked
chiral sectors are realized, composite modes exhibit a resonant decay into
two scale modes plus a momentum-carrying auxiliary quantum, while prime modes
remain dark at the same resolution.  Deliberately changing only the auxiliary
velocity destroys the separation; eliminating the log component makes primes
bright.  These are independent spectroscopy controls.

## Updated result and remaining obstruction

**Result:** L14 gives the first local, autonomous, finite conservative
mechanism in this lane that restores the complete multiplication-resonance
network after L12–L13.  It uses a nonzero laboratory-frame field-energy budget
rather than an infinitely massive momentum sink.

**Not established:** physical origin of the log generator, protected equality
of chiral velocities, infinite-mode stability, actual constitutive coupling,
zeta-zero collective modes, or a critical-line law.

**RESUME HERE:** derive the paired chiral sectors and velocity locking from an
independent local boundary/gauge system, or falsify their robustness under a
physically derived dispersive correction.  Freeze the material geometry and
dispersion before factor scoring; measure velocity mismatch, nonlinear
overlap, energy, momentum and charge, with no prime-dependent coefficients.

## L15. Velocity-lock audit: a generic local chiral boundary does not protect the L14 resonance

L14 algebraically repairs locality if two chiral sectors have exactly the
same linear velocity.  The next physical question is whether a local boundary
or gauge construction derives that equality rather than stipulating it.

### General local boundary kinematics

For a two-component chiral field \(\Psi=(A,B)^T\), the most general quadratic
translation-invariant first-derivative boundary Hamiltonian contains a
positive Hermitian velocity matrix
\[
H_{\rm edge}=\int \Psi^\dagger(-iV\partial_\theta)\Psi\,d\theta,
\qquad V=V^\dagger>0.
\tag{L70}
\]
Gauge invariance and chirality allow a generic \(V\); they do not alone force
\(V=vI\).  An exact internal \(U(2)\) symmetry would force a scalar matrix,
but the conditional log term in L14 is
\[
\nu A^\dagger\log|{-}i\partial_\theta|A,
\tag{L71}
\]
which selects \(A\) and breaks that symmetry.  Once (L71) is present, a
differential counterterm
\(\delta v(A^\dagger D A-B^\dagger D B)\) is symmetry-allowed.  Thus a
generic local chiral/gauge boundary does not technically protect the exact
velocity lock used by L14.  A separate symmetry or common-metric theorem is
still required, and it must remain compatible with the asymmetric log
generator.

For velocity difference \(\delta v\), the factor channel
\(c=ab,\ q=c-a-b\) acquires detuning
\[
\Delta_q=\delta v\,q.
\tag{L72}
\]
At L14's observation time \(\tau=4N\), keeping every factor channel above
half power requires
\[
|\delta v|\le
\frac{2x_{1/2}}{\tau q_{\max}},
\qquad
\left(\frac{\sin x_{1/2}}{x_{1/2}}\right)^2=\frac12,
\quad x_{1/2}=1.391557378\ldots .
\tag{L73}
\]
Since \(q_{\max}=N-O(\sqrt N)\) along square cutoffs, the required differential
velocity tolerance is \(O(N^{-2})\).  A common-mode velocity shift is exactly
harmless because it remains proportional to the conserved total momentum.

A local dispersive correction is more severe.  If both sectors acquire the
same quadratic term \(\beta k^2\), the factor residual is
\[
\Delta^{(2)}_{abq}=\beta(a^2+b^2+q^2-c^2).
\tag{L74}
\]
The maximum residual through cutoff \(N\) grows as approximately \(N^2\) in
the executed range, so at \(\tau=4N\) the allowed curvature scales as
approximately \(N^{-3}\).  Equal curvature in both sectors therefore does
not cancel as the common linear slope does.

### Executed boundary-matrix and dispersion controls

The reproducible certificate is `log_time_velocity_locking.py`.  It was
executed locally on 1 December 2026:

    OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_velocity_locking.py
    exit 0, wall time 14.14 s

Inputs were fixed at \(N=64,128,256,512\), \(\tau=4N\), seed 20261201,
and 32 random velocity-matrix controls per perturbation scale.  Exact
half-power tolerances were:

| \(N\) | \(q_{\max}\) | max \(|\delta v|\), all factors bright | max \(|\beta|\), all factors bright |
|---:|---:|---:|---:|
| 64 | 48 | \(2.2649\times10^{-4}\) | \(5.0145\times10^{-6}\) |
| 128 | 104 | \(5.2267\times10^{-5}\) | \(6.4405\times10^{-7}\) |
| 256 | 224 | \(1.2133\times10^{-5}\) | \(8.1687\times10^{-8}\) |
| 512 | 464 | \(2.9288\times10^{-6}\) | \(1.0288\times10^{-8}\) |

Log-log fits over these cutoffs gave exponents \(-2.093\) for velocity
tolerance and \(-2.977\) for curvature tolerance.  These are finite-range
diagnostics consistent with the analytic scaling, not asymptotic estimates.

A common-mode shift of 0.1 left perfect classification at every cutoff.  At
ten times the half-power slope tolerance, balanced accuracy was 0.5743,
0.6509, 0.5986, and 0.5862 for increasing \(N\).  At the nominal factor
half-power tolerance every composite remained bright, but balanced accuracy
was only 0.92--0.95 because new near-resonant prime channels appeared.  Thus
(L73) is necessary for factor visibility but not sufficient for full
prime/composite separation.

For the random local-boundary control, use
\(V=I+\sigma M\) with a real symmetric Gaussian \(M\); the eigenvelocity
splitting, not an independently randomized resonance edge, was passed to the
same local channel calculation.  At \(N=256\):

| \(\sigma\) | mean velocity split | mean balanced accuracy |
|---:|---:|---:|
| \(10^{-6}\) | \(1.94\times10^{-6}\) | 1.000 |
| \(10^{-5}\) | \(1.85\times10^{-5}\) | \(0.884\pm0.059\) |
| \(10^{-4}\) | \(1.60\times10^{-4}\) | \(0.608\pm0.085\) |

The scalar-matrix control and the random symmetry-breaking controls separate
the issue cleanly: common propagation is harmless, while an otherwise
ordinary differential boundary velocity rapidly erases the arithmetic
discriminator.

### Physical consequence and scope

**CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (robustness audit):**
L14's resonance theorem is exact, but its velocity equality is not derived by
generic local gauge/chiral boundary kinematics.  The log term breaks the
internal symmetry that would automatically enforce \(V=vI\), and the
required unprotected equality sharpens as \(N^{-2}\); quadratic dispersion
must be controlled at approximately \(N^{-3}\).  This decisively falsifies
the claim that ordinary chirality or gauge invariance alone makes the L14
mechanism robust.

It does not exclude a specific boundary with an additional exact symmetry,
topological constraint, or common geometric light cone that protects both
linear slopes despite the asymmetric log sector.  Nor does it invalidate
the finite algebraic L14 theorem.  No material realization, zeta-zero mode,
critical-line law, or RH result follows.

## Updated result and remaining obstruction

**Result:** the local chiral mediator remains an exact finite candidate, but
generic physical boundary perturbations destroy its discriminator unless a
new protection mechanism enforces velocity equality and suppresses curvature
with cutoff-dependent precision.

**Not established:** no such compatible symmetry or local gauge derivation
has been found.  The manager's independent transverse-log-kernel route is
separate and unaffected.

**RESUME HERE:** seek an explicit local boundary action whose symmetry forces
the two characteristic velocities equal while allowing the log operator only
in the scale sector.  Derive radiative/constitutive corrections and curvature
before factor scoring.  If no compatible symmetry exists, retire L14 as a
fine-tuned effective construction rather than a candidate fundamental law.

## L16. Internal-symmetry no-go for protecting the L14 velocity lock

L15 left one precise escape route: an exact symmetry might force the two
chiral velocities to agree while still allowing the logarithmic operator to
act only in the scale sector.  For an ordinary momentum-independent linear
internal symmetry, these two requirements are incompatible.

### Exact commutant obstruction

Let the two chiral sectors span a complex internal space
\(\mathcal H_{AB}\cong\mathbb C^2\), and let a group \(G\) act by unitaries
\(U_g\) which do not depend on momentum.  Its Hermitian commutant is
\[
\mathcal C_G=\{X=X^\dagger:[X,U_g]=0\text{ for every }g\in G\}.
\tag{L75}
\]
Every symmetry-allowed first-derivative velocity matrix belongs to
\(\mathcal C_G\).  Thus symmetry protects a common velocity against every
allowed quadratic counterterm precisely when
\[
\mathcal C_G=\mathbb R I.
\tag{L76}
\]
This is the finite-dimensional Schur condition; positivity of the unperturbed
velocity matrix does not remove sufficiently small Hermitian counterterms.

The L14 logarithmic term is sector selective:
\[
H_{\log}=\nu\,\Psi^\dagger P_A\log|D|\Psi,
\qquad P_A=\begin{pmatrix}1&0\\0&0\end{pmatrix}.
\tag{L77}
\]
Because \(\log|D|\) is a scalar in the internal space and the symmetry is
momentum independent, (L77) is symmetry allowed only if
\(P_A\in\mathcal C_G\).  But \(P_A\) is Hermitian and non-scalar.  The very
same commutant then allows the differential velocity counterterm
\[
\delta H=\delta v\,\Psi^\dagger P_A D\Psi,
\tag{L78}
\]
which splits the two characteristic velocities.  Consequently
\[
\boxed{
P_A\log|D|\text{ symmetry allowed}
\quad\Longrightarrow\quad
\mathcal C_G\ne\mathbb RI
\quad\Longrightarrow\quad
V=vI\text{ is not symmetry protected}.}
\tag{L79}
\]
Conversely, an irreducible internal symmetry with scalar commutant protects
the common velocity but forbids the sector-selective logarithmic term.  This
is an exact incompatibility, not a numerical failure to find a group.

### Executed representative actions and radiative-counterterm controls

The reproducible certificate is `log_time_symmetry_protection.py`.  It was
executed locally on 2 December 2026:

    OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_symmetry_protection.py
    exit 0

The script constructs the real Hermitian commutant in the Pauli basis for
four representative actions.  It then draws 10,000 Gaussian
symmetry-allowed velocity counterterms per action, with fixed seed 20261202
and coefficient scale \(10^{-4}\), and compares their eigenvelocity splitting
with the L15 \(N=256\) lock tolerance
\(1.2133417430\times10^{-5}\).  The random control illustrates typical size;
the no-go (L79) does not depend on it.

| internal action | \(\dim_\mathbb R\mathcal C_G\) | \(P_A\log|D|\) allowed | all allowed velocities scalar | mean split | fraction within L15 tolerance |
|---|---:|:---:|:---:|---:|---:|
| common phase only | 4 | yes | no | \(3.19483\times10^{-4}\) | 0.0000 |
| sector \(U(1)\times U(1)\) | 2 | yes | no | \(1.60320\times10^{-4}\) | 0.0495 |
| exchange \(\mathbb Z_2\) | 2 | no | no | \(1.56829\times10^{-4}\) | 0.0485 |
| irreducible \(SU(2)\) | 1 | no | yes | 0 | 1.0000 |

The controls expose both sides of (L79).  Sector symmetry preserves the
projector but also permits differential propagation.  Irreducible mixing
eliminates every differential velocity counterterm but necessarily mixes
away the projector.  Exchange symmetry forbids the desired logarithmic term
without making the full commutant scalar, so it solves neither requirement.

### Physical consequence and scope

**CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (symmetry-class
no-go):** no ordinary momentum-independent linear internal symmetry can both
protect the equal chiral velocities required by L14 and allow the logarithmic
operator to select only the \(A\) sector.  Hence the “add an internal
symmetry” escape left by L15 is decisively falsified within this standard
class.  A symmetry-compatible radiative or constitutive correction already
contains (L78), and L15 quantified how its unprotected effect sharpens as
\(N^{-2}\).

The scope is important.  This argument does not exclude a spacetime or
topological constraint, a common dynamical metric, a momentum-dependent or
nonlocal transformation intertwining internal and scale spaces, or an
emergent low-energy equality with an independently derived Ward identity.
Those mechanisms are not ordinary internal symmetries and must be tested on
their own dynamics.  Spontaneous breaking does not by itself protect the
equality; it generally permits the same counterterm in the broken phase.

No laboratory system, zeta-zero spectrum, critical-line law, golden mode, or
RH result follows.  The exact finite L14 resonance theorem remains valid, but
under standard internal-symmetry protection it is a fine-tuned effective
construction rather than a candidate fundamental law.

## Updated result and remaining obstruction

**Result:** the only conventional internal symmetry strong enough to protect
all velocity counterterms also forbids the asymmetric logarithmic sector.
The obstruction follows from one shared commutant and is independent of the
representative random controls.

**Not established:** whether a spacetime/topological/common-metric mechanism
can protect the linear light cone while permitting a scale-selective
pseudodifferential operator, or whether any such mechanism has an independent
physical realization.

**RESUME HERE:** pursue L14 only if an explicit spacetime, topological, or
common-metric action yields a Ward identity protecting the common linear
velocity while deriving the asymmetric log operator.  Otherwise retain L14
solely as a fine-tuned effective resonance and move to an independently
generated physical mechanism.

## L17. Standard topological and common-light-cone protections do not rescue L14

L16 excluded ordinary internal symmetry as the protection mechanism for the
equal chiral velocities in L14.  The two remaining conventional candidates
were topology and a common spacetime light cone.  Each has a sharp conflict
with the required dynamics.

### Abelian topological edge: the invariant data do not contain the velocity matrix

The general quadratic action for two Abelian chiral edge fields is
\[
S_{\rm edge}=\frac1{4\pi}\int dt\,dx\,
\left(K_{IJ}\partial_t\phi_I\partial_x\phi_J
-V_{IJ}\partial_x\phi_I\partial_x\phi_J\right),
\tag{L80}
\]
where the integral matrix \(K\) and charge vector \(t\) specify the
topological data, while \(V=V^T>0\) is a constitutive edge matrix.  For a
co-propagating pair take \(K=I_2\).  The quantized Hall coefficient and net
chirality are
\[
\sigma_H\ \propto\ t^TK^{-1}t,
\qquad c_-=\operatorname{signature}K,
\tag{L81}
\]
but the propagation velocities are the eigenvalues of \(K^{-1}V=V\).
Keeping \(K\) and \(t\) fixed therefore leaves every positive symmetric
\(V\) topologically allowed.  In particular, topology permits both a
differential diagonal velocity and off-diagonal mixing.  It fixes the number
and chirality of edge modes, not their equal speeds.

Adding a sector-selective spatial kernel to one edge does not change \(K\) or
\(t\), so it cannot convert (L81) into a constraint on \(V\).  This is an
exact obstruction within the standard Abelian edge theory, independent of
how the logarithmic kernel is generated.

### Common Lorentzian light cone: an additive logarithm is not a mass shell

An exact common metric can protect a universal right-moving massless cone
when the on-shell energy obeys boost homogeneity.  A boost rescales a
right-moving null momentum by a positive factor \(\lambda\), so invariance of
the dispersion graph requires
\[
E(\lambda k)=\lambda E(k),\qquad k>0.
\tag{L82}
\]
The continuous solutions are homogeneous of degree one; in one branch this
gives \(E(k)=v k\).  The L14 form
\[
E_A(k)=v k+\nu\log(k/\mu)
\tag{L83}
\]
has scaling defect
\[
E_A(\lambda k)-\lambda E_A(k)
=\nu\left[(1-\lambda)\log(k/\mu)+\log\lambda\right].
\tag{L84}
\]
Even an arbitrary momentum-independent energy offset cannot remove the
\((1-\lambda)\log k\) term.  Thus exact Lorentz/common-null-cone symmetry
protects the linear dispersion only by forbidding the additive logarithmic
mass shell.  If a preferred frame or nonlocal spatial constitutive law is
introduced to allow (L83), that boost protection is broken and a
sector-dependent linear counterterm is again symmetry allowed, as in L16.

This does not prove that every possible dynamical-metric or topological model
fails.  It excludes the two standard realizations: Abelian \(K\)-matrix edge
topology and exact Lorentzian common-cone protection.  A remaining proposal
would need an explicit nonstandard Ward identity which permits (L83) while
forbidding the same-sector \(k\) counterterm.

### Executed fixed-topology and boost controls

The reproducible certificate is `log_time_topological_metric_no_go.py`.  It
was executed locally on 2 December 2026:

    OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_topological_metric_no_go.py
    exit 0

The topology control fixed \(K=I_2\), \(t=(1,1)\), hence
\(t^TK^{-1}t=2\) and \(\operatorname{signature}K=2\), throughout 10,000
positive velocity-matrix perturbations.  The Gaussian constitutive scale
\(10^{-4}\) is an illustrative control matched to L15, not a fitted physical
constant.  Mean eigenvelocity splitting was
\(2.5017592\times10^{-4}\), with standard deviation
\(1.3013866\times10^{-4}\); only 0.0013 of samples lay below the L15
\(N=256\) tolerance \(1.2133417\times10^{-5}\).  The two topological
invariants remained exactly unchanged because they do not depend on \(V\).

The metric control used dimensionless \(v=\nu=\mu=1\) solely to normalize
the exact scaling comparison, over
\(k\in[e^{-6},e^6]\).  The linear dispersion had zero numerical defect for
\(\lambda=1/2,2\).  For the additive-log dispersion, regression of (L84)
against \(\log k\) returned slopes \(0.4999999999999996\) and
\(-0.9999999999999998\), respectively, matching the exact
\(1-\lambda\).  After removing the best constant offset, RMS defects were
1.7363755 and 3.4727511.  The numerical controls illustrate the two exact
statements; neither no-go depends on sampling or regression.

### Falsifiable physical consequence and limitations

For an Abelian topological edge realization, a topology-preserving boundary
or electrostatic perturbation should change differential time of flight while
the quantized Hall response and net chiral mode count remain fixed.  Observed
velocity equality persisting under all such perturbations would require an
additional non-topological symmetry.  Conversely, a system with an exact
Lorentzian common light cone cannot show (L83): measuring additive
\(\log k\) dispersion would diagnose a preferred frame or broken boost
symmetry, after which the common-cone speed lock needs a separate protection
mechanism.

No laboratory edge, material, radiative loop calculation, zeta-zero mode,
critical-line law, golden mode, or RH result is supplied.  Non-Abelian or
nonlocal topological constraints and a specifically derived mixed
spacetime/internal Ward identity are outside the theorem.  They cannot be
invoked as protection without an explicit action and counterterm audit.

## Updated result and remaining obstruction

**CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (standard-protection
no-go):** L14's equal velocities are protected by neither conventional
internal symmetry (L16), standard Abelian edge topology, nor an exact common
Lorentzian light cone compatible with the asymmetric additive log term.

**Result:** within these standard physical protection classes, L14 must be
retained only as an exact fine-tuned effective resonance and retired as a
candidate fundamental law.  Its algebraic factor-channel theorem is not
discarded.

**RESUME HERE:** do not run further L14 parameter or log-grid sweeps.  Reopen
it only upon presentation of an explicit positive-energy action with a
nonstandard Ward identity that both permits the scale-selective log operator
and forbids differential linear propagation.  Otherwise move to an
independently generated wave mechanism with its own conserved observable.

## L18. A conservative cusp clock generates logarithmic waits and a universal rate-burst threshold

After retiring the stipulated L14 dispersion, the next question was whether
two genuinely local relativistic fields can generate logarithmic clock
behavior autonomously.  A warped nonlinear sigma model does so, but its
critical moment is geometric and not the RH half threshold.

### Positive local action and conserved observables

Let \(\phi\) be a radial field and \(\theta\) a periodic clock field with
target-space metric
\[
ds_{\rm target}^2=d\phi^2+F(\phi)^2d\theta^2,
\qquad F(0)=1,\quad F(\phi)\downarrow0\text{ as }\phi\to+\infty.
\tag{L85}
\]
The local Lorentzian action is
\[
S=\frac12\int dt\,dx\,
\left[(\partial_t\phi)^2-(\partial_x\phi)^2
+F(\phi)^2\big((\partial_t\theta)^2-(\partial_x\theta)^2\big)\right].
\tag{L86}
\]
It has positive energy density
\[
\mathcal E=\frac12\left[\phi_t^2+\phi_x^2
+F^2(\theta_t^2+\theta_x^2)\right],
\tag{L87}
\]
conserved stress-energy, unit characteristic speed, and the shift current
\(j^\mu=F^2\partial^\mu\theta\).  No forcing, logarithmic Hamiltonian, prime
label, or prescribed frequency appears.

The homogeneous sector is an exact autonomous solution sector.  Start at
\(\phi=0\) with fixed field-space speed \(a>0\) and direction
\(\alpha\in(-\pi/2,\pi/2)\):
\[
\dot\phi(0)=a\cos\alpha,
\qquad \dot\theta(0)=a\sin\alpha.
\tag{L88}
\]
Every member of this microcanonical directional ensemble has energy
\(a^2/2\).  The conserved clock charge and radial energy equation are
\[
J=F^2\dot\theta=a\sin\alpha,
\qquad
\dot\phi^2+\frac{J^2}{F^2}=a^2.
\tag{L89}
\]

For every nonradial trajectory, the shrinking clock circle produces a
centrifugal turn at \(F(\phi_*)=|\sin\alpha|\).  At that turn,
\[
\boxed{\max_t|\dot\theta|
=\frac{|J|}{F(\phi_*)^2}
=\frac{a}{|\sin\alpha|}.}
\tag{L90}
\]
This result is independent of the detailed throat profile \(F\).  Large
coordinate clock rates cost finite energy because the physical kinetic term
is \(F^2\dot\theta^2/2\); a rate burst is not an energy divergence.

### Exact ensemble tail and moment threshold

For a uniform initial direction \(\alpha\), write
\(R=\max|\dot\theta|\).  Equation (L90) gives, for \(r\ge a\),
\[
\Pr(R>r)=\frac2\pi\arcsin\frac ar
=\frac{2a}{\pi r}+O(r^{-3}).
\tag{L91}
\]
Hence
\[
\mathbb E[R^p]
=\frac{a^p}{\sqrt\pi}
\frac{\Gamma((1-p)/2)}{\Gamma(1-p/2)}
\quad(0\le p<1),
\qquad
\mathbb E[R^p]=\infty\quad(p\ge1).
\tag{L92}
\]
At \(p=1\) the divergence is logarithmic; above it the cutoff divergence is
algebraic.  The critical moment \(p=1\) is a consequence of one conserved
angular charge and one uniformly sampled direction.  It is not
\(\sigma=1/2\), not a prime-energy transition, and not evidence for RH.

### Exponential, power-law, random and flat controls

For the constant-negative-curvature cusp
\(F(\phi)=e^{-\kappa\phi}\), the turning distance and time are
\[
\phi_* =\kappa^{-1}\log\frac1{|\sin\alpha|},
\qquad
t_* =\frac1{a\kappa}\operatorname{arcosh}
\frac1{|\sin\alpha|}.
\tag{L93}
\]
Thus the independently conserved geometry produces a logarithmic waiting
time.  It does not produce logarithmic energy levels.

For the power throat \(F=(1+\phi)^{-q}\), both turning distance and time grow
as \(|\sin\alpha|^{-1/q}\), while the same Pareto rate tail (L91) remains.
A bounded random modulation of \(\log F=-\phi\) retains the leading
logarithmic waiting coefficient.  The flat control \(F=1\) has no throat, no
turning burst, and \(|\dot\theta|\le a\).  Therefore the rate threshold is a
robust cusp-geodesic effect, whereas logarithmic waiting specifically
diagnoses an exponential cusp.

### Executed certificate and failed route

The reproducible certificate is `log_time_relational_clock.py`.  It was
executed locally on 2 December 2026:

    OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_relational_clock.py
    exit 0

It used one million deterministic midpoint directions, seed 20261202 only
for six bounded random monotone-cusp controls, and no fitted values.  At
thresholds \(r=10,100,1000,10000\), the measured products
\(r\Pr(R>r)\) were 0.63769, 0.63660, 0.63700, and 0.64000, converging to
\(2/\pi=0.63661977\ldots\).  The cutoff \(p=1\) moment grew with slope
0.6366197723745701 against \(\log(1/\epsilon)\), compared with exact
\(2/\pi\).  The \(p=1.5\) log-log slope was 0.50052288, compared with 0.5.
Midpoint convergence becomes deliberately slow near \(p=1\), as the exact
heavy tail predicts.

For \(F=e^{-\phi}\), the numerical turning time agreed with
\(\operatorname{arcosh}(1/|\sin\alpha|)\) to
\(5.12\times10^{-13}\), and its fitted logarithmic slope was
1.00000000003.  Power throats \(q=1,2,3\) produced fitted time exponents
1.0000030, 0.5006660, and 0.3371427, approaching the predicted
\(1,1/2,1/3\).  Six random monotone exponential throats gave log-waiting
slopes from 0.97666 to 1.01327.  The flat target remained bounded at rate 1.

The first implementation directly integrated the singular truncated
\(p=1.5\) moment down to \(\epsilon=10^{-7}\); adaptive quadrature warned of
apparent divergence and returned invalid values.  The executed certificate
replaced it with the explicit logarithmic coordinate
\(\alpha=\epsilon e^u\), which regularizes the cutoff integral and recovered
the exact exponent.  The failed route is retained here to distinguish a
numerical singularity from the proved cutoff law.

### Falsifiable physical prediction and limitations

If a physical two-field system realizes (L86) with a monotone shrinking
clock circle, prepare equal-energy homogeneous trajectories with uniformly
random field-space direction.  Measure the largest phase rate and turning
time.  The former must have the profile-independent survival law (L91); an
exponential cusp additionally gives the logarithmic wait (L93), while a
power throat changes that wait to a power without changing the rate tail.
The simultaneous rate and time measurements discriminate geometry from a
generic fitted log clock.

This is a classical homogeneous-sector prediction.  No material realization,
spatial stability analysis, quantization, finite-temperature invariant
ensemble, damping model, laboratory result, zeta spectrum, golden selection,
or RH implication is established.  Uniform direction is a stated
microcanonical preparation, not a derived cosmological or thermal measure;
changing its density near the radial direction changes the moment threshold.

## Updated result and remaining obstruction

**CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (relational-clock
theorem):** a positive local two-field theory can autonomously generate
logarithmic waiting and unbounded finite-energy clock-rate bursts.  The exact
burst threshold is generic cusp geometry and therefore fails as an
arithmetic discriminator by itself.

**Result:** this supplies a conservative physical origin for a logarithmic
relational time without stipulating a log spectrum, while simultaneously
showing that its critical moment is preparation-dependent and non-prime.

**RESUME HERE:** test spatial perturbations of the cusp-clock homogeneous
sector and derive whether the Pareto burst law survives finite wavelength,
positive energy transport and weak damping.  Do not compare with zeta modes
unless an independently generated discrete spectral observable first
appears.

## L19. Negative curvature makes the logarithmic cusp clock spatially unstable

L18 established the homogeneous cusp-clock burst law.  The required next
test was whether that law survives finite wavelength in the full local field
theory.  Its exponential cusp has a covariant long-wave instability whose
rate is fixed by the same curvature and background speed that fix the
logarithmic waiting coefficient.

### Exact Jacobi spectrum of the wave map

Let \(X_0(t)\) be a homogeneous target-space geodesic of speed
\(|\dot X_0|=a\).  Linearizing the wave-map equation from (L86) gives the
covariant Jacobi wave equation
\[
D_t^2\eta-D_x^2\eta+R(\eta,\dot X_0)\dot X_0=0.
\tag{L94}
\]
For a normal perturbation on a two-dimensional target of Gaussian curvature
\(K\), a Fourier mode \(\eta\propto e^{ikx-i\omega t}\) therefore obeys
\[
\boxed{\omega^2=k^2+Ka^2.}
\tag{L95}
\]
Tangential perturbations obey the ordinary massless wave equation.  For the
hyperbolic cusp \(F=e^{-\kappa\phi}\), \(K=-\kappa^2\), so
\[
\gamma(k)=\sqrt{\kappa^2a^2-k^2},
\qquad |k|<\kappa a,
\tag{L96}
\]
is an exact exponential growth rate.  Modes above the threshold oscillate.
Flat targets have \(\omega^2=k^2\), while positive curvature adds a stable
gap.  The instability does not contradict positive total energy: it is the
geodesic divergence of a time-dependent background, with energy transferred
between background and perturbation.

On a periodic interval of length \(L\), every nonzero spatial mode is stable
only when \(2\pi/L\ge\kappa a\).  An extended system necessarily admits an
unstable band.  For the power throat \(F=(1+\phi)^{-q}\),
\(K=-q(q+1)/(1+\phi)^2\); along the radial background \(\phi=at\), the
zero-mode Jacobi solutions scale as \((1+at)^{q+1}\) and
\((1+at)^{-q}\).  Thus a power throat changes exponential growth to
algebraic growth, paralleling the waiting-time control in L18.

### Direct nonlinear equations and executed controls

For \(F=e^{-\phi}\), the full equations used in the nonlinear check are
\[
\begin{aligned}
\phi_{tt}-\phi_{xx}&=-e^{-2\phi}(\theta_t^2-\theta_x^2),\\
\theta_{tt}-\theta_{xx}&=2(\phi_t\theta_t-\phi_x\theta_x).
\end{aligned}
\tag{L97}
\]
The radial solution \(\phi=at,\theta=0\) is exact.  Its physical normal
coordinate is \(\eta=e^{-\phi}\delta\theta\), and (L97) reduces at linear
order to \(\eta_{tt}-\eta_{xx}-a^2\eta=0\), agreeing with (L95).

The reproducible certificate is `log_time_cusp_spatial_stability.py`.  It was
executed locally on 2 December 2026:

    OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_cusp_spatial_stability.py
    exit 0

It evolved the full nonlinear periodic system using 128 Fourier grid points,
\(L=4\pi\), \(a=1\), initial physical normal amplitude \(10^{-6}\), and
adaptive DOP853 integration through \(t=6\).  These dimensionless values
normalize the test and were not fitted.

The \(k=1/2\) hyperbolic mode grew at measured rate
0.8660254452, against exact \(\sqrt{3}/2=0.8660254038\), a relative error
\(4.79\times10^{-8}\).  Its physical amplitude increased from
\(10^{-6}\) to \(1.8057610\times10^{-4}\).  The hyperbolic \(k=3/2\)
control remained oscillatory at predicted frequency \(\sqrt{5}/2\); its
maximum amplitude error was \(4.84\times10^{-13}\), or
\(4.83\times10^{-7}\) relative to the initial perturbation.

Flat-target controls at \(k=1/2,3/2\) remained ordinary waves at frequencies
1/2 and 3/2.  Their maximum relative amplitude errors were
\(1.40\times10^{-10}\) and \(6.61\times10^{-6}\).  Across all four nonlinear
runs, maximum relative total-energy drift was
\(1.68\times10^{-11}\); the largest shift-charge residual divided by
\(L\delta\) was \(6.80\times10^{-14}\).  Positive-curvature, flat and
negative-curvature Jacobi spectra were also evaluated directly from (L95).
No damping or randomized forcing was added.

### Consequence for the L18 Pareto tail

For a rare homogeneous trajectory with \(|\alpha|\ll1\), L18 gives
\[
t_*\sim\frac1{\kappa a}\log\frac2{|\alpha|},
\qquad R_{\max}\sim\frac a{|\alpha|}.
\tag{L98}
\]
A long-wave spatial normal perturbation of initial size \(\delta\) grows to
approximately \(\delta e^{\kappa a t_*}\sim2\delta/|\alpha|\) before the
nominal burst.  Remaining in the homogeneous regime therefore requires
\(|\alpha|\gg\delta\), giving the physical cutoff
\[
R_{\max}\ll \frac a\delta.
\tag{L99}
\]
For a finite nonzero mode, replace \(\kappa a\) in the growth exponent by
\(\gamma(k)\), producing a corresponding weaker power of \(1/\delta\).
Thus the infinite Pareto tail is an ideal homogeneous/preparation limit; an
extended field with finite spatial noise truncates it.

The model makes a joint parameter-free consistency prediction after
independently measuring \(a\) and \(\kappa\): the log-wait slope is
\((\kappa a)^{-1}\), the instability cutoff is \(k_c=\kappa a\), and their
product is one in the dimensionless unit-speed coordinates.  Restoring wave
speed \(c\) gives \(c k_c\) times the log-wait slope equal to one.  This
links two independently measurable observables without prime or zeta input.

### Scope and physical status

**CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (spatial-stability
falsification):** the homogeneous logarithmic cusp clock is not robust in an
extended negative-curvature field.  Long wavelengths grow at the exact rate
(L96), and finite spatial preparation cuts off the burst distribution.

This does not invalidate the homogeneous geodesic theorem, the exact
finite-energy burst law before its cutoff, or short systems with no nonzero
mode below \(k_c\).  It also does not include damping, nonlinear saturation,
quantization, a thermal measure, laboratory realization, or rigorous
late-time control once perturbations become order one.  No discrete
arithmetic spectrum, golden selection, zeta mode, critical-line law, or RH
result follows.

## Updated result and remaining obstruction

**Result:** the same exponential cusp that creates logarithmic relational
waiting necessarily creates a negative-curvature long-wave instability.
This supplies a falsifiable spatial signature but removes the unbounded L18
tail from any finitely prepared extended realization.

**RESUME HERE:** determine nonlinear saturation and outgoing stress-energy
after a long mode reaches order one, using energy-matched flat and
positive-curvature controls.  Do not interpret the pre-saturation rate tail
as a stationary critical law.

## L20. Nonlinear cusp instability is coherent or radiative, not a stationary clock spectrum

L19 proved the finite-wavelength instability of the homogeneous cusp clock.
This run followed that instability beyond unit amplitude and audited where
the conserved stress-energy goes.  A standing mode makes a large reversible
excursion; a localized perturbation becomes an outgoing pulse.  Neither
produces a stationary discrete clock hierarchy.

### Regular constant-curvature coordinates

The exponential-cusp target in L18 is the hyperbolic plane.  By a target
isometry, the same constant-curvature dynamics can be written without the
cusp coordinate singularity as
\[
ds^2=dy^2+F(y)^2d\vartheta^2,
\qquad
F(y)=\begin{cases}
\cosh y,&K=-1,\\
1,&K=0,\\
\cos y,&K=+1.
\end{cases}
\tag{L100}
\]
The common background \(y=0,\vartheta=at\) is a target geodesic.  The full
field equations are
\[
\begin{aligned}
y_{tt}-y_{xx}&=FF'(\vartheta_t^2-\vartheta_x^2),\\
\partial_t(F^2\vartheta_t)&-\partial_x(F^2\vartheta_x)=0,
\end{aligned}
\tag{L101}
\]
with positive density and flux
\[
\mathcal E=\frac12\left[y_t^2+y_x^2
+F^2(\vartheta_t^2+\vartheta_x^2)\right],
\qquad
\mathcal S=-y_ty_x-F^2\vartheta_t\vartheta_x.
\tag{L102}
\]
The normal linearization of (L101) is exactly the L19 dispersion
\(\omega^2=k^2+Ka^2\).

### Standing-mode nonlinear excursion

The reproducible certificate is `log_time_cusp_nonlinear_saturation.py`.
It was executed locally on 2 December 2026:

    OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_cusp_nonlinear_saturation.py
    exit 0

The periodic runs used \(L=4\pi\), \(a=1\), a \(k=1/2\) normal mode of
initial amplitude 0.01, and no forcing or damping.  Hyperbolic resolutions
128 and 256 were evolved through \(t=24\); flat and spherical targets used
the identical profile and background speed.

The early hyperbolic growth rate was 0.8656927254, within
\(3.84\times10^{-4}\) relative of the exact
\(\sqrt{3}/2=0.8660254038\).  Nonlinearity did not form a steady saturated
state.  Instead the normal RMS displacement reached 2.324318799 at
\(t=8.35\), while as much as 76.9801% of total energy was in gradients and
the clock-kinetic fraction fell to 15.4342%.  By \(t=24\), the displacement
had returned to \(1.91269\times10^{-4}\), the clock-kinetic fraction was
0.9999999861, and the gradient fraction was
\(4.88\times10^{-9}\).

The motion remained highly coherent: the fundamental spatial mode fraction
never fell below 0.987295.  Thus the large excursion was not a broadband
cascade or a discrete collection of new internal frequencies.  The flat and
positive-curvature controls never amplified beyond their initial amplitude.
The two hyperbolic resolutions agreed in peak displacement to
\(1.62\times10^{-12}\) and peak gradient fraction to
\(6.16\times10^{-13}\).  Relative energy drift was
\(2.69\times10^{-13}\) at 256 points; relative shift-charge drift was
\(2.05\times10^{-13}\).

### Localized-packet flux audit

A second control used a zero-mean Mexican-hat normal packet of width 3 on a
periodic interval of length 40, with detectors at \(x=\pm10\), 256 points,
and final time 18 before boundary wraparound.  Initial total energies for
hyperbolic, flat and spherical targets were 20.00025479, 20.00005539 and
19.99985599, respectively; all total energies are positive and differ from
the common background only at the \(10^{-5}\) relative level.

The hyperbolic packet reached normal coordinate 3.40746 while propagating
outward.  By \(t=18\), detector flux accounted for 0.993513 of its initial
core excess energy, leaving core excess \(1.80\times10^{-6}\).  The local
continuity check
\[
\Delta E_{|x|<10}+\int_0^{18}
\big(\mathcal S(10,t)-\mathcal S(-10,t)\big)dt=0
\tag{L103}
\]
closed to \(7.44\times10^{-9}\) of initial total energy; total-energy drift
was \(8.02\times10^{-11}\).  The flat packet also radiated outward, but its
normal coordinate never exceeded 0.01.  The spherical control remained
bounded as well.  Therefore negative curvature amplifies target-space
excursion, while local conservation transports the finite perturbation
energy away rather than trapping it as a clock oscillator.

### Failed diagnostic and correction

The first growth fit selected every time at which amplitude was below 0.04.
Because the nonlinear hyperbolic excursion later returned through that
amplitude, the fit mixed growth and decay and falsely returned 0.0149 instead
of 0.866.  Restricting the fit to the independently chosen early interval
\(0.2\le t\le2.5\) recovered the predicted rate.  The first run also stopped
at \(t=16\), before the near-return was quantitatively clear; extending to
\(t=24\) established the reversible standing-mode result.  Both failed
diagnostics are recorded rather than discarded.

### Physical prediction and limitations

In a realized negative-curvature two-field medium, a prepared standing mode
below \(k_c\) should show a large reversible transfer between clock kinetic
and gradient energy, whereas a localized perturbation should generate an
amplified target-space pulse whose stress-energy exits at the characteristic
wave speed.  Flat and positive-curvature media at the same background speed
should show neither amplification.  Simultaneous field displacement,
gradient energy and detector flux distinguish the effect from damping or a
stationary resonator.

**CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (nonlinear fate):**
within the undamped classical constant-curvature sigma model, the L19
instability does not settle into a stationary critical clock distribution or
generate a discrete spectrum.  Symmetric standing preparation is coherent
and nearly reversible; localized preparation is radiative.

The calculation is finite-domain and finite-time.  It does not prove exact
recurrence, asymptotic scattering, nonlinear stability for arbitrary data,
or robustness under damping, disorder, quantization or thermal preparation.
The spherical localized excess energy is signed relative to the rotating
background and is not compared as a positive perturbation norm.  No material
realization, arithmetic selection, golden mode, zeta spectrum, critical-line
law, or RH result follows.

## Updated result and remaining obstruction

**Result:** the autonomous cusp clock supplies a real logarithmic waiting
mechanism and a real instability signature, but its nonlinear spatial fate
is coherent return or outgoing radiation—not a stationary spectral law.

**RESUME HERE:** retire the undamped cusp clock as a source of discrete
arithmetic modes.  Reopen only if an independently derived damping,
boundary, or quantization mechanism produces observable stationary
transitions while preserving the stress-energy and curvature predictions;
otherwise move to a different physical generator.

## L21. A reciprocal relativistic clock generates logarithmic phase, but no logarithmic spectrum

The current board asked for a local massive clock carried by a dynamically
accelerating trajectory, with the acceleration derived rather than imposed.
The minimal reciprocal model is a relativistic charged composite particle in
a static uniform field.  Its internal oscillator contributes to inertia, so
the clock cannot be treated as a prescribed spectator phase.

### Hamiltonian and exact dynamics

Let \(J\geq0\) and \(\theta\) be the action and angle of a harmonic internal
mode of rest-frame frequency \(\Omega\).  Its invariant mass is
\[
 M(J)=m+\frac{\Omega J}{c^2}.
\]
For a constant local force \(F\) in one dimension, take
\[
 H(x,p;J)=\sqrt{p^2c^2+M(J)^2c^4}-Fx.                 \tag{L104}
\]
This is time independent and contains no prime, zeta, golden, or target
frequency data.  Hamilton's equations are
\[
 \dot p=F,\qquad
 \dot x=\frac{pc^2}{\sqrt{p^2c^2+M^2c^4}},\qquad
 \dot J=0,\qquad
 \dot\theta=\frac{\Omega Mc^2}
 {\sqrt{p^2c^2+M^2c^4}}.                              \tag{L105}
\]
The last equation is exactly \(d\theta/dt=\Omega,d\tau/dt\): the internal
mode advances uniformly in the particle's proper time, while its conserved
energy changes the trajectory through \(M(J)\).

For release from rest at \(x=0\), define \(t_a=Mc/F\).  Direct integration
gives
\[
 \begin{aligned}
 p(t)&=Ft,\\
 x(t)&=\frac{Mc^2}{F}\left(\sqrt{1+(t/t_a)^2}-1\right),\\
 \tau(t)&=t_a\,\operatorname{arsinh}(t/t_a),\\
 \theta(t)-\theta(0)&=\Omega t_a\,\operatorname{arsinh}(t/t_a).
 \end{aligned}                                                     \tag{L106}
\]
The conserved total energy is
\[
 \sqrt{p^2c^2+M^2c^4}-Fx=Mc^2.                         \tag{L107}
\]
Thus logarithmic time appears without a cusp coordinate or mirror schedule:
\[
 \theta(t)=\theta(0)+\frac{\Omega Mc}{F}
 \log\frac{2Ft}{Mc}+O(t^{-2}),\qquad
 \omega_{\rm lab}(t)=\frac{\Omega}{\sqrt{1+(t/t_a)^2}}. \tag{L108}
\]
The directly measurable late-time invariant is
\[
 \lim_{t\to\infty}t\,\omega_{\rm lab}(t)=\frac{\Omega Mc}{F}.       \tag{L109}
\]

This mechanism is a continuous chirp, not a discrete spectrum: a detector at
rest sees \(q(t)\sim\cos[(\Omega Mc/F)\log t+\phi]\), whose instantaneous
frequency decreases as \(1/t\).  It does not generate the frequencies of
zeta zeros, prime logarithms, or a critical-line amplitude law.

### Force-history controls

The logarithm is tied to one transparent dynamical condition.  If at late
times \(|p(t)|\sim A t^\nu\), then
\[
 \dot\theta\sim\frac{\Omega Mc}{A t^\nu},\qquad
 \theta(t)\sim
 \begin{cases}
 C t^{1-\nu},&0<\nu<1,\\
 (\Omega Mc/A)\log t,&\nu=1,\\
 \theta_\infty-Ct^{1-\nu},&\nu>1.
 \end{cases}                                                       \tag{L110}
\]
Constant nonzero force gives \(\nu=1\), but the logarithm is not a unique
signature of that material realization: any dynamics with asymptotically
linear momentum gives the same leading clock law.  Conversely, bounded
momentum gives ordinary linear phase.  A zero-drift random telegraph force
has \(|p|\) of order \(t^{1/2}\); the executed ensemble gives a phase of
order \(\sqrt t\log t\), not \(\log t\).  Adding a nonzero force bias restores
the logarithm.  These controls separate relativistic redshift from an
arithmetic mode-selection claim.

### Executed certificate

The reproducible certificate is `log_time_relativistic_proper_clock.py`.  It
was executed locally on 2 December 2026:

    OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_relativistic_proper_clock.py
    exit 0

In units \(c=m=\Omega=F=1\), DOP853 integrations through \(t=10^4\) used
three independently fixed internal actions \(J=0,0.25,1\).  The maximum
errors against (L106) were respectively: momentum
\(1.82\times10^{-12}\) in every run; position
\(2.73,5.46,3.64\times10^{-12}\); and phase
\(1.28,1.54,2.21\times10^{-11}\).  Maximum relative conserved-energy drifts
were \(3.64,4.37,2.73\times10^{-12}\).  On \(t>100t_a\), the largest
residual from the leading logarithm was
\(2.49,3.12,4.98\times10^{-5}\), and the largest relative error in (L109)
was \(4.99\times10^{-5}\).

Power-law controls with \(p=t^\nu\) at \(t=10^6\) gave the normalized
asymptotic ratios 0.9990006 for \(\nu=1/2\), an absolute asinh/log integration
error \(1.56\times10^{-7}\) for \(\nu=1\), and tail ratio 0.9999832 for
\(\nu=3/2\).  A 256-member seeded random-telegraph ensemble through
\(2^{16}\) force cells gave final phase divided by \(\log t\) equal to
1.03353 for force \(1+\xi/2\).  For zero-mean force \(\xi=\pm1\), phase
divided by \(\sqrt t\log t\) remained between 0.735 and 0.767 over the last
six recorded horizons and ended at 0.75447.  These stochastic values are
finite-time controls, not universal constants.

### Falsifiable physical prediction and limits

Calibrate \(F\), \(M\), \(\Omega\), and the inertial laboratory time
independently.  Release the composite clock from rest in a uniform static
field and measure momentum, displacement, and internal phase together.  The
model predicts all four relations (L106), conservation (L107), and the
late-time product (L109) without fitting the phase.  Changing the stored
internal action changes both acceleration time \(t_a\) and logarithmic chirp
coefficient through the same mass shift \(\Omega J/c^2\).  An inertial
control has constant frequency; a zero-mean random-force control does not
have logarithmic phase.  Field gradients, radiation, anharmonic clock
energy, and finite apparatus duration are experimental limitations and must
be measured rather than absorbed into fitted constants.

**CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING:** a conservative,
reciprocal local Hamiltonian can generate logarithmic laboratory phase from
proper-time redshift.  The result is standard relativistic dynamics, not a
new fundamental law.  It supplies no discrete logarithmic ladder and no
independent arithmetic selection; therefore it cannot by itself support an
RH-as-physics claim.

## Updated result and remaining obstruction

**Result:** logarithmic time emerges robustly when local dynamics produces
asymptotically linear momentum.  The same derivation shows why this is only a
chirp and why zero-drift random or bounded-force controls differ.

**RESUME HERE:** test an independently confined or many-body reciprocal
system in which the proper-time chirp is converted into stationary,
observable transition lines without prescribing an acceleration history or
arithmetic labels.  Require simultaneous energy conservation and a control
showing that any line selection is not an ordinary cavity/material scale.

## L22. Confinement converts the proper-time chirp into a material sideband comb

L21 produced logarithmic laboratory phase from a dynamically accelerated
reciprocal clock, but the unbounded trajectory was nonstationary.  The board
asked whether autonomous confinement can convert that chirp into stationary
observable lines without prescribing a cusp or acceleration history.  A
positive static trap does so, but the resulting lines are ordinary
material-dependent phase-modulation sidebands, not an arithmetic spectrum.

Typographical correction to L21: the sentence after (L105) should read
\(d\theta/dt=\Omega\,d\tau/dt\).

### Autonomous confined Hamiltonian

Retain the L21 invariant mass
\(M(J)=m+\Omega J/c^2\), and add a calibrated harmonic trap:
\[
 H=\sqrt{p^2c^2+M(J)^2c^4}+U(x),\qquad
 U(x)=\frac{\kappa x^2}{2}-Fx.                         \tag{L111}
\]
For \(\kappa>0\), this autonomous Hamiltonian is bounded below and conserves
energy.  Hamilton's equations are
\[
 \dot x=\frac{pc^2}{\sqrt{p^2c^2+M^2c^4}},\qquad
 \dot p=F-\kappa x,\qquad
 \dot J=0,\qquad
 \dot\theta=\frac{\Omega Mc^2}{\sqrt{p^2c^2+M^2c^4}}. \tag{L112}
\]
Release from rest at \(x=0\).  The conserved energy is \(Mc^2\), and the
other turning point is \(x=2F/\kappa\).  At the trap centre
\(x=F/\kappa\), the maximum Lorentz factor and minimum clock rate are
\[
 \gamma_{\max}=1+\frac{F^2}{2\kappa Mc^2},\qquad
 \dot\theta_{\min}=\frac{\Omega}{\gamma_{\max}}.        \tag{L113}
\]
Thus the phase modulation is fixed by independently measurable force,
stiffness, mass and rest-frame clock frequency.

Let \(T\) be the orbital period, \(\omega_o=2\pi/T\), and
\[
 \bar\omega=\frac1T\int_0^T\dot\theta(t)\,dt
             =\Omega\frac{\Delta\tau}{T}.              \tag{L114}
\]
Writing \(\theta(t)=\bar\omega t+\delta(t)\), periodic motion makes
\(\delta\) periodic.  Therefore the measured complex clock signal has the
stationary line decomposition
\[
 e^{i\theta(t)}=\sum_{n\in\mathbb Z}c_n
 e^{i(\bar\omega+n\omega_o)t},\qquad
 c_n=\frac1T\int_0^T e^{i\delta(t)}e^{-in\omega_ot}\,dt. \tag{L115}
\]
For the harmonic trap, \(U\) is reflection-symmetric about \(F/\kappa\).
The speed, Lorentz factor and clock rate repeat after half an orbit.  Hence
\(\delta(t+T/2)=\delta(t)\), so
\[
 c_{2n+1}=0                                                   \tag{L116}
\]
exactly.  This even-sideband rule is a symmetry prediction, not a fitted
spectral pattern.  A generic asymmetric positive trap retains stationary
lines but loses (L116).

### Executed experiment and controls

The reproducible certificate is `log_time_confined_proper_clock.py`.  It was
executed locally on 2 December 2026:

    OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_confined_proper_clock.py
    exit 0

In units \(c=m=\Omega=F=1\), the reference \(\kappa=1,J=0\) orbit gave
\[
 T=7.38068454944,\quad \omega_o=0.851301158462,\quad
 \bar\omega=0.804484984274,                                  \tag{L117}
\]
with instantaneous clock rate from \(2/3\) to 1, as predicted by (L113).
The weights \(|c_n|^2\) for \(n=-2,0,2\) were respectively
0.00225205942, 0.99549662032 and 0.00221526209.  The \(n=-4,4\) weights were
\(8.81284\times10^{-6}\) and \(2.65816\times10^{-5}\); total weight through
\(|n|\le6\) was 0.999999983657.  Total odd-index weight was
\(3.88\times10^{-31}\).  Maximum relative energy drift was
\(8.88\times10^{-16}\), and position and momentum returned within
\(1.1\times10^{-15}\).  Halving the phase grid changed every reported
sideband weight by at most \(1.06\times10^{-21}\).

The same physical model with \(\kappa=0.7,1.0,1.3\) moved the line spacing
continuously from 0.67311877 through 0.85130116 to 1.00330393, and moved the
carrier from 0.74430997 through 0.80448498 to 0.84169327.  Holding
\(\kappa=1\) while changing stored action to \(J=0.25,1\) changed the
spacing to 0.78349569, 0.64852339 and the carrier to 0.83650933,
0.89034512.  This is the reciprocal mass-energy effect: the internal clock
energy changes its own trajectory.

Eight seeded asymmetric bounded controls used
\[
 U(x)=\frac{\kappa x^2}{2}+\frac{a_3x^3}{3}
      +\frac{0.05x^4}{4}-Fx,
\]
with \(\kappa\in[0.75,1.25]\) and \(a_3\in[-0.12,0.12]\).  Their carriers
ranged from 0.77411908 to 0.83198858, spacings from 0.82879072 to
1.00707515, and odd-sideband weights from \(1.34\times10^{-5}\) to
\(4.27\times10^{-4}\).  Thus stationary combs survive generic confinement,
while the even rule is specifically the harmonic reflection symmetry.  A
static clock at the tilted-trap equilibrium and an unforced clock at rest
each give the single line \(\Omega\).  The unconfined constant-force model
of L21 gives a continuous logarithmic chirp rather than a stationary comb.

### Falsifiable prediction and scope

Calibrate \(F,\kappa,M,\Omega\) independently, prepare the clock at the left
turning point, and record position, momentum and internal phase over many
orbits.  Equations (L113)--(L116) predict the redshift range, carrier,
sideband spacing and exact absence of odd sidebands for a reflection-symmetric
harmonic trap.  Add a separately measured asymmetric quartic/cubic component:
odd sidebands must appear while energy remains conserved.  This joint
mechanical-and-spectral test distinguishes proper-time modulation from an
ordinary externally programmed frequency comb.

The calculation is classical and one-dimensional.  A weak readout of the
clock is assumed; radiation, dissipation, quantum transition selection and
finite detector bandwidth are not included.  The line positions vary
smoothly with ordinary trap parameters.  No prime labels, zeta amplitudes,
golden frequency, critical-line law, or RH result is generated.

**CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING:** autonomous
confinement does convert the L21 proper-time chirp into stationary observable
sidebands, and harmonic reflection symmetry protects an even-line selection
rule.  It does not select a universal logarithmic or arithmetic spectrum.

## Updated result and remaining obstruction

**Result:** a local reciprocal clock can produce a stationary comb without
prescribed motion, but its carrier and spacing are continuously tunable
material scales.  Symmetry selects parity only, not arithmetic line values.

**RESUME HERE:** require an independently conserved many-body or topological
quantity that fixes a dimensionless ratio of carrier to spacing across
changes of \(F,\kappa,M\).  Without such protection, retire confined
proper-time combs as an RH-spectrum generator; do not tune trap parameters
to zeta or prime targets.

## L23. A conserved many-body action does not protect the confined clock ratio

L22 showed that autonomous confinement turns a proper-time chirp into a
stationary sideband comb, but its carrier and spacing move with trap
parameters.  The current handoff asked whether an independently conserved
many-body quantity can protect their dimensionless ratio.  A reciprocal
many-oscillator model gives an exact negative answer for ordinary global
\(U(1)\) action conservation.

### Reciprocal body plus internal oscillator ring

Let \(a_j\) be complex canonical oscillator amplitudes on a periodic ring of
\(N\) sites.  In physical units, \(|a_j|^2\) has action units, \(\Omega\)
and \(K\) are angular frequencies, and \(g\) has angular-frequency/action
units.  The internal energy is
\[
 H_{\rm int}=\Omega\sum_j|a_j|^2
 -K\sum_j(a_j^*a_{j+1}+a_{j+1}^*a_j)
 +\frac g2\sum_j|a_j|^4.                              \tag{L118}
\]
The global phase symmetry gives the independently conserved Noether action
\[
 Q=\sum_j|a_j|^2.                                     \tag{L119}
\]
Couple the ring reciprocally to the L22 body by allowing its entire internal
energy to contribute to invariant mass:
\[
 H_{\rm tot}=\sqrt{p^2c^2+(M_0c^2+H_{\rm int})^2}
 +\frac{\kappa x^2}{2}-Fx.                            \tag{L120}
\]
This Hamiltonian is autonomous.  With
\(M=M_0+H_{\rm int}/c^2\), its internal equation is
\[
 i\frac{da_j}{dt}=\frac{d\tau}{dt}
 \left[\Omega a_j-K(a_{j-1}+a_{j+1})+g|a_j|^2a_j\right],
 \qquad
 \frac{d\tau}{dt}=\frac{Mc^2}{\sqrt{p^2c^2+M^2c^4}}. \tag{L121}
\]
Thus the internal lattice evolves in the body's proper time, while its
conserved energy changes the body's inertia.  Both \(Q\) and
\(H_{\rm int}\) Poisson-commute with the full Hamiltonian; total energy is
also conserved.  This is not a prescribed redshift or one-way clock.

For a nonlinear Bloch mode
\[
 a_j=\sqrt{Q/N}\,e^{i(qj-\mu\tau)},\qquad q=2\pi r/N,
\]
the proper-time frequency and internal energy are
\[
 \mu=\Omega-2K\cos q+\frac{gQ}{N},\qquad
 H_{\rm int}=(\Omega-2K\cos q)Q+\frac{gQ^2}{2N}.       \tag{L122}
\]
If \(T\) and \(\Delta\tau\) are the mechanical orbit and proper-time
increments, the observed stationary comb has carrier
\(\bar\omega=\mu\Delta\tau/T\) and spacing \(\omega_o=2\pi/T\).  Therefore
\[
 \boxed{\frac{\bar\omega}{\omega_o}
 =\frac{\mu\Delta\tau}{2\pi}}.                        \tag{L123}
\]
Conservation of \(Q\) does not fix either factor on the right.  In particular,
at fixed \(Q\), total invariant mass and mechanical orbit, changing the
internal hopping \(K\) changes \(\mu\) continuously.  At fixed internal
model and mass, changing trap stiffness changes \(\Delta\tau\) continuously.
Hence ordinary many-body action conservation cannot protect the ratio.

### Executed matched controls

The reproducible certificate is `log_time_manybody_protection_test.py`.  It
was executed locally on 2 December 2026:

    OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_manybody_protection_test.py
    exit 0

The dimensionless reference used \(N=6,r=1,Q=1,\Omega=3,K=0.4,g=0.2\),
\(F=\kappa=1\), and total mass 4.  These normalize the test and were not
chosen against an arithmetic target.  It gave
\[
 H_{\rm int}=2.61666666667,\quad \mu=2.63333333333,
\]
\[
 T=13.1443162404,\quad \Delta\tau=12.3766380284,
 \quad \frac{\bar\omega}{\omega_o}=5.18714821885.      \tag{L124}
\]
Relative total-energy drift was \(4.44\times10^{-16}\).  The harmonic-trap
half-period symmetry again eliminated odd sidebands; their total numerical
weight was \(7.59\times10^{-30}\).

Holding \(Q=1\), internal parameters, force and total mass fixed while
changing \(\kappa=0.7,1.0,1.3\) moved (L123) through
6.16100740, 5.18714822 and 4.56510640.  More decisively, a mass-matched
control changed \(K=0.2,0.4,0.6\) while adding inert ballast so that
\(Q=1\) and total mass remained exactly 4.  The ratios moved through
5.58110884, 5.18714822 and 4.79318759.  The conserved many-body quantity and
the mechanical trajectory therefore remained fixed while the line ratio
changed.

At common total mass 8, changing the separately conserved charge
\(Q=0.5,1,2\) gave ratios 7.34422510, 7.39100361 and 7.48456061.  Twelve
seeded controls with \(N=4\ldots9\), independently varied positive charge,
hopping, nonlinearity and stiffness gave minimum/median/maximum ratios
4.91658768/5.67280973/6.27932505.  This is smooth material variation, not a
universal constant.

A generic seeded superposition, rather than a pure Bloch mode, was integrated
with the full reciprocal equations through laboratory time 80.  Relative
drifts were \(2.62\times10^{-14}\) for \(Q\),
\(2.78\times10^{-14}\) for \(H_{\rm int}\), and
\(2.16\times10^{-14}\) for total energy.  This control confirms that the
conservation statements are not artifacts of the pure-mode solution.

### Physical prediction, falsification and limits

Place a calibrated ring of coupled oscillators on a harmonically confined
body, measure its conserved total oscillator action and mechanical proper-time
modulation, and weakly read one site.  At fixed total action and fixed total
mass, independently vary nearest-neighbour coupling while compensating only
with inert ballast.  Equation (L123) predicts that the carrier/spacing ratio
moves with the measured Bloch frequency even though the conserved charge and
body orbit do not.  Varying trap stiffness instead moves the same ratio via
\(\Delta\tau\).  Persistence of a fixed ratio under both controls would
falsify this Hamiltonian and signal an additional constraint, not confirm
arithmetic by itself.

The model assumes a rigid common body, classical coherent amplitudes, weak
readout and instantaneous internal hopping.  It omits field retardation,
radiation, dissipation, quantum occupation selection and apparatus noise.
The inert ballast is a matched control, not a proposed tuning mechanism.  No
prime label, zeta amplitude, golden frequency or critical-line law enters.

**CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped
falsification):** an exact independently conserved many-body \(U(1)\) action
does not protect the confined proper-time carrier/spacing ratio.  The line
comb remains continuously tunable even under mass-matched, energy-conserving
controls.

## Updated result and remaining obstruction

**Result:** conservation alone protects total action and energy, not a
dimensionless spectral ratio.  The L22 trap comb is therefore retired as an
RH-spectrum generator unless a new topological or gauge constraint quantizes
the proper-time increment or internal dispersion independently.

**RESUME HERE:** do not add another ordinary conserved norm.  Test only a
genuinely topological/gauge holonomy whose integer sector survives smooth
changes of hopping, stiffness and mass and whose local readout has actual
spectral weight.  Otherwise move to a different physical generator.

## L24. Gauge holonomy protects flux periodicity, not clock line ratios

L23 ruled out ordinary Noether-action conservation as protection for the
confined proper-time spectrum.  This run tested the stronger candidate
requested there: a genuine \(U(1)\) holonomy on a ring, with an independently
calibrated local probe and smooth gauge-invariant deformations.

### Flux rotor and local observable

Let \(\vartheta\in[0,2\pi)\) and let
\(f=q\Phi/(2\pi\hbar)\) be the dimensionless gauge holonomy.  In units of a
separately measured rotor energy \(E_C\), use
\[
 \frac{H_f}{E_C}=(-i\partial_\vartheta-f)^2+V(\vartheta),
 \qquad
 V(\vartheta+2\pi)=V(\vartheta).                       \tag{L125}
\]
Large gauge transformations give exact unit periodicity
\(H_{f+1}\simeq H_f\).  This is genuine holonomy protection: the spectrum
as a set and all gauge-invariant observables are periodic in \(f\), regardless
of a smooth periodic scalar potential.  Adding the constant
\(\sum_k|v_k|\) for \(V=\sum_kv_k\cos(k\vartheta+\phi_k)\) makes the local
energy nonnegative without changing any transition or equation of motion.

For \(V=0\), single-valued states \(|n\rangle=e^{in\vartheta}\) have
\[
 E_n=E_C(n-f)^2,qquad n\in\mathbb Z.                   \tag{L126}
\]
With \(0<f<1/2\), the ground state is \(n=0\).  The local angular probe
\(X=\cos\vartheta\) has exact matrix elements
\(\langle m|X|n\rangle=(\delta_{m,n+1}+\delta_{m,n-1})/2\), so the two
positive ground-state lines and weights are
\[
 \omega_\pm=\frac{E_C}{\hbar}(1\mp2f),qquad
 |\langle\pm1|X|0\rangle|^2=\frac14.                   \tag{L127}
\]
This is a real local readout, not an energy-rank statistic.  However, its
dimensionless line ratio
\[
 \frac{\omega_-}{\omega_+}=\frac{1+2f}{1-2f}           \tag{L128}
\]
depends continuously on the flux.  The integer \(n\) is conserved in the
free rotor because of continuous rotational symmetry, not by ring topology
alone.  A periodic \(V\) preserves the holonomy but mixes winding states.

When this internal transition is carried by the L22 reciprocal trapped body,
the carrier/sideband ratio becomes
\[
 \frac{\bar\omega_\pm}{\omega_o}
 =\frac{E_C(1\mp2f)\Delta\tau}{2\pi\hbar}.             \tag{L129}
\]
Neither large-gauge periodicity nor integer winding quantizes \(E_C\) or the
mechanical proper-time increment \(\Delta\tau\).  Thus the precise quantity
that failed in L23 remains unprotected.

### Executed spectrum and deformation controls

The reproducible certificate is `log_time_gauge_holonomy_spectrum.py`.  It
was executed locally on 2 December 2026:

    OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_gauge_holonomy_spectrum.py
    exit 0

At \(f=0.23\), the free rotor produced the exact lines 0.54 and 1.46 in
units \(E_C/\hbar\), each with weight 0.25, and ratio 2.70370370370.  With
the smooth potential
\[
 V=v_1\cos(\vartheta+0.2)+0.1\cos(2\vartheta-0.4),
\]
the low spectra at \(f\) and \(f+1\) agreed to
\(3.91\times10^{-14}\), directly confirming large-gauge periodicity in the
truncated numerical representation.

The same holonomy was then held fixed while
\(v_1=0,0.1,0.3,0.6\).  The two dominant-line ratios moved through
2.71942072, 2.68692788, 2.48040973 and 2.12573873.  Their weights also
redistributed, and the elastic probe weight grew from essentially zero to
0.23853147.  Hence a smooth local potential preserves the topological
holonomy while changing both observable line positions and spectral weight.

Free-rotor flux controls \(f=0.11,0.23,0.37\) gave line ratios
1.56410256, 2.70370370 and 6.69230769, exactly as (L128).  For the mass-4
mechanical orbit, \(T=13.1443162404\) and
\(\Delta\tau=12.3766380284\).  Changing only the independently calibrated
rotor scale \(E_C=0.5,1,2\) changed the two carrier/spacing ratios from
(0.53184684, 1.43795628) to (1.06369369, 2.87591256) and then
(2.12738737, 5.75182511).  The exact doubling directly falsifies spectral
protection by holonomy.

Sixteen seeded smooth potentials with the same \(f=0.23\), three harmonics,
and amplitudes between 0.02 and 0.3 gave dominant-line ratios with
minimum/median/maximum 2.48724911/2.64931582/2.75917033.  Total inelastic
local-probe weights ranged from 0.41860176 to 0.51641690.  Increasing the
Fourier cutoff from 20 to 34 changed the strongest deterministic line ratio
by \(5.33\times10^{-15}\).  All Hamiltonians were Hermitian and the probe
sum rule was checked against \(\langle X^2\rangle-\langle X\rangle^2\).

### Physical prediction and scope

A charged quantum rotor, superconducting phase ring, or ring resonator with
calibrated synthetic flux can test this result.  Measure the local
\(\cos\vartheta\) response while varying flux by one quantum: the spectrum
must repeat.  Then hold the flux fixed and vary a separately characterized
periodic pinning potential or inertia.  The line positions and weights should
move as above even though the holonomy survives.  Observing invariant line
ratios under both controls would falsify (L125) and indicate an additional
constraint; flux periodicity alone is insufficient.

The calculation is a single quantum rotor with a weak local probe.  It omits
dissipation, electromagnetic self-inductance, phase slips, many-body
screening and detector backreaction.  In a real superconducting loop these
effects require separate measurement.  The model contains no prime labels,
zeta amplitudes, golden frequency or fitted target.

**CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped
falsification):** genuine gauge holonomy protects periodic dependence on
flux modulo an integer, but it does not protect internal transition ratios or
the proper-time carrier/sideband ratio.  Smooth local deformations preserve
the topology while moving the observable spectrum.

## Updated result and remaining obstruction

**Result:** the strongest natural protection tested in the proper-time lane
fixes a boundary condition, not an arithmetic spectral ladder.  Together
L21--L24 show: acceleration creates a logarithmic chirp, confinement creates
a comb, symmetry removes odd sidebands, ordinary conservation preserves
action, and gauge topology preserves flux periodicity—yet none fixes the line
values required for an RH-like spectrum.

**RESUME HERE:** retire the proper-time/trap-comb family as a primary
arithmetic generator.  Reopen only if an independently derived local field
law quantizes both its energy scale and accumulated proper-time holonomy with
measurable spectral weight.  Otherwise move to a distinct physical generator
rather than adding further symmetries to this model.

## L25. Reciprocal evolving metric: recurrence forces linear clock phase, while logarithmic phase lives on an outgoing branch

The L24 handoff retired the confined proper-time comb and asked for a distinct
autonomous clock whose rate is set by an evolving metric, with reversible
energy exchange and a discriminator specified before any arithmetic
comparison.  This run uses no prime or zeta input.  Its discriminator is:

> Can a bounded recurrent metric degree of freedom produce an asymptotic
> clock phase proportional to \(\log t\), rather than a material-dependent
> linear carrier with sidebands?

The answer is no for the following exact reciprocal one-mode class.  The same
Hamiltonian does produce logarithmic phase on a nonrecurrent outward branch,
which isolates recurrence—not the redshift formula—as the obstruction.

### Autonomous positive Hamiltonian and exact exchange law

Let \(a>0\) be a dimensionless scale factor (or normalized cavity length),
with conjugate momentum \(p_a\).  Let \((\theta,J)\) be the action-angle
variables of a field mode whose independently calibrated reference frequency
is \(\Omega\).  In normalized physical units take
\[
 H=\frac{p_a^2}{2M}+U(a)+\frac{J\Omega}{a},
 \qquad J>0,\quad U(a)\ge 0.                    \tag{L130}
\]
Here \(J\) has action units, \(J\Omega\) has energy units, and \(a\) is
dimensionless; thus \(M\) has energy-time-squared units.  Hamilton's equations
are
\[
 \dot a=\frac{p_a}{M},\qquad
 \dot p_a=-U'(a)+\frac{J\Omega}{a^2},\qquad
 \dot\theta=\frac{\Omega}{a},\qquad \dot J=0. \tag{L131}
\]
The clock is not prescribed: its redshifted energy \(J\Omega/a\) exerts the
reciprocal force \(J\Omega/a^2\) on the scale coordinate.  Total energy and
field action are conserved.  A local mode quadrature is proportional to
\(\cos\theta\), so the accumulated angle is a directly observable phase, not
an energy-rank statistic.  Under time reversal
\((a,p_a,\theta,J)\mapsto(a,-p_a,-\theta,J)\), so the exchange is reversible.

For the polynomial controls used below,
\[
 U(a)=\frac{k_2y^2}{2}+\frac{k_3y^3}{3}+\frac{k_4y^4}{4},
 \qquad y=a-3,                                    \tag{L132}
\]
with \(k_2>0,k_4\ge0\).  Every seeded case satisfies
\(k_3^2/9<k_2k_4/2\), so the bracket after factoring out \(y^2\) is positive
and \(U\ge0\) globally.  The harmonic case has \(k_3=k_4=0\).

### Exact recurrence obstruction

Suppose a finite-energy orbit is periodic, with period \(T\) and
\(0<a_{\min}\le a(t)\le a_{\max}<\infty\).  Define
\[
 \bar\omega=\frac{\Omega}{T}\int_0^T\frac{dt}{a(t)},\qquad
 q(t)=\theta(t)-\bar\omega t.                      \tag{L133}
\]
Then (L131) gives \(q(t+T)=q(t)\) exactly.  Hence
\[
 \boxed{\theta(t)=\bar\omega t+q(t),\quad q(t+T)=q(t).} \tag{L134}
\]
Consequently \(\theta(t)/\log t\to\infty\), rather than a nonzero finite
constant.  The observable \(\cos\theta(t)\) has a stationary Floquet comb
with carrier \(\bar\omega\) and orbital spacing \(2\pi/T\).  Their ratio is
\[
 \frac{\bar\omega}{2\pi/T}
 =\frac{1}{2\pi}\int_0^T\frac{\Omega\,dt}{a(t)},     \tag{L135}
\]
which changes continuously when the metric potential or orbit changes.  This
is a recurrence theorem for one periodic scale coordinate, not a no-go for
all interacting metrics or field theories.

For the unconfined control \(U=0\) on an outward orbit, energy conservation
gives
\[
 E=\frac{p_a^2}{2M}+\frac{J\Omega}{a},\qquad
 a(t)=v_\infty t+O(\log t),\qquad
 v_\infty=\sqrt{\frac{2E}{M}},                       \tag{L136}
\]
and therefore
\[
 \boxed{\theta(t)=\frac{\Omega}{v_\infty}\log t+O(1).} \tag{L137}
\]
Thus the logarithmic phase is real, autonomous and reciprocally generated,
but it occurs on a nonrecurrent expansion branch as the field energy tends to
zero.  Reversing the full state retraces it; it is not thermodynamically
irreversible, but it is not a bounded stationary clock.

### Executed controls

The fail-on-error certificate is
`log_time_reciprocal_metric_clock.py`.  It was compiled and executed locally
on 2 December 2026:

    python -m py_compile research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_reciprocal_metric_clock.py
    OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_reciprocal_metric_clock.py
    exit 0

The normalized parameters were \(M=1.3,J=0.7,\Omega=1.2\), chosen before
any arithmetic comparison.  Harmonic, quartic, asymmetric and six seeded
smooth positive confining potentials were integrated through time 360.  All
nine orbits had more than thirty measured scale maxima.  The
carrier/orbit-spacing ratios had minimum/median/maximum
\[
 0.392909908393,\quad 0.433914781217,\quad 0.497181850511. \tag{L138}
\]
For the harmonic control, \(a\) ranged from 2.27725380 to 3.91135859,
the field energy ranged from 0.21475914 to 0.36886534, the orbit period was
6.94809370, and the ratio was 0.44414362.  The linear phase fit had RMS
0.0846581, entirely due to bounded periodic modulation, while a logarithmic
fit had RMS 7.50771.  Across all bounded controls, relative energy drift was
at most \(8.76\times10^{-10}\).  Reversing \(p_a\) and \(\theta\) after the
full trajectory returned to the initial state with maximum error
\(3.47\times10^{-9}\).

The unconfined outward control started from \(a=1,p_a=1.1\).  Its predicted
coefficient \(\Omega/v_\infty=0.846776270945\) and fitted late-time log-phase
coefficient 0.846885387075 agreed to relative error \(1.29\times10^{-4}\).
The logarithmic fit RMS was \(7.05\times10^{-5}\), versus 0.547744 for a
linear fit.  At time \(2\times10^5\), the scale reached 283424.61 and the
field energy fell from 0.84 to \(2.96\times10^{-6}\).  Relative total-energy
drift was \(1.10\times10^{-11}\).

The first numerical attempt used a looser long-time integrator tolerance; a
seeded reverse trajectory exceeded the predeclared \(2\times10^{-8}\)
round-trip energy threshold by \(3.84\times10^{-9}\).  Tightening the solver
tolerance, rather than weakening the physical test, produced the final drift
and reversal receipts above.  The hoped-for route “bounded reciprocal
exchange plus redshift implies logarithmic time” fails already by the exact
decomposition (L134), independent of numerics.

### Physical discriminator, limitations and status

A compliant cavity or homogeneous breathing medium with an internal mode can
test (L134): calibrate instantaneous scale and local mode phase, prepare a
closed recurrent scale orbit, and measure phase advance per mechanical cycle.
Smooth changes of stiffness and anharmonicity should move (L135) while the
phase remains linear plus periodic modulation.  A finite nonzero limit of
\(\theta/\log t\) on a bounded recurrent orbit would falsify this Hamiltonian
class.  An outward free-expansion control should instead approach (L137).

The model uses one adiabatic field action and one homogeneous scale degree of
freedom.  It omits mode conversion, spatial metric gradients, quantum particle
creation, dissipation and general-relativistic constraints.  It does not test
multi-frequency or chaotic metric recurrence.  It contains no prime labels,
zeta amplitudes, golden frequency or fitted target.

**CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped
falsification):** reciprocal redshift can generate logarithmic phase, but not
in a bounded periodic metric clock.  Exact recurrence converts it to an
ordinary material carrier with sidebands, and smooth positive controls move
the carrier/spacing ratio.  The logarithmic branch is expanding and
nonrecurrent.

**RESUME HERE:** do not add another one-coordinate confining potential.
Proceed only to a genuinely spatial, locally conserved metric/field model in
which a gauge-invariant local observable remains recurrent while its phase
grows logarithmically, or treat recurrence as the discriminator and move to a
distinct physical generator.  Any next model must distinguish true metric
dynamics from cavity-length modulation and must report spatial energy flux.

## L26. Spatial gauge-metric clock transports energy but still produces linear, not logarithmic, local phase

P-M16 accepted L25's recurrence exclusion and asked for one genuinely spatial,
locally conserved metric/field model with a gauge-invariant local clock and
measured spatial flux.  This run constructs and executes that minimal model.
It is not another cavity-length sweep: the scale, compact gauge connection,
electric field and rotor charge are local lattice fields, and a gauge-invariant
energy current crosses physical bonds.

The predeclared discriminator was whether adding local propagation and exact
Gauss conservation changes the bounded clock from linear drift plus waves into
a logarithmic phase.  A log fit had to beat a linear fit at multiple sites and
survive uniform, seeded-random and power-profile link controls.  It did not.

The prime spiral image supplied during this run, labelled
\((r,\vartheta)=(p,p)\), was kept as a visualization control only: both plotted
coordinates explicitly receive the prime as input, so its rays cannot count as
an independently generated physical spectrum or clock.  No coordinate or
parameter from that plot entered the Hamiltonian below.

### Positive local gauge Hamiltonian

On a periodic chain, let \(a_j>0\) be a local scale field with momentum
\(p_j\).  Let \((\theta_j,Q_j)\) be a compact rotor clock and charge, and let
\((A_j,E_j)\) be the compact gauge phase and electric field on bond
\(j\to j+1\).  With all coefficients positive,
\[
\begin{aligned}
H={}&\sum_j\left[
 \frac{p_j^2}{2M}+\frac{\kappa}{2}(a_j-a_0)^2
 +\frac{Q_j^2}{2I a_j^2}\right]\\
&+\sum_j\left[
 \frac{K^a_j}{2}(a_{j+1}-a_j)^2
 +K^\theta_j\{1-\cos\delta_j\}
 +\frac{E_j^2}{2C}\right],                         \tag{L139}
\end{aligned}
\]
where
\[
 \delta_j=\theta_{j+1}-\theta_j-A_j.                \tag{L140}
\]
Every term is nonnegative.  Under the local transformation
\[
 \theta_j\mapsto\theta_j+\chi_j,\qquad
 A_j\mapsto A_j+\chi_{j+1}-\chi_j,                  \tag{L141}
\]
both \(\delta_j\) and \(H\) are invariant.  Temporal gauge \(A_{0,j}=0\) is
used in the integration.  The local clock rate
\[
 \omega_j=\dot\theta_j-A_{0,j}=\frac{Q_j}{I a_j^2}  \tag{L142}
\]
is gauge invariant; equivalently, its accumulated phase is a temporal Wilson
line.  A uniform neutralizing background \(Q_b\) permits a nonzero common
clock direction on the periodic chain without violating Gauss law.

Hamilton's equations are
\[
\begin{aligned}
\dot a_j&=p_j/M,\\
\dot p_j&=K^a_j(a_{j+1}-a_j)-K^a_{j-1}(a_j-a_{j-1})
          -\kappa(a_j-a_0)+Q_j^2/(Ia_j^3),\\
\dot\theta_j&=Q_j/(Ia_j^2),\\
\dot Q_j&=I_j-I_{j-1},\qquad I_j=K^\theta_j\sin\delta_j,\\
\dot A_j&=E_j/C,\qquad \dot E_j=I_j.                \tag{L143}
\end{aligned}
\]
Therefore
\[
 G_j=E_j-E_{j-1}-(Q_j-Q_b),\qquad \dot G_j=0.       \tag{L144}
\]
This is exact local gauge-charge conservation, not a postprocessed norm.

### Exact spatial energy current

Assign half of each adjacent bond energy to each endpoint and call the
resulting gauge-invariant site energy \(e_j\).  Direct differentiation of
(L139)--(L143) gives
\[
 \dot e_j+\mathcal J_j-\mathcal J_{j-1}=0,          \tag{L145}
\]
with bond current
\[
 \mathcal J_j=-\frac12\left[
 K^a_j(a_{j+1}-a_j)(v_j+v_{j+1})
 +I_j(\omega_j+\omega_{j+1})\right],                \tag{L146}
\]
where \(v_j=p_j/M\).  The first term is metric-wave energy flux; the second
is gauge-matter energy flux.  The electric-link contribution is already
included: \(d(E_j^2/2C)/dt=(E_j/C)I_j\) cancels the gauge-potential work in
the Josephson bond derivative.  Both (L145) and (L146) are invariant under
(L141).

### Executed experiment and controls

The fail-on-error certificate is
`log_time_spatial_gauge_metric_clock.py`.  It was compiled and executed
locally on 2 December 2026:

    python -m py_compile research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_spatial_gauge_metric_clock.py
    OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_spatial_gauge_metric_clock.py
    exit 0

The run used 14 sites, \(M=1.2,I=0.9,C=1.1,\kappa=0.75,a_0=3\), and
\(Q_b=0.8\).  A localized metric displacement/momentum packet and a smooth
zero-net charge modulation were prepared without an arithmetic target.
Uniform nearest-neighbour links, seeded independent link variations of
\(\pm22\%\), a bounded power-profile material control, and a fully
disconnected control were evolved to time 180.

For the three connected controls, maximum boundary energy fluxes were
0.04878897, 0.04659954 and 0.04135960.  The first-half chain energy changed
over ranges 0.38756--0.54554, 0.33947--0.54514 and 0.34897--0.54710.
The disconnected control had exactly zero
bond flux and constant regional energy to \(1.63\times10^{-10}\).

The integrated continuity receipt
\[
 E_{[0,6]}(t)-E_{[0,6]}(0)
 =\int_0^t(\mathcal J_{13}-\mathcal J_6)\,dt         \tag{L147}
\]
held with maximum errors \(1.05\times10^{-7}\), \(1.05\times10^{-7}\)
and \(9.97\times10^{-8}\) for the connected controls.  Relative total-energy
drift was at most \(2.42\times10^{-10}\).  Maximum Gauss residual was
\(2.95\times10^{-15}\).  A seeded random local gauge transformation at a
dynamical snapshot changed local energies by at most
\(9.72\times10^{-17}\) and bond currents by at most
\(8.16\times10^{-17}\).

At sites 0,3,7,10, phases were fitted after time 45 to either
\(c_0+c_1t\) or \(d_0+d_1\log(1+t)\), with no fitted Hamiltonian parameter.
For uniform links, the log/linear RMS ratios were
65.01, 46.93, 70.18 and 49.65.  For seeded-random links they were
29.86, 50.12, 34.28 and 20.07; for the power-profile control they were
40.05, 39.18, 20.47 and 23.80.  The disconnected controls ranged from
34.06 to 501.59.  Thus every measured gauge-invariant local clock was a
linear-drift signal with bounded wave modulation; the logarithmic fit was
worse by at least a factor 20 in every connected case.  Connected mean clock
frequencies remained material values near 0.097, not a selected arithmetic
constant.

The first code attempt contained an inconsistent `np.roll` expression in a
redundant force cross-check and halted at the first RHS evaluation.  The
bond-by-bond Hamiltonian derivative was re-derived, the erroneous duplicate
expression was removed, and the final current identity (L145) supplied the
independent indexing check.  No failed numerical result was discarded.

### Scope and physical discriminator

A ring of superconducting islands or coupled mechanical rotors with a
compliant local substrate can test these statements: measure compact phase,
link voltage/electric energy, local scale and calorimetric energy on a
subregion.  Equations (L144) and (L147) are independent observables.  If a
bounded run shows a local temporal-Wilson phase whose logarithmic fit remains
superior under link randomization and power-profile variation while energy
and Gauss law close, this Hamiltonian class is falsified.

The experiment is classical, finite and one-dimensional.  It has no magnetic
plaquettes, quantum particle creation, dissipation, continuum limit or
general-relativistic constraint.  Finite-time fit failure is not an
asymptotic theorem for all spatial metrics.  The neutralizing background is
physical bookkeeping, not a source of arithmetic.  No prime label, zeta
amplitude, golden frequency or critical-line value enters.

**CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped
falsification):** the minimal positive spatial extension demanded after L25
has genuine local gauge symmetry, exact Gauss conservation and nonzero
spatial energy flux, yet it retains the ordinary linear clock rather than a
logarithmic one.  Locality and gauge conservation alone do not generate the
prime-log spectrum.

**RESUME HERE:** retire the one-dimensional pinned gauge-metric rotor as a
primary generator.  Reopen only with a new spatial ingredient that changes
the clock law before arithmetic comparison--for example curvature with
propagating constraints or a two-dimensional gauge plaquette--and require a
gauge-invariant local phase, independently measured flux and controls.  Do
not encode primes through coordinates such as \((r,\vartheta)=(p,p)\).

## L27. Magnetic plaquette energy transport cannot slow a positive-charge clock in its certified low-energy basin

Source/handoff: remote `0cccf1782c805ec34bd33b5e5fd2abd2499a9da4`, BOARD P-M17, L26 receipt `89ec5630f91087a4833673b8e59360f50d52d579`. AGENTS and current BOARD/LOG_TIME read; searched shared project for plaquette-clock and chemical-potential clock bounds. Older full transcripts and retired Cathedral queue not re-read. This is the distinct 2D magnetic extension requested by manager, not a new fit to the L26 chain. Discriminator fixed before execution: can magnetic flux and reversible local energy exchange force a bounded, initially positive-charge local clock into logarithmic phase? Random material, power-profile, and zero-magnetic controls.

### Exact all-time bound, not a fit

Use the L26 positive Hamiltonian on a square periodic lattice, with a scale coordinate a_j>0, its momentum p_j, compact phase theta_j and charge Q_j, and oriented link variables A_e,E_e. Write D for the vertex-to-edge gradient, B for the edge-to-plaquette curl, so BD=0. Add to the L26 Hamiltonian the genuine magnetic energy sum_f K^B_f[1-cos((BA)_f)], nonnegative. Put F=K^a Da, J=K^theta sin(D theta-A), H_B=K^B sin(BA). Equations (temporal gauge) are

    a_dot=p/M; p_dot=-D^T F-kappa(a-a0)+Q^2/(I a^3)
    theta_dot=omega=Q/(I a^2); Q_dot=-D^T J
    A_dot=E/C; E_dot=J-B^T H_B.

All couplings nonnegative, kappa,I,M,C positive. Local Gauss residual -D^T E-(Q-Qb) is constant by BD=0. Total Q and H are conserved. Under theta -> theta+chi, A -> A+D chi, the magnetic field, local energy and covariant clock rate are invariant. With nonzero temporal potential, the rate means the temporal covariant derivative, not an absolute rotor phase measurable without reference.

Choose a chemical potential mu>0 with alpha=kappa-I mu^2>0; define a*=kappa a0/alpha and choose total charge N I mu a*^2. In the same normalized units as L26, a is dimensionless, Q is action, I and M energy*time^2, mu inverse time. Complete the square in H-mu sum Q:

    Delta = sum_j [p_j^2/(2M) + alpha(a_j-a*)^2/2
                   + (Q_j-I mu a_j^2)^2/(2I a_j^2)]
            + all nonnegative metric, Josephson, electric and magnetic energies.

This is exactly H-mu sum Q minus its uniform minimum (not an approximation or a linearization), and is conserved. If a_min=a*-sqrt(2 Delta/alpha)>0, individually every site satisfies

    |omega_j-mu| <= sqrt(2 Delta/I)/a_min.

If the right side is less than mu, every local covariant clock phase advances at least (mu-sqrt(2 Delta/I)/a_min)t for all t>=0. In particular logarithmic growth is mathematically excluded, independently of recurrence, disorder, dimensionality, curl dynamics, and nonlinear mode mixing within this energy basin. Positive gap from a=0 and bounded momenta and fields also give global ODE existence on each finite time interval. Uniform chemical-potential equilibrium solves the original equations at Qb=I mu a*^2, E=A=0, theta common, a=a*, p=0. This is an independently calibrated equilibrium, not a desired frequency fed into a spectrum solver. No assertion at larger Delta, at mu=0, or for unpinned metrics.

### Local energy flux including magnetic work

Assign vertex weights w=1 inside a subregion, 0 outside; link weights we average endpoint w, plaquette weights wf average the four vertices. For corresponding weighted energy H_w, direct bond differentiation gives

    dH_w/dt = -(Dw)^T [F*(v_src+v_dst)+J*(omega_src+omega_dst)]/2
              + wf^T[H_B*(B(E/C))] - we^T[(E/C)*(B^T H_B)].

Products in brackets are componentwise. Last two terms exchange electric link and magnetic face energy; they cancel globally for w=1, but are nonzero across a subregion boundary. The formula is gauge invariant. This is a physical energy-continuity diagnostic, not a graph rank or density fit.

### Executed local experiment

`OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_plaquette_clock_bound.py` exited 0 locally on 2 Dec. 5x5 torus, M=1.2,I=.9,C=1.1,kappa=.75,a0=3, mu=.1 (chosen to satisfy alpha>0, with charge set by equilibrium), bounded perturbation a-a*=.025 pulse, p=.025 pulse, divergence-free A=.025 B^T pulse,E=.018 B^T pulse. Pulse exp[-(x²+y²)/2]. Time 0..100, step .01, DOP853 tolerance 2e-10/2e-12. Uniform Ka=.72,Ktheta=.58,KB=.6; independently randomized 0.8..1.2 multipliers seed 20261202; local power profile (1+x)^(-.65) normalized to mean one; KB=0 control. Same preparations, no zeta/golden targets. Measured regional flux for columns x<2.

| control | Delta | exact lower omega | measured minimum omega | peak regional power | peak magnetic power |
|---|---:|---:|---:|---:|---:|
| uniform | .005440761 | .06228215 | .09800284 | .00136787 | .00060074 |
| random | .005395588 | .06244555 | .09773961 | .00115564 | .00047466 |
| power | .007221757 | .05626863 | .09775436 | .00117017 | .00069086 |
| zero magnetic | .003102883 | .07180303 | .09800283 | .00091636 | 0 |

The maximum absolute H drift was 2.42e-11; maximum Gauss residual 2.99e-15; integrated regional energy-current discrepancy 1.69e-8. Magnetic current norm reached .05701,.05693,.08773,0. Gauge transformation at final time preserves all diagnostic fields to the 1e-13 assertion. All phases exceeded the corresponding exact lower linear envelope at every sampled point. No failed executed test in this run. No laboratory measurement or CI claim. Finite simulations confirm the exact scoped inequality but cannot extend it outside the basin.

Physical discriminator: prepare an independently calibrated superconducting island array / compliant rotor lattice near the above equilibrium, excite a transverse flux packet, measure locally referenced phase and electric/magnetic energy entering a subregion. The bound predicts a strictly positive minimum covariant rate as long as measured excess energy meets the inequality, even if plaquette waves exchange energy with metric and charge. A repeatable logarithmic phase within that certified basin and with local conservation would refute this Hamiltonian or its calibration. Omits continuum gravity, dissipative channels, quantum phase slips and non-Abelian gauge dynamics. No prime-specific law; not an RH proof or a broad falsification of RH-as-physics.

**CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING** for the exact finite-Hamiltonian basin inequality and numerical receipts. Replaces the finite-fit-only L26 conclusion in this low-energy regime. Report to manager through this owned log. No protected edits or schedule changes.

**RESUME HERE:** retire positive-rate pinned gauge/metric basin as a logarithmic clock generator. Do not simply add dimensions or repeat low-energy sweeps. If manager retains this lane, test a distinct unpinned scale/critical collective mode with independently derived causal flux and zero chemical-potential control; first establish whether the readout has a finite nonzero phase expectation without imposing a logarithm. Otherwise follow the next distinct board handoff.


## L28. Dispersive dilution plus local cubic interaction generates a logarithmic phase without a rotating background

Handoff: BOARD P-M18 (blob e201b242f3872ab4eba4e0a10494e64860e64f37), LOG_TIME L27 (blob 664badbde5fe94fa6a3158f4f292e729bb6d38c1). AGENTS read from connector. Git transport initially returned 503; latest handoff and owned log read by connector; searched last locally fetched project at a94691fd for modified scattering/close synonyms, no matching prior result. Not a complete search of inaccessible history. Distinct unpinned critical collective field, no chemical potential, no imposed expanding geometry. The discriminator is a nonzero logarithmic *residual* phase after subtraction of the independently calibrated linear mass carrier, accompanied by actual outgoing energy flux. This is a known physical mechanism (modified scattering), not a literature-priority discovery. Source: Ballesteros, Franco Cordova, Naumkin and Vaed Vazquez, Modified scattering for the nonlinear Klein–Gordon equation, PDE and Applications 7:28 (2026), DOI https://doi.org/10.1007/s42985-026-00390-1, Eq. (1), abstract and introduction; and Lindblad, Luehrmann, Soffer, Asymptotics for 1D KG Equations with Variable Coefficient, Arch. Rational Mech. Anal. 241 (2021), pp. 1471–1472, discussion of the cubic long-range term, https://par.nsf.gov/servlets/purl/10333366. The small-data theorem is not independently reproved by the following asymptotic calculation.

### Independent positive local field law

For a real scalar displacement u, choose the local action with Lagrangian density (u_t²-c²u_x²-m²u²)/2 - g u⁴/4 - h u⁶/6, g,h>=0. Here m has frequency units, c speed, g frequency²/displacement² and h frequency²/displacement⁴. Normalize t by 1/m, x by c/m and u by a measured displacement unit; below m=c=1. Its Euler equation u_tt-u_xx+u+g u³+h u⁵=0 has positive energy density e=(u_t²+u_x²+u²)/2+g u⁴/4+h u⁶/6, with local current j=-u_t u_x and e_t+j_x=0. It has no externally prepared charge density, chemical potential, drive, damping or prescribed clock time. Clock comparison is local real-field quadrature with the linear reference m, not an absolute gauge phase. The Cauchy evolution is causal with characteristic speed c.

In the forward light cone set tau=sqrt(t²-x²), eta=atanh(x/t), u=tau^(-1/2)v. The exact transformed PDE is

    v_tau_tau+v + g v³/tau + h v⁵/tau²
        + (v/4-v_eta_eta)/tau² = 0.

Thus the dispersive half exponent dynamically puts the local cubic restoring force at order 1/tau in normalized amplitude. With a regular nonzero asymptotic rescaled amplitude A(eta) and integrably smaller spatial/higher corrections, the fundamental component of v³ is 3 A³ cos(Phi)/4. Matching the fundamental term in v_tau_tau+v=-2 A deltaPhi' cos(Phi)+... gives

    deltaPhi' = 3g A²/(8 tau),   Phi=tau+ (3g A²/8) log(tau/tau0)+O(1).

This leading resonant balance predicts the coefficient in the convention v=A cos(Phi), not the complex half-amplitude convention. The cubic small-data modified-scattering literature establishes logarithmic phase asymptotics under its technical hypotheses; the balance alone is not a proof for arbitrary data or of the integrable remainder. Quintic restoring force is order tau^-2 and hence has no analogous leading secular log term under the same assumptions. The log frequency 3g A²/8 is continuously variable with material nonlinearity and scattering amplitude. In physical units with normalized rescaled amplitude v, the coefficient is dimensionless; the time argument is tau/tau0. A measurable prediction is the residual phase increase between widely separated proper times tau and 2tau: approximately 3g A² log(2)/8. A matched linear or quintic packet must instead approach zero increase. This generates a physical logarithmic-time oscillation after demodulation, NOT a stationary lab-time log spectrum, prime amplitudes, or proof of RH. The amplitude still decays t^-1/2; energy flows into the expanding spatial wave, rather than remaining in a recurrent cavity. No arithmetic data selected parameters.

### Executed full spatial PDE test

Use Fourier spatial discretization on a box of length 1200, 4096 samples, exact linear KG step and symmetric nonlinear momentum kicks; dt=2pi/128, independently refined to 2pi/256 for baseline. End time 140pi <600, so continuum signals from the localized central packet have not wrapped around; Gaussian tails and Fourier spatial nonlocal discretization mean no literal finite-speed assertion for the finite numerical solver. Initial u=A0 exp(-x²/32), zero velocity except seeded profile control with bounded random cosine modulation and odd velocity. g=1 cubic amplitudes .32 and .16, g=h=0 free control, pure quintic h=4, seeded cubic packet. The scalar has no U(1) charge or background chemical potential in any case. Central rescaled phase sampled at t=2pi n, using z=sqrt(t)u-i[sqrt(t)u_t+u/(2sqrt(t))]; subtracting carrier by sampling complete reference cycles avoids fitting the carrier. Fit residual phase versus log t on t>=120 and t>=250. Predict log coefficient from independently measured mean |z|². Region energy weighted by exp[-(x/20)²], local continuity compares its change with integral -int w' u_t u_x dx. This is a spatial energy balance, not an imposed oscillator clock.

Local execution `OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_modified_scattering.py`, exit 0; no failed run. Results:

| model | late measured log slope | predicted leading slope | final regional/initial regional energy | relative total energy drift |
|---|---:|---:|---:|---:|
| cubic | .44758954 | .43906625 | .12289910 | 4.611e-5 |
| cubic half amplitude | .15366593 | .13763320 | .15806257 | 1.141e-5 |
| linear | .02283053 | 0 | .17757724 | 2.317e-13 |
| quintic | .02674721 | 0 | .16315729 | 1.495e-5 |
| random cubic | .41974604 | .41000174 | .13585417 | 3.136e-5 |
| cubic refined | .44759710 | .43907452 | .12290138 | 1.153e-5 |

Maximum integrated regional continuity error (normalized by initial total energy) .000493. Refining dt halved changes the measured late cubic slope by 7.57e-6, reduces energy drift by about four; spatial resolution not independently refined. Baseline central phase advance over measured late interval about .57316 rad, versus .04296 free and .05032 quintic. Controls use matching initial displacement profile except indicated variations, not identical energy across different potentials. Nonzero free/quintic finite-window slopes demonstrate residual dispersive bias; no claim those values are asymptotic. Mean late normalized amplitude 1.08205 baseline, .60582 half amplitude, 1.04562 random. The measured slope moves strongly under amplitude reduction and random changes; it is a continuous nonlinear phase shift, not a protected arithmetic frequency.

Physical prediction: use a long, approximately one-dimensional nonlinear elastic or electromagnetic medium with a measured cutoff frequency and repulsive cubic restoring law, launch localized packet, compare phase quadrature at the source after the initial wave has dispersed against independently measured linear carrier. Record measured rescaled amplitude and twice-time phase shifts, local energy remaining and outgoing flux. Vary excitation amplitude and substitute approximately quintic/linear constitutive response. A log residual without cubic or other marginal interactions, or an amplitude-independent log slope through the cubic controls, would falsify this mechanism. Loss, finite box reflections, nonlocal detector effects and higher-mode couplings must be independently bounded. No actual lab measurement. **CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING** for exact PDE and scoped finite numerical discriminator; imported small-data scattering theorem not reproved. Positive candidate for simultaneous dispersive half exponent and physical logarithmic *residual* phase, not evidence of RH or a new fundamental physical law. Manager should distinguish this from the earlier externally accelerated clocks; no routine notification.

**RESUME HERE:** test whether a reciprocal internal reference channel can physically compare the cubic residual phase without externally subtracting the carrier, and whether an interaction can make the residual frequency invariant under amplitude controls rather than tune it. If not, retire this as arithmetic generator while retaining the known logarithmic phase mechanism. Do not fit zeta frequencies.

### Reproduction (locally executed script; embedded for single-file checkpoint)

```python
#!/usr/bin/env python3
"""Local cubic Klein-Gordon wave: logarithmic nonlinear phase after dispersion.
Independent physical field dynamics, no arithmetic inputs. Periodic numerical
box larger than the causal experiment; measure phase and local energy flux.
"""
import numpy as np
from scipy.fft import rfft, irfft, rfftfreq
from scipy.integrate import cumulative_trapezoid

def experiment(name,g,h,amp,random=False,steps=128):
    N=4096; box=1200.; dx=box/N; x=np.arange(N)*dx-box/2
    k=2*np.pi*rfftfreq(N,dx); om=np.sqrt(1+k*k)
    dt=2*np.pi/steps; cycles=70
    u=amp*np.exp(-x*x/32); p=np.zeros(N)
    if random:
        rng=np.random.default_rng(20261202)
        u*=1+sum(rng.uniform(-.12,.12)*np.cos(j*x/5) for j in range(1,5))
        p=.07*np.exp(-x*x/32)*np.sin(x/3)
    c=np.cos(om*dt); s=np.sin(om*dt)
    w=np.exp(-(x/20)**2); dw=-2*x/400*w
    def kick(u): return g*u**3+h*u**5
    def obs(t):
        ux=irfft(1j*k*rfft(u),N)
        ed=(p*p+ux*ux+u*u)/2+g*u**4/4+h*u**6/6
        v=np.sqrt(t)*u[N//2]; vd=np.sqrt(t)*p[N//2]+u[N//2]/(2*np.sqrt(t)) if t else 0
        return t,dx*ed.sum(),dx*(w@ed),-dx*(dw@(p*ux)),v,vd
    rows=[obs(0.)]
    for n in range(1,cycles*steps+1):
        p-=dt/2*kick(u)
        U=rfft(u); P=rfft(p)
        u=irfft(c*U+s/om*P,N); p=irfft(c*P-om*s*U,N)
        p-=dt/2*kick(u)
        if n%(steps//8)==0: rows.append(obs(n*dt))
    r=np.array(rows); t=r[:,0]; energy=r[:,1]; region=r[:,2]; flux=r[:,3]
    # Stroboscopic complex quadrature removes the independently calibrated mass carrier.
    rr=r[::8]; tt=rr[:,0]; z=rr[:,4]-1j*rr[:,5]
    phase=np.unwrap(np.angle(z[1:])); tt=tt[1:]; z=z[1:]
    cut=tt>=120
    slope=np.polyfit(np.log(tt[cut]),phase[cut],1)[0]
    pred=3*g*np.mean(abs(z[cut])**2)/8
    late=tt>=250; slope_late=np.polyfit(np.log(tt[late]),phase[late],1)[0]
    pred_late=3*g*np.mean(abs(z[late])**2)/8
    drift=max(abs(energy-energy[0]))/energy[0]
    continuity=max(abs(region-region[0]-np.r_[0,cumulative_trapezoid(flux,t)]))/energy[0]
    print(name,'steps',steps,'slope',slope,'pred',pred,'late',slope_late,'late pred',pred_late,
          'A',np.mean(abs(z[late])),'phase change',phase[-1]-phase[cut][0],
          'energy drift',drift,'regional energy fraction',region[-1]/region[0],
          'continuity error',continuity,flush=True)
    assert drift<.003 and continuity<.008 and region[-1]<.3*region[0]
    return slope_late,pred_late

if __name__=='__main__':
    a=experiment('cubic',1.,0.,.32)
    b=experiment('cubic half amplitude',1.,0.,.16)
    c=experiment('linear',0.,0.,.32)
    d=experiment('quintic',0.,4.,.32)
    e=experiment('cubic random packet',1.,0.,.32,True)
    f=experiment('cubic refined',1.,0.,.32,steps=256)
    assert abs(a[0]-a[1])<.02 and abs(e[0]-e[1])<.025
    assert abs(a[0]-f[0])<.002
    assert abs(c[0])<.03 and abs(d[0])<.04
    assert a[0]>2*b[0] and a[0]>.05
```


## L29. Two-dimensional wave dilution changes the marginal restoring law: the half exponent is not universal to logarithmic phase

Handoff BOARD P-M19, L28 receipt dd194d57911bebf3707de8a144c4bf336cc2dd63 / log blob fe549d86b5d4d71da6d10c475d2fe89c2017ba27. AGENTS and current handoff/log reviewed. Older complete transcripts not retrieved this run. The manager requested a different spatial dimension, after L28 established 1D cubic residual phase with outgoing flux. Independent comparison: same local scalar field in 2D, compare cubic, linear, critical absolute-value quadratic restoring force, amplitude controls, random initial condition and smooth regularization. No prime, golden, or zeta inputs. Literature check: Masaki and Segata, Modified scattering for the quadratic nonlinear Klein-Gordon equation in two dimensions, Trans AMS 370 (2018), 8155–8170, https://doi.org/10.1090/tran/7262, arXiv:1612.00109v2 equations (1.1)–(1.6), Theorem 1.1 (final-state problem, small weighted data). Their theorem concerns construction from asymptotic data; it is not invoked to certify the finite Cauchy runs here. Known modified-scattering mechanism, not a new literature-priority result.

### Critical dimension versus power

Normalize cutoff frequency m and wave speed c to 1, use dimensionless field u after independently chosen displacement normalization. In d flat spatial dimensions take the positive Hamiltonian density

    e=(u_t²+|grad u|²+u²)/2 + g |u|^(q+1)/(q+1), q>1, g>=0,

and field equation u_tt-Delta u+u+g |u|^(q-1)u=0. Physical units before normalization: g has frequency²/displacement^(q-1), c length/time, m inverse time. Local energy current j=-u_t grad u and e_t+div j=0 follow by multiplication by u_t. No chemical potential, rotating background or prescribed logarithm.

In hyperbolic coordinates inside the forward cone, tau=sqrt(t²-|x|²), y in unit hyperbolic d-space, let v=tau^(d/2)u. The exact equation is

    v_tau_tau+v+g tau^[-d(q-1)/2] |v|^(q-1)v
      + tau^-2 [d(2-d)v/4-Delta_Hd v]=0.

Thus if the rescaled amplitude approaches a nonzero regular profile, the nonlinear phase correction at leading order is logarithmic precisely at d(q-1)/2=1, provided there is nonzero projection of restoring force onto the fundamental. The leading phase derivative from resonant balance is g A^(q-1) C_q/(2 tau) at this marginal exponent, where C_q=(1/pi) int_0^(2pi) |cos x|^(q+1) dx and v=A cos(Phi); other terms and integrable error require separate estimates. L28 d=1,q=3 gives C_3=3/4 and half-power dilution. In d=2,q=2, C_2=8/(3pi) so

    u ~ A/tau cos[tau + (4g A/(3pi)) log(tau/tau0)+phase].

Here the amplitude decays as tau^-1, NOT tau^-1/2, even though the residual log remains. Cubic q=3 in d=2 is short range at leading order (tau^-2). A smooth signed u² force is not the force |u|u: its cos² fundamental vanishes. The logarithmic effect depends on the actual constitutive response and dimensional spreading, not merely any quadratic energy or a critical half value.

To test a physically smooth near-zero response, replace |u|u with u(sqrt(u²+delta²)-delta), delta>0. The positive potential is g[(u²+delta²)^(3/2)-delta³]/3-g delta u²/2, obtained by integrating the force, nonnegative since its derivative has sign u and value zero at u=0. For |u|<<delta the restoring force is g u³/(2delta)+O(g u⁵/delta³), so fixed nonzero delta reverts to the 2D short-range cubic power at late time. The order of t->infinity and delta->0 matters: a finite window with |u|>>delta may appear marginal while any fixed smoothing suppresses the secular log asymptotically under the regular scattering assumptions. This yields an experimental discriminator for apparently log-periodic response in a smooth physical medium.

### Local radial full-field simulation

2D radial reduction, radius 430, cell-center r_i=(i+1/2)dr, finite volume laplacian with zero normal flux at center and outer boundary, exact unit-mass oscillator step between symmetric gradient/nonlinearity kicks. Lattice energy is onsite radial mass r_i dr times local displacement/velocity/potential energy plus positive face gradients r_face*(u_{i+1}-u_i)^2/(2dr). Overall 2pi factor cancels all ratios. Continuous-time lattice energy exactly conserved by symmetric face form. Region energy with w=exp[-(r/20)^2] and half-sum face weights has incoming rate -sum Delta w * r_face Delta u/dr * mean neighboring p. This is local energy flow, no imposed phase. End 100pi<430, so outer boundary no continuum reflection from compact central preparation; Gaussian data not compact and discrete wave tails not literally bounded by continuum causal cone. Displacement .12 exp(-r²/32), half .06, initial p=0 except seeded random radial cosine profile and localized velocity. g=.4 for absolute-value quadratic, cubic g=1, free g=0; smooth delta=.02. dr=.1, dt=2pi/256 and baseline refinement dr=.05, dt=2pi/512. Local phase from z=t u-i(t p+u) at r≈0 after full carrier periods. Fit on t>=90 and >=180; compare independent mean |z| to predicted leading coefficient. No fit to arithmetic targets. Spatial and temporal refinement both performed together, not isolated separately.

Final execution `OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_radial_critical_dimension.py`, exit 0. Initial six-case execution also exit 0 before adding smoothing control; no failed runs. Results (late window t>=180):

| model | measured log slope | asymptotic leading prediction | late normalized amplitude | final region energy fraction |
|---|---:|---:|---:|---:|
| critical | .33092074 | .28653681 | 1.68784116 | .04624052 |
| half amplitude | .20397037 | .15210346 | .89596334 | .05246028 |
| linear | .06254368 | 0 | 1.91733036 | .06037285 |
| cubic | .06436832 | 0 | 1.87413988 | .05767672 |
| random critical | .33754971 | .29182042 | 1.71896415 | .05081483 |
| refined critical | .33091688 | .28653151 | 1.68780993 | .04623964 |
| smooth near-zero | .09106640 | 0 | 1.72499172 | .04874475 |

Max relative total-energy drift 1.640e-5 (refined baseline 4.100e-6), max normalized integrated regional energy discrepancy .0009602. Baseline peak regional flux .00059245 in radial energy units; all cases nonzero. Refined slope difference 3.86e-6. The linear control retains finite-window residual .06254, so absolute coefficient accuracy remains limited by incomplete asymptotics. Nevertheless full minus half-amplitude slope change .12695037 versus prediction .13443335; smooth slope is 27.5% of unsmoothed, even with comparable late normalized amplitude. For smooth case the late actual field amplitude <= about .01, below delta=.02, consistent with crossover. Neither numerical finite-time control proves asymptotic absence of log; the leading short-range scaling gives the separate conditional explanation. The initial shapes are matched, not total energy across different potentials. No lab or CI claim.

Physical test: radial gapped elastic sheet with calibrated positive restoring law, launch a localized radial packet, measure actual displacement decay and residual phase relative to measured gap. Compare a nonanalytic restoring law to an independently characterized rounded near-zero law, changing cutoff delta while retaining large-displacement stiffness. As wave dilutes, crossover should occur when |u| comparable to delta, and residual phase accumulation should be suppressed without suppressing outgoing energy flux. Different amplitude changes the residual coefficient rather than selecting a universal frequency. This gives a quantitative falsifier; a stationary universal residual across physical power laws, smoothing and amplitude controls would require another mechanism. Known modified-scattering theory; no new fundamental physical discovery, nor broad RH-as-physics falsification. **CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING** for exact PDE transform and finite certificates, conditional leading-order phase balance. L28 half exponent is dimension-specific, not necessary for log time itself. No prime-specific inference or proof of RH.

**RESUME HERE:** do not repeat dimension/power sweeps. Test a genuinely reciprocal reference and nonlinear phase comparison in two fields with a symmetry that constrains relative phase, with independently measured flux and amplitude variations. Require a nonzero protected residual, not ordinary identical-channel cancellation. Otherwise retire dispersive phase as arithmetic selector while retaining it as physical log-time mechanism. Manager owns subsequent prioritization.

### Reproduction (executed locally)

```python
#!/usr/bin/env python3
"""2D radial local KG, power-law discriminator for logarithmic phase."""
import numpy as np
from scipy.integrate import cumulative_trapezoid

def run(name,g,q,amp,random=False,dr=.1,steps=256,smooth=0.):
    N=round(430/dr); r=(np.arange(N)+.5)*dr; faces=np.arange(1,N)*dr
    dt=2*np.pi/steps; c=np.cos(dt); s=np.sin(dt)
    u=amp*np.exp(-r*r/32); p=np.zeros(N)
    if random:
        rng=np.random.default_rng(20261202)
        u*=1+sum(rng.uniform(-.12,.12)*np.cos(j*r/5) for j in range(1,5))
        p=.02*np.exp(-r*r/32)*np.cos(r/3)
    w=np.exp(-(r/20)**2); wb=(w[:-1]+w[1:])/2
    def accel(u):
        f=faces*np.diff(u)/dr
        restoring=g*(np.sqrt(u*u+smooth*smooth)-smooth)*u if smooth else g*np.abs(u)**(q-1)*u
        return np.diff(np.r_[0.,f,0.])/(r*dr)-restoring
    def observe(t):
        V=g*((u*u+smooth*smooth)**1.5-smooth**3)/3-g*smooth*u*u/2 if smooth else g*np.abs(u)**(q+1)/(q+1)
        on=r*dr*((p*p+u*u)/2+V)
        bond=faces*np.diff(u)**2/(2*dr)
        E=on.sum()+bond.sum(); region=w@on+wb@bond
        flux=-np.diff(w)@(faces*np.diff(u)/dr*(p[:-1]+p[1:])/2)
        # nearest-cell readout; radial origin limit checked by grid refinement.
        return t,E,region,flux,t*u[0],t*p[0]+u[0]
    rows=[observe(0.)]
    for n in range(1,steps*50+1):
        p+=dt/2*accel(u)
        u,p=c*u+s*p,c*p-s*u
        p+=dt/2*accel(u)
        if n%(steps//8)==0: rows.append(observe(n*dt))
    R=np.array(rows); tt=R[::8,0][1:]; z=(R[::8,4]-1j*R[::8,5])[1:]; ph=np.unwrap(np.angle(z))
    out=[]
    for lo in [90,180]:
        cut=tt>=lo; slope=np.polyfit(np.log(tt[cut]),ph[cut],1)[0]
        A=np.mean(abs(z[cut])); pred=4*g*A/(3*np.pi) if q==2 and not smooth else 0
        out.append((slope,pred,A))
    drift=np.max(abs(R[:,1]/R[0,1]-1)); cont=np.max(abs(R[:,2]-R[0,2]-np.r_[0,cumulative_trapezoid(R[:,3],R[:,0])]))/R[0,1]
    print(name,'dr',dr,'slopes/pred/A',out,'energy drift',drift,'region fraction',R[-1,2]/R[0,2],'flux',max(abs(R[:,3])),'continuity',cont,flush=True)
    assert drift<.003 and cont<.003 and R[-1,2]<.3*R[0,2]
    return out[-1]

if __name__=='__main__':
    a=run('critical quadratic',.4,2,.12)
    b=run('half amplitude',.4,2,.06)
    c=run('linear',0.,2,.12)
    d=run('cubic control',1.,3,.12)
    e=run('seeded critical',.4,2,.12,True)
    f=run('refined critical',.4,2,.12,dr=.05,steps=512)
    s=run('smoothed quadratic',.4,2,.12,smooth=.02)
    assert s[0]<.6*a[0]
    assert abs(a[0]-a[1])<.06 and abs(e[0]-e[1])<.06
    assert abs(a[0]-f[0])<.01
    assert abs(c[0])<.08 and abs(d[0])<.08 and a[0]>1.35*b[0]
```


## L30. Reciprocal polarization generates a carrier-free logarithmic rotation, but conserved charge does not fix its frequency

Handoff BOARD P-M21 blob 753a93f9cc893eb4eaebf903f7f386ee2b269f04; LOG_TIME L29 blob 01743efc287431d240239949d504ac36272aa140 / commit f6e50bb8f53ffcd15c413b587106678df3d6d16d. AGENTS, current board and log reviewed; earlier full transcripts not freshly recovered. L28/L29 established scalar nonlinear residual phase and dimension-dependent marginality. Here test the L29 resume obligation, not repeat dimension sweeps: reciprocal two-component field, no externally subtracted carrier in primary observable, compare chirality and total-charge-matched spatial preparation. Literature anchor Masaki, Segata, Uriya, On asymptotic behavior of solutions to cubic nonlinear Klein–Gordon systems in one space dimension, Trans AMS Series B 9 (2022) 517–563, arXiv:2104.02285, equations (1.5)–(1.6), discussion citing Segata [22], https://www.ams.org/btran/2022-09-18/S2330-0000-2022-00116-3/S2330-0000-2022-00116-3.pdf . The known modified scattering behavior concerns the complex two-component field; no priority claim. The following derives a carrier-independent measured polarization and tests its protection by Noether charge.

Take two real transverse displacement components, psi=u+iv, normalized wave speed and gap c=m=1, local positive energy density (|psi_t|²+|psi_x|²+|psi|²)/2+g|psi|⁴/4, g>=0. The reciprocal Euler law is psi_tt-psi_xx+psi+g|psi|² psi=0. Physical units before normalization: g frequency²/displacement²; both components have identical inertia and speed, no chemical potential. The energy current is -Re(conj psi_t psi_x). Global rotation psi->exp(i theta)psi yields exact internal angular momentum density q=Im(conj psi psi_t), current -Im(conj psi psi_x), with local continuity for each conserved quantity. This is global SO(2), not a local gauge symmetry; axes are actual physical polarization axes, calibrated against probe orientation. No prime or zeta labels enter.

Inside the forward cone put tau=sqrt(t²-x²), eta=atanh(x/t), V=sqrt(tau)psi. Then exactly V_tau_tau+V+g|V|²V/tau+(V/4-V_eta_eta)/tau²=0. Resolve V=A exp(i tau)+B exp(-i tau) into opposite circular components, where A,B vary on slow time. The fundamental coefficients of |V|²V are (|A|²+2|B|²)A and (2|A|²+|B|²)B respectively. The leading resonant balance gives, in T=log(tau/tau0),

    dA/dT = i g (|A|²+2|B|²)A/2,
    dB/dT = -i g (2|A|²+|B|²)B/2.

These ODEs conserve the two magnitudes. This is the leading normal form, not an independent proof of full PDE long-time asymptotics or control of omitted oscillatory/hyperbolic derivative terms. Unlike single-component phase, the local polarization ellipse orientation can be read from the symmetric second moment of two real displacements. Average V² over one carrier period, so the leading tensor is 2AB. Provided both components nonzero, its unoriented principal axis is theta=arg(AB)/2 mod pi. The fast carrier cancels by actual relative circular motion, not by fitting a time-dependent carrier. The derived leading orientation frequency is

    d theta/dT = g (|B|²-|A|²)/4 = -g q_ray/4,

where q_ray=|A|²-|B|² is the leading central rescaled density tau q (at the central ray x=0). Conjugation reverses handedness and hence orientation motion exactly, while preserving energy; real initial data remain real and show no precession. Pure circular state AB=0 has no ellipse axis; it is not a nonzero residual detector. For generic elliptic radiation q_ray is a local profile, not total integrated conserved Q. Global SO(2) does not quantize it. This predicts a physical angle change -g q_ray log(2)/4 on doubling late proper time and provides a direct falsifier, independent of external demodulation. It is a logarithmic precession, not stationary lab-time spectrum or proof of RH.

### Executed coupled spatial-field experiment

Local periodic finite-volume chain length 900, dx=.2, exact unit-gap oscillator substep and symmetric gradient/quartic kicks, dt=2pi/128, end 110pi<450. Refined dx=.1, dt=2pi/256. Gaussian initial psi=f real, psi_t=i b f, f=amp exp[-x²/(2 width²)], default width=4. Standard .28,b=.45,g=1; conjugate b=-.45; half amplitude; balanced b=0; g=0 linear control; independently seeded radial-in-x profile cosine modulation of displacement and velocity; matched total Q wider Gaussian width=8,amp=.28/sqrt(2). Same Q analytically since Q=b amp² width sqrt(pi); equal charge is verified numerically, not same energy. Gaussian tails and numerical lattice mean no literal continuum finite-speed assertion. Both total energy and total charge conserved by exact continuous lattice law; charge also exactly conserved by each split substep up to rounding. Local energy and charge in exp[-(x/20)²] region checked against discrete bond fluxes from local continuity. Observable sampled at 16 readings per unit carrier cycle; primary tensor half cycle mean of t psi² and independent diagnostic A B from (V∓i V_t)/2 at full carrier cycles. At x=0, tau=t. Phase slopes fitted on t>=180. Nonzero tensor amplitude verified in each late window, no arbitrary phase unwrapping of vanishing polarization.

Final executed `OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_polarization_precession.py` exit 0; first seven-case run also exit 0 before adding charge-matched control. Results:

| Preparation | orientation slope from tensor | slope from quadrature | charge-profile leading prediction | total Q |
|---|---:|---:|---:|---:|
| elliptic | -.10802165 | -.10796755 | -.11349400 | .25012869 |
| conjugate | .10802165 | .10796755 | .11349400 | -.25012869 |
| half amplitude | -.03038781 | -.02955736 | -.03293169 | .06253217 |
| real | 0 | 0 | 0 | 0 |
| linear | .00098550 | .00125127 | 0 | .25012869 |
| seeded | -.10095902 | -.10050010 | -.10603344 | .21685212 |
| refined | -.10801458 | -.10796089 | -.11348988 | .25012869 |
| wider, same Q | -.18121188 | -.18160948 | -.20451958 | .25012869 |

Baseline relative energy drift 3.77e-5, refined 9.42e-6; maximum across all cases 5.47e-5. Maximum total charge defect normalized by energy 5.99e-13. Maximum integrated local energy and charge continuity residuals normalized by initial energy 7.21e-5 and 3.40e-6. Baseline peak weighted region energy flux .00229076 and remaining region fraction .17020236. Wide same-Q control flux .00126548, remaining fraction .31703918. Wider packet has different asymptotic convergence bias (leading prediction discrepancy about .023); nevertheless measured phase differs reproducibly by about .0736 at equal Q, tensor/quadrature agreement, conserved Q and nonzero local flux. The finite numerical result does not establish its exact asymptotic coefficient. Amplitude reduction yields about 0.27 of the baseline rotation; chirality reversal exact in floating output; real state no rotation. Linear control residual .00125 finite-window dispersive bias. No CI or laboratory claim.

Physical test: two transverse polarizations of a gapped, nearly isotropic elastic or field guide with independently measured quartic interaction, launch local elliptical displacement/velocity packet. Read slow principal axis of the local measured displacement covariance, not just a scalar phase. Reverse initial angular momentum, vary amplitude and spatial widths at fixed total angular momentum, measure local charge density and outgoing energy. If the residual magnitude were unchanged across matched-Q but profile-varied preparations, or conjugation did not reverse the direction, this Hamiltonian would be inadequate. A single-axis phase readout may miss rotation; circular limit loses orientation visibility. Finite aperture, loss, disorder, anisotropy and small-data regime are limitations. No inferred arithmetic frequency, no universal fundamental discovery. **CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING** for exact energy and charge laws, leading resonance algebra and scoped executed control. This is stronger than an external phase correction: physical orientation actually rotates logarithmically in the model, but there is no protected nonzero rotation frequency fixed by total charge.

**RESUME HERE:** retain physical logarithmic rotation as an independently generated phenomenon, but retire ordinary global-charge protection as arithmetic selector. No more dimension, amplitude or ordinary charge sweeps. Next only if manager identifies a physically distinct mechanism that quantizes a *local scattering profile* (with measured residue) rather than integrated charge, or a genuinely independent route connecting physical orientation dynamics to the normalized explicit-formula spectral measure without inserting it. No claim of closure of project.

### Reproduction (executed locally)

```python
#!/usr/bin/env python3
"""Reciprocal O(2) KG wave: carrier-free ellipse orientation and conserved charge."""
import numpy as np
from scipy.integrate import cumulative_trapezoid

def run(name,amp,b,g=1.,seeded=False,dx=.2,steps=128,width=4.):
    N=round(900/dx); x=(np.arange(N)-N//2)*dx; k=N//2
    dt=2*np.pi/steps; c=np.cos(dt); s=np.sin(dt)
    f=amp*np.exp(-x*x/(2*width**2)); u=f.astype(complex); p=1j*b*f
    if seeded:
        rng=np.random.default_rng(20261202)
        u*=1+sum(rng.uniform(-.12,.12)*np.cos(j*x/5) for j in range(1,5))
        p*=1+sum(rng.uniform(-.12,.12)*np.cos(j*x/5) for j in range(1,5))
    w=np.exp(-(x/20)**2); dw=np.roll(w,-1)-w; wb=(w+np.roll(w,-1))/2
    def accel(u): return (np.roll(u,1)+np.roll(u,-1)-2*u)/dx**2-g*abs(u)**2*u
    def obs(t):
        du=np.roll(u,-1)-u; on=(abs(p)**2+abs(u)**2)/2+g*abs(u)**4/4
        bo=abs(du)**2/(2*dx**2); q=np.imag(np.conj(u)*p)
        flow=-np.sum(dw*np.real(np.conj((p+np.roll(p,-1))/2)*du)/dx)
        qflow=-np.sum(dw*np.imag(np.conj(u)*np.roll(u,-1))/dx)
        z=np.sqrt(t)*u[k]; zp=np.sqrt(t)*p[k]+u[k]/(2*np.sqrt(t)) if t else 0
        A=(z-1j*zp)/2; B=(z+1j*zp)/2
        return [t,dx*np.sum(on+bo),dx*np.sum(w*on+wb*bo),flow,dx*np.sum(q),dx*np.sum(w*q),qflow,A*B,abs(A)**2,abs(B)**2,t*u[k]**2]
    rows=[obs(0.)]
    for n in range(1,steps*55+1):
        p+=dt/2*accel(u); u,p=c*u+s*p,c*p-s*u; p+=dt/2*accel(u)
        if n%(steps//16)==0: rows.append(obs(n*dt))
    R=np.array(rows); t=R[:,0].real; E=R[:,1].real; Q=R[:,4].real
    i=np.arange(16,len(t),16); tt=t[i]; cut=tt>=180
    orientation=np.unwrap(np.angle(R[i,7]))/2
    slope=np.polyfit(np.log(tt[cut]),orientation[cut],1)[0]
    pred=np.mean(g*(R[i,9].real-R[i,8].real)[cut]/4)
    # Carrier-free physical cycle-average of the polarization tensor.
    tensor=np.array([np.mean(R[j-15:j+1,10])/2 for j in i]); angle=np.unwrap(np.angle(tensor))/2
    tensor_slope=np.polyfit(np.log(tt[cut]),angle[cut],1)[0]
    assert np.min(abs(tensor[cut]))>.02
    err=max(abs(E/E[0]-1)); qerr=max(abs(Q-Q[0]))/E[0]
    ec=max(abs(R[:,2].real-R[0,2].real-np.r_[0,cumulative_trapezoid(R[:,3].real,t)]))/E[0]
    qc=max(abs(R[:,5].real-R[0,5].real-np.r_[0,cumulative_trapezoid(R[:,6].real,t)]))/E[0]
    print(name,'slope',slope,'tensor',tensor_slope,'pred',pred,'charge',Q[0],'energy',E[0],
          'flux',max(abs(R[:,3])),'remaining',R[-1,2].real/R[0,2].real,'drifts',err,qerr,'continuity',ec,qc,flush=True)
    assert err<.002 and qerr<1e-9 and max(ec,qc)<.003
    assert abs(slope-tensor_slope)<.025
    return slope,tensor_slope,pred

if __name__=='__main__':
    a=run('elliptic',.28,.45)
    b=run('reversed chirality',.28,-.45)
    c=run('half amplitude',.14,.45)
    d=run('balanced real',.28,0.)
    e=run('linear',.28,.45,g=0.)
    f=run('random profile',.28,.45,seeded=True)
    h=run('refined',.28,.45,dx=.1,steps=256)
    j=run('same total charge wider packet',.28/np.sqrt(2),.45,width=8.)
    assert abs(j[0]-a[0])>.03
    assert abs(a[0]+b[0])<1e-9 and abs(d[0])<1e-9
    assert abs(a[0]-a[2])<.03 and abs(f[0]-f[2])<.03
    assert abs(a[0]-h[0])<.005 and abs(a[0])>2*abs(c[0])
    assert abs(e[0])<.02 and abs(a[0])>.03
```


## L31. Spatial packet interference erases local logarithmic rotation visibility at fixed global charge

Handoff BOARD P-M22 (blob 264d7018d1243817d94580dad749533fd06893cc), LOG_TIME L30 (blob ec462d86bbef836e02683f96074acc2b7e536d55 / commit 7cbd7c5cbb53993587b68a22f1b2a301efa721b7). AGENTS, board and owned log read; previously recovered context reused, older complete conversations not refreshed. Manager explicitly asks spatially separated packet overlap at same total charge and independent flux. This is not another amplitude-only sweep. Use exactly L30's local reciprocal O(2) wave law and polarization observable, but prepare two initially separated packets with a relative physical orientation. The main discriminator is whether fixed global Noether charge guarantees an observable local log-frequency and nonzero residue under spatial interference.

### Exact dark-channel obstruction and a weak-field coefficient prediction

Use normalized positive complex Klein-Gordon field psi_tt-psi_xx+psi+g |psi|² psi=0, g>=0. Energy and SO(2) charge as L30: E=int[(|psi_t|²+|psi_x|²+|psi|²)/2+g|psi|⁴/4]dx and Q=int Im(conj psi psi_t)dx. They are separately conserved; currents are -Re(conj psi_t psi_x), -Im(conj psi psi_x). This is internal physical rotation, not an electromagnetic gauge field. Start psi(0,x)=a[f(x+d)+exp(i chi)f(x-d)] with f even localized Gaussian, psi_t(0,x)=i b psi(0,x), b>0, a fixed by measured Q. Thus Q=b ||psi(0)||² exactly, independent of chi by construction, not a fitted Hamiltonian. At chi=pi both data odd in x. The local equation commutes with reflection and global sign, so uniqueness forces psi(t,-x)=-psi(t,x), and psi(t,0)=psi_t(t,0)=0 for every time of existence. Center detector sees neither a polarization axis nor a local phase frequency, despite strictly positive global charge and energy and outgoing flux elsewhere. This is exact in the continuum and on a reflection-symmetric periodic spatial lattice. The odd channel is a spatial symmetry, not a numerical cancellation or proof of global suppression. A finite aperture need not be dark.

For the free wave (g=0), stationary phase at x=0 gives sqrt(t)psi(t,0) ~ A exp(it)+B exp(-it), with A=(1+b)e^(i pi/4) int psi0/(2 sqrt(2pi)), B=(1-b)e^(-i pi/4) int psi0/(2 sqrt(2pi)), under the Fourier convention hat f(k)=int exp(-ikx) f(x)dx. Thus q_ray=|A|²-|B|²=b|int psi0|²/(2pi). Let f=exp(-x²/(2w²)), overlap epsilon=exp(-d²/w²). Since int |f(x+d)+exp(i chi) f(x-d)|²=2 w sqrt(pi)(1+epsilon cos chi), int psi0=a w sqrt(2pi)(1+exp(i chi)), the exact linear limiting ratio is

    q_ray/Q = (w/sqrt(pi)) (1+cos chi)/(1+epsilon cos chi).

Therefore a fixed global charge places no lower bound on central local charge profile even in the free propagation limit. Nonlinear scattering generally changes the profile; this linear formula is a weak-field reference, not an asserted nonlinear identity. L30's leading normal form gives central ellipse precession slope -g q_ray/4 only once a regular limiting local profile is reached; the observable tensor is proportional to AB. At chi=pi both vanish exactly by parity even in the nonlinear model. Near cancellation, finite-time phase estimates can be unstable and wrong in sign even though tensor and quadrature agree; do not force the leading formula onto finite-time data.

### Executed experiment design

Periodic local lattice, spacing dx=.2, length 1100, split exact linear unit mass oscillator and symmetric gradient/quartic kicks, dt=2pi/128, t_end=140pi. Refinement dx=.1,dt=2pi/256. Extended cases t_end=320pi, length 2400. Each box larger than the continuum causal propagation window from initially central packets (Gaussian tails and lattice tails not compact). f width w=4,d=10, b=.45, Q=.25, g=1; phases 0,pi/2,2.7,pi, random-shaped initial profiles with phase 1.1 and seed 20261202, linear control g=0. Energy not constrained to be exactly identical, but independently measured; near-separated nonlinear cases vary little in initial energy. Center tensor cycle average t psi²/2 from 16 samples per carrier cycle; direct A B diagnostic from quadratures as L30; do not unwrap phase if detector is dark. Region w(x)=exp[-(x/12)²], energy and charge weighted balance with discrete bond fluxes. Main outputs independently measured local q_ray estimate, tensor visibility, total charge/energy defects, local flux and finite-window log regression. Short window t>=250, extended t>=700.

`OPENBLAS_NUM_THREADS=1 python research_archive/2026-12-01_rh_light_cone_prime_spirals/log_time_packet_overlap.py` final exit 0. The initial seven-case run exited 1 on the predeclared monotonic measured phase-slope assertion: near destructive case had positive slope +.13218 despite negative predicted -.01733, quadrature confirmed it. Do not count that assertion as passed. The subsequent experiment retained all values, separated asymptotic hypothesis from local coefficient/visibility, and ran longer without changing parameters. Results:

| model | tensor phase slope | leading local prediction | tensor visibility | initial E |
|---|---:|---:|---:|---:|
| coherent | -.18085406 | -.21440277 | .32277410 | .34633077 |
| quadrature | -.03283714 | -.14754064 | .17524428 | .34655346 |
| near destructive | +.13217721 | -.01732703 | .03062978 | .34675560 |
| exact odd | undefined | 3.57e-30 (roundoff) | 2.59e-30 | .34677709 |
| linear coherent | +.00015744 | 0 | .49201584 | .34249642 |
| random profiles | -.13020331 | -.18465638 | .25382916 | .34568627 |
| refined coherent | -.18085003 | -.21439843 | .32277497 | .34633291 |
| extended coherent | -.19041854 | -.20436623 | .29142451 | .34633077 |
| extended near destructive | +.06867598 | -.01906440 | .04241427 | .34675560 |

All Q=.25, max relative charge drift 1.08e-12; max relative energy drift 2.709e-5, refined coherent 6.695e-6. Max integrated regional energy and charge residual (normalized respectively by E,Q) 6.15e-5,8.36e-6. Exact odd case central displacement peak 4.02e-16, despite nonzero regional peak energy flux .00191115 and charge flux .00119620. Coherent peak flux .00088925 and charge flux .00041562. Center local coefficient and visibility are strongly reduced for destructive preparation, while regional flux is not suppressed. Coherent refinement changes slope 4.04e-6. Extended coherent measured slope approaches its leading profile estimate; near destructive measured slope remains opposite in sign even after extension, so asymptotic precession prediction is not numerically confirmed there. Finite time is not long enough to identify that coefficient from phase fitting. Near-destructive long-window visibility .04241 < .29142/4; local charge-based estimates differ by a factor 10.72 at the same total Q. Exact parity zero independent of all fitting. No claim of a general asymptotic nonlinear monotonicity theorem or inference from finite numerics.

Physical test: two separated elliptical source packets in the L30 calibrated guide, same independently measured total angular momentum and nearly identical energy, vary relative physical axis orientation (chi), measure central tensor, local angular momentum density, outgoing energy and charge on either side, and off-center reference detectors. A point detector exactly at symmetry center must vanish for an odd preparation even with nonzero global Q; finite symmetric aperture averaging displacement may vanish while averaging quadratic energy does not. Small asymmetry and finite aperture require a separate bound. Measurement of unchanged visible central phase and amplitude for an exactly odd field would falsify this model or detector interpretation. No laboratory or CI claim, no prime-specific prediction. **CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING** for exact parity exclusion, linear reference ratio and executed fixed-charge visibility controls; nonlinear near-cancellation asymptotic slope remains unresolved. This excludes global charge as a sufficient guarantee of local spectral residue; does not falsify all RH-as-physics mechanisms. No routine notification.

**RESUME HERE:** do not keep adjusting the fit until the wrong-sign transient matches. The exact parity result already resolves the manager's fixed-charge visibility question; preserve the failed slope hypothesis. Pursue only a distinct, independently derived route to global spectral visibility or quantization of a local scattering profile, as directed by manager. The local arithmetic bridge remains open.

### Reproduction (executed locally)

```python
#!/usr/bin/env python3
"""Separated coherent packets, matched SO(2) charge, local polarization readout."""
import numpy as np
from scipy.integrate import cumulative_trapezoid

def run(name,chi,g=1.,dx=.2,steps=128,d=10.,random=False,cycles=70,box=1100.,late=250):
    N=round(box/dx); x=(np.arange(N)-N//2)*dx; j=N//2
    dt=2*np.pi/steps; c=np.cos(dt); s=np.sin(dt); b=.45; Q0=.25
    left=np.exp(-(x+d)**2/32); right=np.exp(-(x-d)**2/32)
    if random:
        rng=np.random.default_rng(20261202)
        left*=1+sum(rng.uniform(-.1,.1)*np.cos(k*(x+d)/5) for k in range(1,4))
        right*=1+sum(rng.uniform(-.1,.1)*np.cos(k*(x-d)/5) for k in range(1,4))
    u=left+np.exp(1j*chi)*right; u*=np.sqrt(Q0/(b*dx*np.sum(abs(u)**2))); p=1j*b*u
    w=np.exp(-(x/12)**2); dw=np.roll(w,-1)-w; wb=(w+np.roll(w,-1))/2
    def acc(u): return (np.roll(u,1)+np.roll(u,-1)-2*u)/dx**2-g*abs(u)**2*u
    def obs(t):
        du=np.roll(u,-1)-u; on=(abs(p)**2+abs(u)**2)/2+g*abs(u)**4/4
        bo=abs(du)**2/(2*dx**2); q=np.imag(np.conj(u)*p)
        flow=-np.sum(dw*np.real(np.conj((p+np.roll(p,-1))/2)*du))/dx
        qflow=-np.sum(dw*np.imag(np.conj(u)*np.roll(u,-1)))/dx
        V=np.sqrt(t)*u[j]; Vt=np.sqrt(t)*p[j]+u[j]/(2*np.sqrt(t)) if t else 0
        A=(V-1j*Vt)/2; B=(V+1j*Vt)/2
        return [t,dx*np.sum(on+bo),dx*np.sum(w*on+wb*bo),flow,dx*np.sum(q),dx*np.sum(w*q),qflow,A*B,abs(A)**2-abs(B)**2,t*u[j]**2,abs(u[j])]
    rows=[obs(0.)]
    for n in range(1,steps*cycles+1):
        p+=dt/2*acc(u); u,p=c*u+s*p,c*p-s*u; p+=dt/2*acc(u)
        if n%(steps//16)==0: rows.append(obs(n*dt))
    R=np.array(rows); t=R[:,0].real; E=R[:,1].real; Q=R[:,4].real
    i=np.arange(16,len(t),16); tt=t[i]; cut=tt>=late
    tensor=np.array([np.mean(R[k-15:k+1,9])/2 for k in i]); vis=np.mean(abs(tensor[cut]))
    pred=-g*np.mean(R[i,8].real[cut])/4
    slope=np.nan; qslope=np.nan
    if vis>1e-6 and np.min(abs(tensor[cut]))>1e-7:
        slope=np.polyfit(np.log(tt[cut]),np.unwrap(np.angle(tensor))[cut]/2,1)[0]
        qslope=np.polyfit(np.log(tt[cut]),np.unwrap(np.angle(R[i,7]))[cut]/2,1)[0]
        assert abs(slope-qslope)<.03
    ed=max(abs(E/E[0]-1)); qd=max(abs(Q-Q0))/Q0
    ec=max(abs(R[:,2].real-R[0,2].real-np.r_[0,cumulative_trapezoid(R[:,3].real,t)]))/E[0]
    qc=max(abs(R[:,5].real-R[0,5].real-np.r_[0,cumulative_trapezoid(R[:,6].real,t)]))/Q0
    print(name,'chi',chi,'slope',slope,'quad',qslope,'pred',pred,'visibility',vis,'Q',Q[0],'E',E[0],
          'localQlate',R[-1,5].real,'peak energy/charge flux',max(abs(R[:,3])),max(abs(R[:,6])),
          'central peak',max(R[:,10].real),'drift',ed,qd,'continuity',ec,qc,flush=True)
    assert ed<.002 and qd<1e-9 and max(ec,qc)<.002
    return slope,pred,vis,max(R[:,10].real)

if __name__=='__main__':
    a=run('coherent',0.)
    b=run('quadrature',np.pi/2)
    c=run('near destructive',2.7)
    d=run('odd dark',np.pi)
    e=run('linear coherent',0.,g=0.)
    f=run('random profile',1.1,random=True)
    h=run('refined coherent',0.,dx=.1,steps=256)
    assert abs(a[0]-h[0])<.005
    # Finite-time phase slope near cancellation is not asymptotic: test
    # the measured local charge coefficient and visibility independently.
    assert abs(a[1])>abs(b[1])>abs(c[1]) and a[2]>b[2]>c[2]
    assert d[3]<1e-10 and np.isnan(d[0])
    assert abs(e[0])<.03
    aa=run('long coherent',0.,cycles=160,box=2400.,late=700)
    cc=run('long near destructive',2.7,cycles=160,box=2400.,late=700)
    assert abs(aa[1])>4*abs(cc[1]) and aa[2]>4*cc[2]
```


## L32. Fixed-aperture darkness has a distinct dispersive power law; moving receivers recover charge

Manager handoff P-M39 BOARD blob 65c0c9fb6d467b879a1380f2c9de9efd353c75ba; AGENTS 8db0201d; prior L31 blob 161a7293ce6195a5384c35ecd0de986966c1be93 / commit 4cdc2e355607f5ed798a0f8a3c5c52b48facba0e. Current board and owned record checked before model work; continuity 61459cfd, state 9ae17501, old log f75c47f2, protocol ca67d897 and summary 0a0b8a7b retrieved for provenance (old Cathedral CI FAIL run 47070632953, unrelated to this report; no change to old gates or registry). Older conversations not exhaustively recovered. L31 exact point parity obstruction remains intact; here investigate whether a spatially finite physically measurable charge detector is equally dark, and whether motion changes the law. No new phase fit or dimensional sweep.

Take precisely L31 O(2) field, psi_tt-psi_xx+psi+g|psi|²psi=0, g>=0, c=m=1, q=Im(conj psi psi_t), j=-Im(conj psi psi_x); q_t+j_x=0 follows by multiplying equation by conjugate psi and taking imaginary part. Energy and total Q conserved. For a receiver centered at a(t), with half-width R, its independently measurable signed angular momentum Q_R=int_(a-R)^(a+R) q dx satisfies the exact transport identity Q_R'=j(a-R)-j(a+R)+a'(q(a+R)-q(a-R)). This is not a material charge loss law; flux across a moving boundary matters. A finite aperture integrating q or |psi|² differs from coherently averaging complex displacement, which vanishes by odd parity for any symmetric aperture.

Exact free control: take real Schwartz f, psi0=f, psi_t0=i b f with b>0; Fourier convention F(k)=int f(x)e^(-ikx)dx, omega=sqrt(1+k²). Solution is integral [a_+(k)e^(it omega)+a_-(k)e^(-it omega)]e^(ikx)dk/(2pi), a_±=(1±b/omega)F/2. If f is odd, F(k)=-ik M1+O(k³), M1=int x f(x)dx. At fixed bounded x the odd Fourier term integrates to zero; first even term is x M1 k² from e^(ikx). Quadratic stationary phase at k=0 gives integral k² exp(±it k²/2)dk/(2pi) ~ (±i)e^(±i pi/4)/(sqrt(2pi)t^(3/2)); nonstationary tails integrate by parts. Thus psi=t^(-3/2)x M1/sqrt(2pi) [(1+b)i exp(i(t+pi/4))/2 -(1-b)i exp(-i(t+pi/4))/2]+O(t^(-5/2)), uniformly for bounded x. Differentiating the Fourier integral gives corresponding leading psi_t with factors ±i, so the interference terms in q have zero imaginary part. Hence

    Q_R(t) = (b M1²/(2pi)) (2R³/3) t^(-3) + O(t^(-4))       (fixed a=0, M1!=0).

By contrast real even f with M0=int f!=0 has Q_R(t)=(b M0²/(2pi))2R t^(-1)+O(t^(-2)). These are continuous-space asymptotics, not a statement about exact lattice dispersion at arbitrarily long times. Cycle-averaged local squared displacement shares these powers (leading coefficient obtained by replacing b by (1+b²)/2); the cycle-averaged polarization tensor psi² similarly scales with the corresponding power, but was not measured in the experiment below. At fixed v=a'(t), |v|<1, stationary points k=∓v/sqrt(1-v²), nondegenerate curvature omega^(-3). For real f, |F(k)|=|F(-k)|; difference of the two branch squared amplitudes times omega equals b|F(k)|². Therefore for a(t)=vt, fixed R, Q_R(t) ~ 2R b omega_v³ |F(v omega_v)|²/(2pi t), omega_v=(1-v²)^(-1/2), provided F(v omega_v)!=0. A finite aperture at rest can be asymptotically much darker than an otherwise identical moving receiver without changing total Q. At a Fourier node this leading moving-ray signal vanishes too. No logarithmic frequency selection follows. Units: in dimensionful coordinates time powers apply to dimensionless mt, spatial lengths in c/m units; q carries angular momentum density units, detector readings integrate over physical length. These asymptotics require free evolution; nonlinear continuation of exponent is an experimental hypothesis only.

Executed local NumPy split-step continuous-lattice model, same as L31, periodic box 1500, dx=.2, dt=2pi/128, duration 200pi; refined dx=.1, dt=2pi/256. Odd/even initial superposition of two width-4 Gaussians at ±10, b=.45, Q=.25 exactly normalized; seeded odd control multiplies initial data by a real even random cosine modulation (seed 321). g=0 free power-law control, g=1 others. Charge and squared displacement measured by direct sums in fixed |x|<=4, |x|<=8, moving |x-.15t|<=4; charge fraction in |x|<=.30t measured without absolute value. Eight samples per carrier cycle, regress logarithms of cycle-averaged positive measured integrals on log t for t>=350. Gaussian and lattice tails preclude exact continuum finite-propagation assertion. No primes, zeta, or target frequencies in dynamics. Command OPENBLAS_NUM_THREADS=1 python aperture.py exit 0, NumPy 2.3.5 / SciPy 1.17.0 environment (SciPy not needed in script). Results:

| preparation | charge slopes R4,R8,moving | squared-displacement slopes R4,R8,moving | final expanding-cone Q/Qtotal |
|---|---|---|---:|
| odd nonlinear | -2.81358,-2.78907,-1.04747 | -2.76151,-2.73438,-1.05783 | .935202 |
| odd free | -2.99832,-2.98552,-.98863 | -3.00067,-2.98782,-.99920 | .944409 |
| even nonlinear | -1.05829,-1.04996,-.68416 | -1.08173,-1.07477,-.59309 | .856507 |
| seeded odd nonlinear | -2.81150,-2.78631,-1.04733 | -2.75862,-2.73073,-1.05813 | .948270 |
| odd refined | -2.81380,-2.78948,-1.04747 | -2.76177,-2.73484,-1.05786 | .935180 |

Odd-free discrete aperture coefficient medians t³ Q_R=5233.4881,40146.1522 vs sampled continuum predictions 5191.5392,40049.0164 (aperture edge sums not continuum exact). Odd nonlinear medians 6402.0046,48663.0102 vs free predictions at same preparation; refined 6173.6327,47780.5045 vs own discrete free predictions 5006.1271,39316.4124 (different aperture endpoints at two grid spacings; slopes are robust, raw coefficients should not be equated). Entire odd center exactly zero to printed precision; even center peak .164704. Max energy relative drift 2.71e-5, refined 6.78e-6; max charge relative drift 1.53e-12. Max absolute slope refinement difference .000464. All predeclared checks completed, including free odd coefficients within 20%, free exponent within .2, odd nonlinear fixed-aperture exponents within .35 of -3, even within .35 of -1, odd moving exponent within .35 of -1 and expanding-cone signed charge fraction >.5. No additional fitting attempt. Nonlinear exponents remain measurably distinct from exact free limits; do not promote to a nonlinear asymptotic theorem. Moving even control not near -1 in this window, consistent with possible near-node/transient; no assertion made for it. Regional current balance and tensor phase not numerically recorded in this run, so no claim of a new rotation measurement or numerical verification of transport identity. No CI replay or physical lab validation.

Falsifiable physical discriminator: in calibrated gapped two-polarization guide, monitor finite-window angular momentum and displacement power at the symmetry center, at a translating aperture of the same physical width, and in a widening cone. In the linear odd preparation, compare fixed receiver decay t^-3 to moving t^-1 at a nonnode, measure M1 and Fourier component independently. Lossless model permits recovery of most charge in expanding aperture even as center signal decays faster. A common t^-1 law at the exactly odd fixed receiver in the free asymptotic regime, with independently controlled symmetry, would falsify this detector model. Imperfect parity introduces an even t^-1 contribution, finite bandwidth and boundaries may dominate, and nonlinear coefficients require separate analysis. This is a scoped conventional dispersive result, not a new fundamental law or RH evidence. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact free asymptotic and executed finite model comparison; nonlinear asymptotic and arithmetic link remain OPEN.

RESUME HERE: manager should distinguish coherent displacement, finite-window quadratic charge, and expanding-cone charge. Retire detector motion as sufficient arithmetic selector: it can recover charge without fixing a log-phase spectral residue. The next genuinely different question is whether an expanding, physically calibrated detector has a nonvanishing *coherent polarization* residue after ray-dependent logarithmic rotations, with the predicted distinction between single-ray and integrated readouts; use actual native tensor and flux, not another point-aperture slope regression. No user notification warranted.
 
### Executed reproduction

```python
import numpy as np

def run(name, parity, g, dx=.2, steps=128, cycles=100, random=False):
    L=1500.; n=round(L/dx); x=(np.arange(n)-n//2)*dx
    dt=2*np.pi/steps; c=np.cos(dt); s=np.sin(dt); b=.45; Q0=.25
    left=np.exp(-(x+10)**2/32); right=np.exp(-(x-10)**2/32)
    u=(left-right if parity=='odd' else left+right).astype(complex)
    if random:
        rng=np.random.default_rng(321)
        u*=1+sum(rng.uniform(-.15,.15)*np.cos(j*x/5) for j in range(1,5))
    u*=np.sqrt(Q0/(b*dx*np.sum(abs(u)**2))); p=1j*b*u
    m0=dx*np.sum(u).real; m1=dx*np.sum(x*u).real
    masks=[abs(x)<=4,abs(x)<=8]; j=n//2
    free=[b/(2*np.pi)*dx*np.sum(mask*(m1*x if parity=='odd' else m0)**2) for mask in masks]
    rows=[]
    def acc(u): return (np.roll(u,1)+np.roll(u,-1)-2*u)/dx**2-g*abs(u)**2*u
    def obs(t):
        q=np.imag(np.conj(u)*p); den=abs(u)**2
        E=dx*np.sum((abs(p)**2+den+abs(np.roll(u,-1)-u)**2/dx**2)/2+g*den**2/4)
        mov=abs(x-.15*t)<=4; cone=abs(x)<=.30*t
        rows.append([t,E,dx*np.sum(q),*[dx*np.sum(q[m]) for m in masks],dx*np.sum(q[mov]),dx*np.sum(q[cone]),*[dx*np.sum(den[m]) for m in masks],dx*np.sum(den[mov]),abs(u[j])])
    obs(0.)
    for k in range(1,steps*cycles+1):
        p+=dt/2*acc(u); u,p=c*u+s*p,c*p-s*u; p+=dt/2*acc(u)
        if k%(steps//8)==0: obs(k*dt)
    R=np.array(rows); t=R[8::8,0]; Y=np.array([R[k-7:k+1,3:10].mean(axis=0) for k in range(8,len(R),8)])
    cut=t>=350; tt=t[cut]; yy=Y[cut]
    # q positivity measured in selected apertures, not assumed locally
    assert np.all(yy[:,[0,1,2,4,5,6]]>0)
    slopes=np.array([np.polyfit(np.log(tt),np.log(yy[:,i]),1)[0] for i in [0,1,2,4,5,6]])
    pred_power=3 if parity=='odd' else 1
    coeff=np.median(yy[:,:2]*tt[:,None]**pred_power,axis=0)
    ed=max(abs(R[:,1]/R[0,1]-1)); qd=max(abs(R[:,2]/Q0-1))
    print(name,'slopes q/amp',slopes,'q coeff',coeff,'free',free,'cone frac',Y[-1,3]/Q0,'center peak',max(R[:,-1]),'E,Q drift',ed,qd,flush=True)
    assert ed<.002 and qd<1e-9
    if parity=='odd': assert max(R[:,-1])<1e-10
    return slopes, coeff/np.array(free), Y[-1,3]/Q0

if __name__=='__main__':
    a=run('odd nonlinear','odd',1.)
    b=run('odd free','odd',0.)
    c=run('even nonlinear','even',1.)
    d=run('seeded odd nonlinear','odd',1.,random=True)
    e=run('odd refined','odd',1.,dx=.1,steps=256)
    print('refinement',a[0]-e[0],flush=True)
    assert max(abs(b[0][:2]+3))<.2 and max(abs(b[1]-1))<.2
    assert max(abs(a[0]-e[0]))<.04
    assert max(abs(a[0][:2]+3))<.35 and max(abs(d[0][:2]+3))<.35
    assert max(abs(c[0][:2]+1))<.35
    assert abs(a[0][2]+1)<.35 and a[2]>.5

```


## L33. Expanding proper-time aperture retains Noether charge but shears coherent polarization

Manager P-M40 BOARD blob d1ba6f1528297c051a4b46eb5f1c80f15999f61c; AGENTS 8db0201d; L32 blob b320003fc8257542a77408ad29353f99e93d3c2b, commit f6df33c119fd0d7fc6ff018818adc6821532850b. Relevant continuity, state and protocol retrieved (61459cfd, 9ae17501, ca67d897), old log f75c47f2; independent Cathedral orchestrator summary blob 82815c4f run 47079726700 was PASS at retrieval, not CI evidence for this experiment. Earlier full transcripts and auxiliary specialist records not exhaustive. Follow L32 resume and manager's detector/charge handoff. L30 local ellipse orientation and L31 exact central dark node are prior; no point detector slope sweep here.

### Physical mechanism and scope

Same physical dimensionless reciprocal O(2) massive wave psi_tt-psi_xx+psi+g|psi|²psi=0, g>=0, with positive conserved energy and Q=integral Im(conj psi psi_t)dx. Natural forward cone coordinates tau=sqrt(t²-x²), eta=atanh(x/t), V=sqrt(tau)psi. Exactly

    V_tau_tau+V+g|V|² V/tau+(V/4 - V_eta_eta)/tau²=0,
    q_h = Im(conj V V_tau),
    J_h = -tau^(-2) Im(conj V V_eta),
    partial_tau q_h + partial_eta J_h = 0.

In lab field variables q_h=tau Im(conj psi(cosh(eta)psi_t+sinh(eta)psi_x)), J_h=-Im(conj psi(sinh(eta)psi_t+cosh(eta)psi_x)). Integrating over fixed rapidity interval I gives exactly derivative of Q_I equal to J_h(left)-J_h(right). Charge on this proper-time hypersurface has induced length element tau d eta; hence q_h is its physical charge per rapidity, not a freely chosen weighting. In physical units tau measured in inverse gap units and eta dimensionless, allowing known wave speed/gap calibration. The tensor of interest is the normal-period mean of V², integrated over I, not displacement squared after spatial summation. Equivalent to integrated physical complex anisotropy psi² of the polarization covariance on an expanding array, with synchronized normal clocks and measure d ell=tau d eta. Independent quadrature of the slow tensor is (V²+V_tau²)/2, agreeing to leading order for harmonic carrier. Neither is the charge and neither is necessarily conserved.

Use L30 leading normal form under a regular profile assumption: write V=A exp(i tau)+B exp(-i tau), T=log(tau/tau0). Then A_T=ig(|A|²+2|B|²)A/2, B_T=-ig(2|A|²+|B|²)B/2. Hence q_inf=|A|²-|B|², fixed in this leading reduced system, and the complex slow polarization 2AB evolves as m(eta,T)=m(eta,0) exp(-ig q_inf(eta)T/2). This is the same local measured coefficient as L30, now with different frequencies at different rapidities. Exact hyperbolic PDE does not itself assert uniform convergence to this form. Conditional on the leading representation with L1(I) remainder o(1), the integrated tensor is the Fourier-Stieltjes transform of the finite complex measure obtained by pushing m(eta,0)d eta forward by lambda(eta)=-g q_inf(eta)/2. If g>0 and q_inf is piecewise C1 with finitely many monotone intervals on which q_inf' never vanishes in the interior (isolated stationary endpoints permitted), change of variable on each interval gives an integrable pushforward density: its L1 norm is bounded by ||m||_1. Riemann-Lebesgue then gives integrated tensor o(1), even though each ray can have a persistent local log-time tensor and nonzero charge. Nondegenerate stationary points of a smooth q profile give ordinary T^-1/2 stationary-phase contributions when the amplitude is smooth, with endpoint contributions as appropriate. A discrete frequency contribution instead requires a positive-measure level set of q_inf with nonzero integral of the complex amplitude on that set; a constant-charge plateau is one possibility, not enforced by total Q. The statement is conditional, not a theorem that the nonlinear PDE necessarily has such a profile or that the integrated signal has exactly this asymptotic decay. In particular, finite observation windows cannot distinguish an arbitrarily narrow continuum line from an atom. Nor does an atom at a continuously adjustable q select a zeta frequency.

### Executed physical-model discrimination

Native local lattice split-step as L31/L32 (no zeta, prime or golden parameters). Periodic length 1800, dx=.2, dt=2pi/128; refinement dx=.1 and dt=2pi/256. Odd/even width-4 Gaussians launched at ±10, initial psi_t=i .45 psi, normalized independently to Q=1; g=1 nonlinear, g=0 free control. Seeded random even perturbation of initial shape uses seed 321. Sample 169 rapidities on [-.42,.42], tau from 24pi to 190pi, 12 equally spaced samples per unit carrier cycle; maximum lab time about 650. Use linear interpolation in lab time/space of displacement, velocity and centered spatial derivative. Actual proper-time derivative includes both lab-time and spatial derivatives, not just moving point lab sampling. Integrate measured q_h and J_h to check the exact transport law; leading normal form prediction uses independently measured early charge profile averaged for tau in [180,220] and one early tensor at nearest tau=200, predicts tensor at nearest tau=560 with no late fitting. Compare static tensor prediction and free control. Coherence C=|integral m|/integral |m|, direct cycle average, is a normalized phasor contrast, not energy or charge fraction. The latter is measured separately.

Command OPENBLAS_NUM_THREADS=1 python ray_coherence.py, first full five-case run exit 0. Additional phase-only diagnostics were then added without changing model, parameters, or earlier pass conditions; command OPENBLAS_NUM_THREADS=1 python -c 'from ray_coherence import run; run("phase-only nonlinear"); run("phase-only free",g=0.)' exit 0. Final source below includes this diagnostic (not separately printed in other three cases). Results:

| preparation | final Q_I/Q | C early, late | predicted C at target | actual C at target | local model L1 error, static L1 error |
|---|---:|---|---:|---:|---|
| even nonlinear | .948591 | .906657,.766674 | .724163 | .767473 | .276197,.870169 |
| odd nonlinear | .922701 | .945960,.874653 | .846945 | .875124 | .285555,.840511 |
| even linear | .993681 | .999966,.999995 | .999965 | .999995 | .031675,.031675 |
| seeded even nonlinear | .963676 | .892868,.731710 | .684519 | .732627 | .300234,.902871 |
| even refined | .948695 | .906730,.766762 | .724218 | .767564 | .276230,.870219 |

L1 errors mean integral |pred-actual|/integral |actual|, not fit confidence. Relative L2 charge-profile variation early-to-target .139157,.104233,.032880,.148051,.139181 respectively, so the frozen profile remains an approximate calibration only. Late mean relative L1 discrepancy of direct tensor and independent quadrature .002951,.004089,.000165,.002943,.002956. Max normalized sampled cone charge balance residual .000161, even refined .00003535. Max global energy drift 5.42e-5, refined 1.36e-5; total charge drift <=1.59e-12. Refined even max absolute difference over returned metrics .000114. All executed assertions terminated successfully. No phase fitting or late calibration was used for the local model.

To distinguish phase shear from redistribution of tensor magnitude or a common global rotation, freeze early nonzero bright-ray weights w=|m_i| (exclude rays below 15% of maximum or late near-zero tensor), calculate unit phasors exp(i arg(m_k conj m_i)); measured weighted increment coherence is .963086 nonlinear vs .999995 free, whereas early-charge-based prediction .936333 vs 1. The optimal single common phase has exact weighted chord RMS sqrt(2-2|integral w exp(i delta)/integral w|); even nonlinear observed .271713, while early-profile local prediction RMS .213993. Free control common and local RMS .003064. Thus measured relative phases themselves change in a profile-dependent way; the full-coherence loss is not just amplitude redistribution or global orientation. Local model improves this stronger phase-only control, though only moderately and is not quantitatively asymptotic. Bright-ray charge range .128712 to 2.467995 in even nonlinear, .077791 to 2.070523 odd, .101391 to 2.545652 seeded, indicating broad continuously differing local coefficients rather than a measured arithmetic atom. No continuum convergence theorem, uncertainty intervals, laboratory run, CI replay, or inference of long-time limiting coherence from these finite results.

Physical test: in calibrated gapped two-polarization guide, synchronize receiver records at fixed proper-time/rapidity surfaces (known propagation speed), measure both components and velocities, charge flux at edge rays, and cycle-average orientation tensor before spatial integration. Compare free limit, nonlinear response and seeded initial shape with matched total charge. A common log-phase shift would not change the phase-increment coherence under any fixed bright-ray weighting. Measured local charge predicts shear and differs from a single global rotation. Strong interaction, finite aperture, boundary reflections, clock synchronization, dispersion, anisotropy and losses must be calibrated separately. Retaining >90% charge did not retain full coherent tensor; no new fundamental physical law claimed. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact transport law, conditional spectral pushforward statement and executed scoped detector controls; nonlinear profile theorem and independent arithmetic link OPEN.

RESUME HERE: L30–33 have separated local rotation, point cancellation, charge recovery and coherent integration. Do not repeat generic packet scans or assert late coherence vanishing from finite data. Next only a distinct physical mechanism generating a genuinely protected local spectral measure/plateau from independently specified interacting dynamics; otherwise ask manager via board to redirect this lane to new native dynamics. Not sufficient evidence for notification.

### Reproduction (local, final diagnostics included)

```python
import numpy as np

def run(name, parity='even', g=1., Q0=1., dx=.2, steps=128, seed=False, cycles=95):
    dt=2*np.pi/steps; c=np.cos(dt); s=np.sin(dt); b=.45
    L=1800.; N=round(L/dx); x=(np.arange(N)-N//2)*dx
    left=np.exp(-(x+10)**2/32); right=np.exp(-(x-10)**2/32)
    u=(left+(-1 if parity=='odd' else 1)*right).astype(complex)
    if seed:
        rng=np.random.default_rng(321); u*=1+sum(rng.uniform(-.15,.15)*np.cos(j*x/5) for j in range(1,5))
    u*=np.sqrt(Q0/(b*dx*np.sum(abs(u)**2))); p=1j*b*u
    eta=np.linspace(-.42,.42,169); C=np.cosh(eta); S=np.sinh(eta)
    # Simultaneous normal-time surfaces, not a lab-time average at moving points.
    nphase=12; tau=2*np.pi*(np.arange(12*nphase,cycles*nphase+1)/nphase)
    t=(tau[:,None]*C).ravel(); xx=(tau[:,None]*S).ravel()
    ii=np.floor(xx/dx+N//2).astype(int); frac=xx/dx+N//2-ii
    jj=np.floor(t/dt).astype(int); frac_t=t/dt-jj
    order=np.argsort(jj); jjs=jj[order]; bounds=np.searchsorted(jjs,np.arange(jjs[-1]+2))
    vals=np.empty((len(t),3),complex)
    def sample(u,p,a):
        k=ii[a]; f=frac[a]
        interp=lambda v:(1-f)*v[k]+f*v[k+1]
        ux=((1-f)*(u[k+1]-u[k-1])+f*(u[k+2]-u[k]))/(2*dx)
        return np.array([interp(u),interp(p),ux]).T
    def acc(u): return (np.roll(u,1)+np.roll(u,-1)-2*u)/dx**2-g*abs(u)**2*u
    def energy(u,p):return dx*np.sum((abs(p)**2+abs(u)**2+abs(np.roll(u,-1)-u)**2/dx**2)/2+g*abs(u)**4/4)
    E0=energy(u,p); ed=qd=0.
    for j in range(jjs[-1]+1):
        a=order[bounds[j]:bounds[j+1]]
        if len(a): old=sample(u,p,a)
        p+=dt/2*acc(u); u,p=c*u+s*p,c*p-s*u; p+=dt/2*acc(u)
        if len(a): vals[a]=(1-frac_t[a,None])*old+frac_t[a,None]*sample(u,p,a)
        if j%steps==0 or j==jjs[-1]:
            ed=max(ed,abs(energy(u,p)/E0-1)); qd=max(qd,abs(dx*np.sum(np.imag(np.conj(u)*p))/Q0-1))
    U,P,X=vals.reshape(len(tau),len(eta),3).transpose(2,0,1)
    V=np.sqrt(tau[:,None])*U; D=np.sqrt(tau[:,None])*(C*P+S*X)+U/(2*np.sqrt(tau[:,None]))
    q=np.imag(np.conj(V)*D); flux=-np.imag(np.conj(U)*(S*P+C*X))
    integrate=lambda z:np.trapezoid(z,eta,axis=-1)
    Q=integrate(q); flow=flux[:,0]-flux[:,-1]
    qbal=np.max(abs(Q-Q[0]-np.r_[0,np.cumsum((flow[1:]+flow[:-1])*np.diff(tau)/2)]))/Q0
    # Direct physical cycle-average of the tensor V^2 and independent quadrature.
    jj=np.arange(nphase-1,len(tau),nphase); tt=tau[jj]-np.pi*(nphase-1)/nphase
    avg=lambda z:np.array([z[k-nphase+1:k+1].mean(axis=0) for k in jj])
    tensor=avg(V**2); quad=avg((V**2+D**2)/2); qq=avg(q)
    coh=lambda z:abs(integrate(z))/integrate(abs(z))
    early=(tt>=180)&(tt<=220); late=tt>=tt[-1]-60
    i=np.argmin(abs(tt-200)); k=np.argmin(abs(tt-560))
    qbase=qq[early].mean(axis=0); T=np.log(tt[k]/tt[i])
    pred=tensor[i]*np.exp(-.5j*g*qbase*T)
    # This prediction is calibrated only on early measured q and tensor, no late fit.
    err=integrate(abs(tensor[k]-pred))/integrate(abs(tensor[k]))
    staticerr=integrate(abs(tensor[k]-tensor[i]))/integrate(abs(tensor[k]))
    qt=integrate(abs(tensor-quad))/integrate(abs(tensor))
    qvar=np.sqrt(integrate((qq[k]-qbase)**2)/integrate(qbase**2))
    c0=coh(tensor[early]).mean(); c1=coh(tensor[late]).mean()
    # Resolve local tensor phases only in bright rays, no phase unwrap at nodes.
    bright=abs(tensor[i])>.15*np.max(abs(tensor[i]));
    w=abs(tensor[i])*bright*(abs(tensor[k])>1e-12)
    phase=np.exp(1j*np.angle(tensor[k]*np.conj(tensor[i])))
    phase_pred=np.exp(-.5j*g*qbase*T)
    phmean=integrate(w*phase)/integrate(w)
    phpred=integrate(w*phase_pred)/integrate(w)
    err_common=np.sqrt(max(0.,2-2*abs(phmean)))
    err_local=np.sqrt(max(0.,2-2*(integrate(w*phase*np.conj(phase_pred))/integrate(w)).real))
    print(name,'increment coherence observed/pred',abs(phmean),abs(phpred),'phase RMS best common/local',err_common,err_local,flush=True)
    print(name,'Qcone',Q[-1]/Q0,'coherence',c0,c1,'pred_coh',coh(pred),'actual_coh',coh(tensor[k]),'prediction L1',err,staticerr,'profile q drift',qvar,'quadrature err',qt[late].mean(),'flux residual',qbal,'conservation',ed,qd,'q_range_bright',qbase[bright].min(),qbase[bright].max(),flush=True)
    assert ed<.002 and qd<1e-9 and qbal<.04 and qt[late].mean()<.12
    return np.array([c0,c1,coh(pred),coh(tensor[k]),err,staticerr,qvar,qbal,Q[-1]/Q0])

if __name__=='__main__':
    a=run('even nonlinear')
    b=run('odd nonlinear',parity='odd')
    c=run('even linear',g=0.)
    d=run('seeded even nonlinear',seed=True)
    e=run('even refined',dx=.1,steps=256)
    print('difference refined',a-e,flush=True)
    assert np.max(abs(a-e))<.04

```



## L34 — 2026-12-05: proper-time velocity inversion refocuses logarithmic polarization shear, but charge reversal alone does not

Manager handoff P-M89, BOARD blob 75a45667618b9fd9f3d0d49a4c7a99db4d847e44; prior L33 blob 0e476ebd87746c21000fd1d377efcd4565ff0b76. AGENTS a45bff80, state 91e1c96f, old queue/log 4fccb595, protocol ca67d897, continuity 61459cfd, Cathedral summary b1988e6a run 47512948877 retrieved (unrelated old CI, not evidence for L34). Targeted prior context search recovered Dec 2 RH_why_echoes_cancel.pdf and RH_echo_interference.pdf descriptions: arithmetic echo sign and interference are relevant conceptual antecedents, but no direct physical velocity-inversion result recovered; PS64 concerns boundary echoes, SC57 aperture cancellation. No full PDFs or complete historic transcripts independently checked here. No old project edits. L30–L33 already establish local chirality-dependent normal form and finite observed coherence loss; L34 asks whether physical dephasing is reversible and whether a measured charge sign alone is enough. Distinct intervention, not another aperture slope.

### Model, exact balance, prediction

Use same reciprocal massive O(2) wave with repulsive quartic potential, dimensionless mass gap and wave speed one. This time prepare data on a proper-time hypersurface of an expanding periodic rapidity interval eta in [-pi,pi], an ideal Milne-circle model (not a compact packet on the full Minkowski line and not a real apparatus). V=sqrt(tau) psi, D=V_tau. Exact transformed equation:
V_tau_tau+V+g|V|²V/tau+(V/4-V_eta_eta)/tau²=0.
q=Im(conj V D), q_tau=partial_eta[tau^-2 Im(conj V V_eta)]; total Q=integral q d eta is constant between pulses on periodic domain. Discrete conservative nearest-neighbor Laplacian has exact telescoping counterpart. Per-rapidity rescaled Hamiltonian H = integral (|D|²+|V|²)/2 + g|V|⁴/(4tau) + (|V_eta|²+|V|²/4)/(2tau²) d eta, and
H'=-integral [g|V|⁴/(4tau²)+(|V_eta|²+|V|²/4)/tau³] d eta.
Physical normal-frame slice energy E_N instead replaces |D|² by |D-V/(2tau)|² and omits V/4 term in gradient potential. E_N not asserted conserved during expansion; it is exactly unchanged by the instantaneous normal-velocity reversal psi_tau -> -psi_tau, i.e. D -> -D+V/tau, V fixed. This operation exactly flips q and Q. It requires synchronized external intervention; no autonomous implementation or net angular-momentum conservation including controller claimed. Compare internal reflection (V,D)->(conj V,conj D), also flips q and preserves E_N, but conjugates polarization and commutes with the dynamics.

Physical tensor quadrature m=(V²+D²)/2 equals 2AB exactly under instantaneous A=(V-iD)e^-i tau/2, B=(V+iD)e^i tau/2. It agrees to leading order with carrier-cycle mean V²; here measure quadrature directly (not full wave-cycle averages). q=|A|²-|B|² exactly. Leading normal form in T=log(tau/tau0) gives m_T=-ig q m/2, q_T=0. In fixed finite periodic lattice this approximation is justified for tau0->infinity on a bounded log-time interval with uniformly bounded initial V,D: H positive and decreasing bounds amplitudes, gradients bounded by fixed lattice operator norm, resonant cubic terms give the stated slow equations, nonresonant terms contain e^(ik tau), k nonzero integer. In the tau-variable interaction picture A',B'=O(1/tau); for each oscillatory integral int e^(ik tau) P(A,B)/tau d tau, integration by parts gives endpoint O(1/tau0) and integral bounded by int O(tau^-2), hence O(1/tau0); the spatial and V/4 terms are absolutely integrable with same bound. Gronwall over finite log-duration gives O(1/tau0) trajectory difference from averaged equations. Constants depend on fixed lattice size, amplitude, g, log interval; no uniform PDE limit claimed. Reversal at tau1 changes m by O(1/tau1) and interchanges signed carrier occupations in averaged description (A_new=e^-2i tau1 B + O(1/tau1), B_new=e^2i tau1 A + O(1/tau1)). Thus for arbitrary measured initial profile q0, m0, the leading echo is

m(tau2)=m0 exp[-ig q0 log(tau1²/(tau0 tau2))/2]+O(1/tau0).

Prediction: equal logarithmic durations refocus even a nonconstant profile, at tau2=tau1²/tau0 (not equal elapsed physical duration). Reflection alone yields conjugate of the no-pulse signal and does not refocus, despite exactly the same total charge flip. For initially real nonnegative tensor m0, define normalized intensity-weighted probability weights proportional to m0. Coherence C=|integral m|/integral |m| near echo obeys C=1-g² Var_weighted(q0) Delta²/8+O(Delta^4)+O(1/tau0), Delta=log(tau1²/(tau0 tau2)); follows expanding squared modulus of characteristic function (independent weighted variance, finite moments). This gives a detuned timing/width prediction, not measured in this run. Ordinary linear wave g=0 has no such nonlinear echo contrast. Both timing and width are material/preparation dependent except the geometric midpoint for this specific marginal law; no zeta amplitudes, primes or target frequencies enter. This is refocusing of local shear, not spontaneous universal phase synchronization.

### Executed controls and limitations

NumPy 2.3.5, local command OPENBLAS_NUM_THREADS=1 python echo_logtime.py. Seven runs, 96 sites periodic eta, dt=1/16, tau0=128, tau1=512, tau2=2048, g=1 nonlinear and g=0 linear; 192 sites, dt=1/32 refinement. All preparations mean q=1.5, V=sqrt(3(1+.7 cos eta)), D=.5i V; seeded random control uses randomly phased five spatial Fourier components normalized to maximum modulation .7 (seed 341205), not a named Cathedral operator or arithmetic source. Measured direct tensor coherence, relative mean absolute tensor error against initial tensor and predeclared normal-form prediction; energy balance integrated explicitly including pulse jump in H; E_N pulse equality checked. Exact pulse map implemented at specified proper time, not fitted.

| case | midpoint C | final C | final normal-form relative L1 error | final return relative L1 error |
|---|---:|---:|---:|---:|
| velocity reversal | .9070720 | .9999854 | .0214177 | .0214177 |
| no pulse | .9070720 | .6708362 | .0279424 | 1.7610300 |
| reflection charge reversal | .9070720 | .6708362 | .0279424 | 1.7610300 |
| linear reversal | ~1 | ~1 | .0032655 | .0032655 |
| seeded reversal | .9546916 | .9999965 | .0152395 | .0152395 |
| seeded no pulse | .9546916 | .8358849 | .0535118 | 1.7318465 |
| refined reversal | .9070764 | .9999853 | .0214466 | .0214466 |

Maximum total charge relative drift 4.21e-12 between prescribed flips; maximum rescaled Hamiltonian ledger relative residual 1.745e-5 (refinement 4.363e-6), pulse normal-frame energy discrepancy printed 0 for every case. Midpoint normal-form errors .0221713 deterministic and .0268536 seeded; final RMS per-site charge profile change .001604 reversible case versus .005014 no-pulse, seeded .014587 and .044172. Refined four-metric maximum absolute change 2.889e-5.

IMPORTANT actual process exit 1: all seven integrations and internal conservation assertions completed, but the predeclared joint discrimination assertion required unpulsed/reflection C<.6 whereas actual .670836; also the separately specified seeded difference >.2 is not met (.164112), although the latter line was not reached. No relaxed or post-hoc substituted tolerances; retain exact failed script. Strong finite echo contrast and close initial-tensor return observed, but the strict acceptance test failed. No CI replay or lab measurement. Model is an engineered initial-value and pulse protocol, not evidence for autonomous arithmetic law. The averaging conclusion is scoped finite-lattice asymptotic (CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING); numerical strict discrimination INCONCLUSIVE. P1/G1 remain OPEN.

Laboratory discriminator: expanding reciprocal two-polarization guide with calibrated proper-time-equivalent rate and local quadrature/resolved angular momentum. Prepare nonuniform density, measure m0 and q0 independently, invert local normal velocities at midpoint on synchronized slice while monitoring controller impulse/work. Measure echo location and contrast versus detuned pulse/receiver time, compare equal-charge internal reflection and linear control. A genuine local log-time phase has midpoint geometric in calibrated proper time, unlike ordinary constant-rate dephasing which has arithmetic midpoint; width prediction uses independently measured charge variance. Synchronization imperfections, finite-size propagation, nonquartic terms and controller forces can distort it. No laboratory implementation established.

RESUME HERE: manager should distinguish reversible shear from loss of Noether charge and from automatic synchronization. L34 is not universal arithmetic selection; do not repeat identical echo runs or retune failed acceptance. Next distinct question: whether a fully autonomous reciprocal interaction can produce the equivalent occupation swap with no external synchronized pulse and while explicitly accounting for controller angular momentum, or a proof of obstruction in a concrete closed model. No user notification warranted.

### Exact executed script (including failed original assertion)

```python
import numpy as np

# Dimensionless massive O(2) field in a periodic rapidity interval [-pi,pi].
# Exact transformed PDE: V''+V+g|V|²V/tau+(V/4-V_etaeta)/tau²=0.
def run(label, pulse, g=1., random=False, n=96, dt=1/16):
    eta=np.arange(n)*2*np.pi/n-np.pi
    h=2*np.pi/n
    tau0, tau1, tau2=128.,512.,2048.
    if random:
        rng=np.random.default_rng(341205)
        mod=sum(rng.uniform(-1,1)*np.cos(j*eta+rng.uniform(0,2*np.pi)) for j in range(1,6))
        mod=.7*mod/max(abs(mod))
    else: mod=.7*np.cos(eta)
    V=np.sqrt(3*(1+mod)).astype(complex)
    D=.5j*V
    c,s=np.cos(dt),np.sin(dt)
    def lap(v): return (np.roll(v,1)+np.roll(v,-1)-2*v)/h**2
    def acc(v,t): return -g*abs(v)**2*v/t+(lap(v)-v/4)/t**2
    def obs(v,d,t):
        q=np.imag(np.conj(v)*d)
        m=(v*v+d*d)/2
        grad=abs(np.roll(v,-1)-v)**2/h**2
        hamilton=np.mean((abs(d)**2+abs(v)**2)/2+g*abs(v)**4/(4*t)+(grad+abs(v)**2/4)/(2*t*t))
        loss=np.mean(g*abs(v)**4/(4*t*t)+(grad+abs(v)**2/4)/t**3)
        physical=np.mean((abs(d-v/(2*t))**2+abs(v)**2+grad/t**2)/2+g*abs(v)**4/(4*t))
        return q,m,hamilton,loss,physical
    coherence=lambda m: abs(np.mean(m))/np.mean(abs(m))
    q0,m0,H0,prev_loss,E0=obs(V,D,tau0)
    qref=np.mean(q0); errQ=errH=0.; ledger=H0
    echo=np.exp(-.5j*g*q0*np.log(tau1/tau0))
    first=None; pulseerr=0.
    for k in range(1,round((tau2-tau0)/dt)+1):
        t=tau0+(k-1)*dt
        D+=dt/2*acc(V,t)
        V,D=c*V+s*D,c*D-s*V
        t+=dt
        D+=dt/2*acc(V,t)
        q,m,H,loss,E=obs(V,D,t)
        ledger-=dt*(loss+prev_loss)/2
        prev_loss=loss
        errH=max(errH,abs(H-ledger)/H0)
        errQ=max(errQ,abs(np.mean(q)-qref)/abs(np.mean(q0)))
        if t==tau1:
            first=(coherence(m),np.mean(abs(m-m0*echo))/np.mean(abs(m0)))
            if pulse=='reverse': D=-D+V/t # reverse physical normal velocity exactly
            elif pulse=='conjugate': V,D=V.conj(),D.conj()
            q,m,Hnew,prev_loss,Enew=obs(V,D,t)
            pulseerr=abs(Enew-E)/E
            ledger+=Hnew-H
            if pulse!='none': qref=-qref
    q,m,H,loss,E=obs(V,D,tau2)
    pred=m0 if pulse=='reverse' else (m0*echo**2 if pulse=='none' else np.conj(m0*echo**2))
    residual=np.mean(abs(m-pred))/np.mean(abs(m0))
    recovery=np.mean(abs(m-m0))/np.mean(abs(m0))
    print(label,'mid coherence, prediction error',first,'end coherence',coherence(m),
          'end pred error',residual,'return error',recovery,'q profile change',
          np.sqrt(np.mean((q-(qref/np.mean(q0))*q0)**2)),
          'charge error',errQ,'energy ledger',errH,'pulse physical energy error',pulseerr,flush=True)
    assert errQ<1e-9 and errH<.002 and pulseerr<1e-12
    return np.array([first[0],coherence(m),residual,recovery])

if __name__=='__main__':
    a=run('physical velocity reversal','reverse')
    b=run('no pulse','none')
    c=run('charge reversal by reflection','conjugate')
    d=run('linear reversal','reverse',g=0.)
    e=run('seeded reversal','reverse',random=True)
    f=run('seeded no pulse','none',random=True)
    r=run('refined reversal','reverse',n=192,dt=1/32)
    print('refinement delta',r-a,flush=True)
    assert a[1]>.95 and a[3]<.15 and b[1]<.6 and c[1]<.6
    assert e[1]>.95 and e[3]<.15 and e[1]>f[1]+.2
    assert max(abs(r-a))<.02
```



## L35 — 2026-12-05: autonomous material exchange can reverse a channel's charge logarithmically, but not synchronize a nonuniform rapidity profile

Manager M90 BOARD ba6aae03acf2f806162f9ac55a3959e87dc2b005; resume L34 commit a04d6e12ee84a5c62b88ccf8ef4cfc9f4b24a899, blob ab9a51bea0316cd1db47d8ca490ce16286c01928. AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd fetched, Cathedral summary 4052a2cd run 47517554337 unrelated PASS at retrieval, not evidence for L35. Targeted BOARD/LOG_TIME search found L34 as the directly relevant occupation-swap handoff. L30–L33 local chirality and aperture shear, L34 externally synchronized velocity reversal and failed strict contrast assertion preserved unchanged. Previous session recovered Dec 2 prime echo/interference conversation descriptions and SC57/PS64, no full transcripts or exhaustive specialist archive retrieved this run. This tests distribution of charge exchange, not manager's common-pump gain mechanism or another aperture sweep.

### Model and exact balances

Consider two distinguishable massive complex displacement fields psi_1,psi_2 in flat forward-cone coordinates; dimensionless equal masses and propagation speeds one. Assume material with positive local potential g(|c|^4+|f|^4)/4, where c=(psi_1+psi_2)/sqrt(2), f=(psi_1-psi_2)/sqrt(2). In physical channel variables this is exactly g[(|psi_1|²+|psi_2|²)^2+4(Re(conj psi_1 psi_2))²]/8. This is a specified reciprocal quartic material, independent of arithmetic and without a tuned selected frequency; it is special (orthogonal transformation diagonalizes nonlinear material), not a claim about generic interacting media. The physical channel axes must be independently specified by detector/material, not selected after observing charge reversal. No prescribed pulse or external carrier phase modulation. Local underlying Lagrangian is time independent in Minkowski coordinates; periodic rapidity quotient is an ideal expanding geometry chosen for the experiment, not a dynamically solved gravitational background or a finite compact packet on infinite Minkowski line. No global Minkowski time-translation energy claimed on this quotient; local stress balance holds, rescaled Hamiltonian below includes exact expansion work.

Let C=sqrt(tau)c, iF=sqrt(tau)f in the invariant real/imaginary sector with real C,F. The autonomous physical equations in this representation give X''+X+g X³/tau+(X/4-X_eta_eta)/tau²=0 for X=C,F, prime denoting tau derivative. In physical readout V=(C+iF)/sqrt(2), U=(C-iF)/sqrt(2), opposite local charge densities q1=(CF'-FC')/2 and q2=-q1 exactly. These are charges of the individual physical channels, not the separately conserved normal-mode chirality (each zero). Local transfer is
q1'=partial_eta[(C F_eta-F C_eta)/(2 tau²)]+g CF(C²-F²)/(2 tau).
For a periodic rapidity domain, boundary contribution cancels and Q1 can change only via the independently calculable quartic torque, Q2 compensates identically. Total simultaneous O(2) charge is conserved by the full physical material; in the prepared sector it vanishes exactly pointwise. This is actual opposite-charge exchange across channel readouts, no missing external rotor, although inherited extra normal-mode symmetries restrict its interpretation. Exact rescaled energy H=sum_X integral [X'^2/2+X²/2+g X^4/(4tau)+(X_eta²+X²/4)/(2tau²)] d eta decreases at rate -sum_X integral [g X^4/(4tau²)+(X_eta²+X²/4)/tau³] d eta. The simulation tests this ledger, not fictitious constant H; independent torque integration not executed in this run.

### Independent logarithmic beat and scoped obstruction

Initial physical channels have same real displacement v(eta)>0 but opposite circular-motion tendency D_V=i b v, D_U=-i b v, 0<b<1; equivalently C0=sqrt(2)v, C0'=0, F0=0, F0'=sqrt(2)b v. These are initial data at tau0, not an imposed ongoing trajectory or target zeta frequency. In the isolated real cubic mode, averaging of the cubic force gives carrier shift (3g A²/8) log(tau/tau0) for leading real sinusoid amplitude A. This follows cos^3(theta)=(3cos(theta)+cos(3theta))/4, resonant balance 2 d theta/d tau = 3g A²/(4tau). Same finite-lattice averaging proof as L34: fixed finite grid, fixed T bounded, H bounds amplitudes, spatial/quarter corrections absolutely integrable O(1/tau0), integrate oscillatory interaction-picture terms by parts and apply Gronwall to obtain O(1/tau0) errors. Not uniform in continuum lattice spacing. Thus C≈sqrt(2)v cos(tau-tau0+alpha T), F≈sqrt(2)b v sin(tau-tau0+beta T), alpha=3g v²/4, beta=3g b² v²/4, T=log(tau/tau0). Reconstruct q from actual local Wronskian, cancel carrier sum terms:
q1(eta,T) = b v² cos[3g(1-b²)v² T/4]+O(1/tau0).
No special numerical constants, zeta or logarithmic eigenfrequencies inserted into physical equations. The logarithmic beat comes from differential nonlinear frequency pulling and geometric dilution. At nonzero homogeneous v, one can have an approximate complete occupation exchange at T*=4pi/[3g(1-b²)v²], followed by further exchange (not an isolated post-swap echo as in L34); geometric time ratio depends continuously on independently prepared density and material coupling. It is autonomous only in sense of no further interventions after preparation on prescribed expanding background. It does not refocus arbitrary pre-existing L34 phase patterns.

For continuum ideal leading profile, positive v² continuous nonconstant on a connected interval, q1/Q1(0) cannot equal -1 globally at ANY finite T: equality of weighted cos average to -1 requires cos(k v² T)=-1 everywhere by positivity and continuity, hence v² image lies in a discrete set, contradiction (T=0 trivial). If v² piecewise smooth with finitely many strictly monotone pieces and isolated stationary endpoints, charge-weighted pushforward has integrable density and average tends to zero as T→infinity. By continuity and tail decay, global infimum strictly greater than -1 for each fixed such profile; no uniform gap across arbitrarily small modulation. This is an obstruction to automatic complete occupation exchange in this profile-dependent leading model, not an impossibility theorem for arbitrary autonomous field couplings. Finite discrete grids can have different long recurrence behavior; no extrapolation from fixed-grid finite-T averaging to infinite T or continuum PDE uniformity. In particular for v²=d(1+a cos eta), 0<a<1, complete periodic aperture prediction
Q1(T)/Q1(0)=cos(z) J0(az)-a sin(z) J1(az), z=3g(1-b²)d T/4,
follows integrating weight (1+a cos eta) against cos(z+az cos eta); J0=(1/(2pi))int cos(x cos eta)d eta, J1=-J0'. At the homogeneous calibration z=pi, Q1/Q1(0)=-J0(a pi), continuously tunable, not a universal half threshold. Quadratic free g=0 retains charge to leading order; generic quintic force from positive |X|^6 potential has coefficient tau^-2 and hence integrable beat on late log windows, no O(1) exchange in limit tau0→infinity. This is a physically discriminating distinction between marginal quartic and generic higher power, not an arithmetic selector.

### Executed controlled experiment

NumPy 2.3.5, command OPENBLAS_NUM_THREADS=1 python autonomous_logswap.py, exit 0. Six finite-lattice tests, 96 periodic sites, dt=1/32, tau0=128, g=1 unless linear; same mean v²=3 and b=.5, hence mean initial q1=1.5, q2=-1.5. Uniform / sinusoidal a=.7 / seeded random five Fourier components (seed 351205, peak modulation .7) compared at tau=823.625, grid timing selected by mean-density prediction before integrating. Free and quintic controls under same sinusoidal preparation; refined n=192, dt=1/64. No fitted amplitude or phase. Reconstruct physical V,U and q1,q2 from full real carrier dynamics, not from beat formula; measure local relative mean absolute swap residual ||q1+q1(0)||_1/||q1(0)||_1, maximum in-window deviation from leading prediction (q constant for free/quintic), and exact discrete rescaled energy balance including expansion.

| preparation | final Q1/Q1(0) | predicted leading ratio | local swap residual | max in-window predicted q1 L1 error |
|---|---:|---:|---:|---:|
| uniform cubic | -1.00623307 | -1.00000000 | .00623307 | .01238550 |
| sinusoidal cubic | -.09554438 | -.11085373 | .90494291 | .02487410 |
| random cubic | -.55254713 | -.52718257 | .44923777 | .03652143 |
| sinusoidal free | 1.00000000 | 1 | 2.00000000 | .00000397 |
| sinusoidal quintic | .99098349 | 1 | 1.99098349 | .00904482 |
| sinusoidal refined | -.09554193 | -.11085373 | .90495697 | .02489359 |

Q2/Q1(0) exactly opposite in every run, max local charge sum zero (by invariant-sector reconstruction, not stringent general conservation test). Energy-ledger max relative residual 1.22309e-5 (refined 3.05727e-6); maximal change over all four reported metrics under refinement 1.950e-5. Small uniform overshoot beyond leading normalized -1 is finite normal-form amplitude drift, allowed by exact material energy; no false exact bound for full dynamics. All originally programmed checks passed, including uniform near swap, sinusoidal absence at same time, random imperfect swap, higher-power/free absence of substantial exchange, refinement. No CI replay or laboratory validation. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING: exact channel-transfer/expansion identities, fixed-grid finite-log asymptotic and numerical demonstration; continuum nonlinear asymptotic, full general charge sector, physical material realization and RH connection OPEN. No fundamental physical discovery claim.

Falsifiable discriminator: in reciprocal two-channel gapped guide with independently calibrated quartic normal-mode restoring energies, prepare equal displacements and opposite local normal velocities, with uniform versus measured nonuniform amplitude profiles. Monitor both angular-momentum readouts and local torque/flux, compare independently predicted log-beat rate to measured rate, and exchange contrast at same total initial channel charge. Compare quadratic guide and matched higher-order restoring potential. Homogeneous exchange time ratio depends on amplitude and calibrated coupling; nonuniform continuum leading profile has strictly imperfect collective reversal. The observed contrast need not indicate energy loss or arithmetic effects. Spatial boundaries, nonideal mode mixing, frequency detuning, evolving background and phase preparation can invalidate the special model. A complete swap across a smooth nonconstant profile under the specified leading regime would falsify it. 

RESUME HERE: manager distinguish autonomous exchange of compensated charge from autonomous echo/recovery of earlier physical tensor; L35 rules out synchronized swap by these decoupled nonlinear normal modes on generic nonuniform profiles, not the broader hypothesis. Next meaningful step is an actual non-diagonal material interaction between normal modes causing *frequency entrainment* rather than simple differential pulling, with exact transfer/coherence observable and no prescribed pulse. Avoid rerunning simple amplitude/coupling variation. No user notification.

### Exact executed script

```python
import numpy as np

# Dimensionless expanding Milne lattice with two complex physical channels
# and positive local potential quartic in their symmetric/antisymmetric modes.
# Prepared invariant sector: symmetric mode real C, antisymmetric mode iF.
def run(label, profile, power=3, g=1., n=96, dt=1/32, tau0=128.):
    eta=np.arange(n)*2*np.pi/n-np.pi
    h=2*np.pi/n
    b=.5
    if profile=='uniform': mod=np.zeros(n)
    elif profile=='cos': mod=.7*np.cos(eta)
    elif profile=='random':
        rng=np.random.default_rng(351205)
        mod=sum(rng.uniform(-1,1)*np.cos(j*eta+rng.uniform(0,2*np.pi)) for j in range(1,6))
        mod=.7*mod/max(abs(mod))
    else: raise ValueError(profile)
    v2=3*(1+mod)
    C=np.vstack([np.sqrt(2*v2),np.zeros(n)])
    D=np.vstack([np.zeros(n),b*np.sqrt(2*v2)])
    q0=b*v2
    rate=3*g*(1-b*b)*v2/4 if power==3 else np.zeros(n)
    # Time selected from measured mean amplitude, not measured trajectory.
    Tstar=np.pi/(3*(1-b*b)*np.mean(v2)/4)
    end=tau0*np.exp(Tstar)
    steps=round((end-tau0)/dt)
    c,s=np.cos(dt),np.sin(dt)
    def lap(x): return (np.roll(x,1,axis=1)+np.roll(x,-1,axis=1)-2*x)/h**2
    exponent=(power-1)/2
    def acc(x,t): return -g*abs(x)**(power-1)*x/t**exponent+(lap(x)-x/4)/t**2
    def obs(x,p,t):
        # Reconstruction of physical channels V,U, not predicted beat formula.
        V=(x[0]+1j*x[1])/np.sqrt(2)
        U=(x[0]-1j*x[1])/np.sqrt(2)
        P=(p[0]+1j*p[1])/np.sqrt(2)
        R=(p[0]-1j*p[1])/np.sqrt(2)
        q=np.imag(V.conj()*P); r=np.imag(U.conj()*R)
        grad=((np.roll(x,-1,axis=1)-x)/h)**2
        nonlinear=g*abs(x)**(power+1)/((power+1)*t**exponent)
        H=np.mean(np.sum((p*p+x*x)/2+nonlinear+(grad+x*x/4)/(2*t*t),axis=0))
        decay=np.mean(np.sum(exponent*nonlinear/t+(grad+x*x/4)/t**3,axis=0))
        return q,r,H,decay
    q,r,H0,lastloss=obs(C,D,tau0)
    ledger=H0
    maxledger=maxcharge=maxpred=0.
    for k in range(1,steps+1):
        t=tau0+(k-1)*dt
        D+=dt/2*acc(C,t)
        C,D=c*C+s*D,c*D-s*C
        t+=dt
        D+=dt/2*acc(C,t)
        q,r,H,loss=obs(C,D,t)
        ledger-=dt*(lastloss+loss)/2
        lastloss=loss
        maxledger=max(maxledger,abs(H-ledger)/H0)
        maxcharge=max(maxcharge,np.max(abs(q+r)))
        if k%32==0 or k==steps:
            pred=q0*np.cos(rate*np.log(t/tau0))
            maxpred=max(maxpred,np.mean(abs(q-pred))/np.mean(q0))
    ratio=np.mean(q)/np.mean(q0)
    pred_ratio=np.mean(pred)/np.mean(q0)
    returned=np.mean(abs(q+q0))/np.mean(q0)
    print(label,'tau',t,'Q1/Q0',ratio,'Q2/Q0',np.mean(r)/np.mean(q0),
          'pred',pred_ratio,'local swap residual',returned,
          'max time local model error',maxpred,'charge balance',maxcharge,
          'energy ledger',maxledger,flush=True)
    assert maxledger<.002 and maxcharge<1e-11 and maxpred<.12
    return np.array([ratio,pred_ratio,returned,maxpred])

if __name__=='__main__':
    u=run('uniform cubic','uniform')
    c=run('cosine cubic','cos')
    r=run('random cubic','random')
    l=run('cosine linear','cos',g=0.)
    p=run('cosine quintic','cos',power=5)
    f=run('cosine refined','cos',n=192,dt=1/64)
    print('refinement delta',f-c,flush=True)
    assert u[0]<-.95 and u[2]<.05
    assert c[0]>-.4 and c[2]>.5
    assert r[2]>.2
    assert l[0]>.95 and p[0]>.9
    assert np.max(abs(f-c))<.015
```


## L36 — 2026-12-07: non-diagonal quartic interaction produces a log-time phase-trapping threshold and separates charge from receiver work

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for averaged finite-dimensional theorem, exact balance identities and executed finite-grid demonstration. P1/G1 OPEN; no user notification. Prior evidence: LOG_TIME blob 21024347c249d5983c742789e5448b143b87581d, L28–L35 (especially L35 autonomous decoupled normal modes, commit a0d1f8fc97fa41345a7262a48ffc874061ba0b0a). Read root AGENTS a45bff80, continuity 61459cfd, protocol ca67d897, state 91e1c96f and old queue 4fccb595 (relevant portions); board e7e2607e94f9bea373814dbd0c9244e7a9faa49b, M136–M142 (latest handoff proper-time receiver charge/work, no conflicting specialist queue). Searched board/log for phase trapping, quartic cross interaction, phase locking, non-diagonal and chirality protection. Adjacent M136 scalar harmonic onset and M135 signed current, neither this two-polarization averaged phase-space separatrix. CI summary 126cc3b2 at 1364183 reports unrelated PASS, physical gates open; NOT validation of this test. Recovered chat summaries include Dec 7 modular waveguide/pole/arithmetic tests, not full transcripts or PDFs this run; no inference from these unretrieved records. No novelty priority claim.

Physical model. Two real scalar polarizations c,f on the expanding Milne circle with positive potential (c²+f²)/2+g(c⁴+f⁴)/4+κc²f²/2, g>0, 0<κ<g. Units: dimensionless proper time τ=ω0 t_proper, η rapidity (dimensionless), field in reference amplitude units; masses/gap equal and quartic coefficients scaled by gap and reference amplitude. Physical energies restored by common reference scale, power by additional ω0. No prime labels, fitted zeta data, golden ratio or externally scheduled pulses. Rescale C=√τ c,F=√τ f (L28–35). Equations:
 C''+C+(g C³+κ CF²)/τ+(C/4−C_ηη)/τ²=0,
 F''+F+(g F³+κ FC²)/τ+(F/4−F_ηη)/τ²=0.
The finite periodic centered lattice is the actual numerical model. Define q=(CF'−FC')/2, equivalently angular moment of complex physical channel (C+iF)/√2, whose conjugate has the opposite q. In unscaled field this equals τ(c f'−f c')/2. Exact angular-moment balance:
 q'=∂η[(CF_η−FC_η)/(2τ²)]+(g−κ)CF(C²−F²)/(2τ).
On grid replace spatial term by discrete divergence, mean sums vanish. This is a torque, not necessarily positive energy transport. Rescaled Hamiltonian H = mean [(C'²+F'²+C²+F²)/2+P+G], P=(g(C⁴+F⁴)/4+κ C² F²/2)/τ, G=(C_η²+F_η²+(C²+F²)/4)/(2τ²). H'=-mean(P+2G)/τ. H is not globally conserved in proper time because expansion is explicit; no negative-energy reservoir needed. Physical stress-energy conservation is covariant for the underlying action, not constancy of this rescaled H. Receiver self-energy E_C excludes shared interaction potential, uses only C terms in H. Exact mean ledger E_C'=mean[-κ CF² C'/τ−g C⁴/(4τ²)−(C_η²+C²/4)/τ³]. The first term is signed interaction work W_C; analogous W_F, their sum plus time derivative of shared potential balances its explicit expansion loss. Thus q and E_C are independently measurable, not identified by normalization.

Non-diagonal log dynamics. Write X_j=√(2I_j) cos θ_j, P_j=−√(2I_j) sin θ_j (one common carrier rotation), δ=θ_C−θ_F, N=I_C+I_F, z=(I_C−I_F)/N. Average the quartic over the common rapid angle: cos⁴ average=3/8, cos²θ_C cos²θ_F average=1/4+cos(2δ)/8. In T=log(τ/τ0), leading autonomous Hamiltonian
 K=3g(I_C²+I_F²)/8 + κ I_C I_F (1+cos(2δ)/2)/2.
 N constant by common-angle symmetry. Instantaneous q=√(I_C I_F)sinδ, hence
 K/N² = 3g(1+z²)/16+κ(1−z²)(1+cos2δ/2)/8
       = (3g+3κ)/16 + 3(g−κ)z²/16 − κ q²/(2N²).
 Canonical equations z_T=κ N(1−z²) sin2δ/4, δ_T=N z(3g−2κ−κ cos2δ)/4.
For fixed bounded finite grid and compact T-window, the usual leading averaging can be justified directly: express harmonic rotating amplitudes in Cartesian variables to avoid angle singularities. Their vector field is τ^-1 times a finite Fourier polynomial of τ plus O(τ^-2) spatial and geometric terms. Positive H bounds amplitudes and gives slow derivatives O(τ^-1) on a fixed grid. Each nonzero integer harmonic in the equation integrates by parts in τ with endpoint and total derivative O(τ0^-1) uniformly up to τ0 exp(Tmax); same for spatial term integral. Gronwall in T yields O_grid,T(τ0^-1) comparison to averaged field. No uniform continuum or unbounded log-window claim.

Threshold theorem in averaged system. K_s=N²(3g+3κ)/16 is the minimum K on q=0 since g>κ. K<K_s implies signed q cannot reverse, and q²≥2(K_s−K)/κ. For δ0=π/2, protection iff z0²<2κ/(3g−κ); at equality separatrix, no claim of crossing in finite time. For K>K_s and z0>0, z≥sqrt(16(K−K_s)/(3(g−κ)N²))>0 and δ_T≥3N(g−κ)z/4>0, so the unwrapped angle crosses π at finite T and q reverses. Below threshold, angle stays within (0,π); near (z,δ)=(0,π/2) the small-libration frequency in log time is N sqrt[κ(3g−κ)/8]. Thus autonomous nonlinear phase entrainment (bounded relative phase, equal mean winding) exists without externally prescribed frequencies, but its threshold and modulation rate depend on material coefficients and action. Liouville Hamiltonian evolution does not attract generic initial points; this is not universal synchronization, zeta spectrum, critical-line stability or a proof of RH. Different N across rays gives different modulation rates even inside the same trapping island. No inference about W(T) growth from this model.

Experiment. Run local Python NumPy/SciPy coupled_log_chirality.py (exact code below), OPENBLAS_NUM_THREADS=1, τ0=128, ending T≈2, g=1 κ=.5 for quartic coupled tests. N=4(1+mod), mean N=4 (same *leading* action, not identical total H), sinusoidal amplitude profile and inverse-square Fourier amplitude profile with deterministic phases or independently seeded random phases. z0=.3 below, .8 above sqrt(.4), δ0=π/2, exact positive q initially. Free and uncoupled quintic controls use same high-imbalance sinusoidal prep. Split kick-exact carrier rotation-kick, Ngrid=48 and dt=1/16, refinement 96 and dt=1/32 for above-threshold cosine. Predictions from independent solve_ivp of averaged equations, not fitted to trajectory. First executed version without separate receiver self-energy ledger exit 0, second with ledger also exit 0. All programmed assertions passed. Raw rows: initial H, final mean q/initial mean q, minimum over all nodes/steps of q/q0, fraction nodes crossing q<0, max sampled mean absolute prediction error/initial mean q, max relative H ledger error, max relative mean q ledger error, cumulative signed work/H0, max receiver self-energy ledger discrepancy/H0:
coupled cos .3: 4.0545038214 .983038209 .916249577 0 .005497794 2.09154874e-5 8.227114e-13 -.287775512 2.80333350e-5
coupled cos .8: 4.1044707359 -.841420577 -1.00504772 1 .0158266113 5.03361045e-5 1.88922951e-13 -.0207645133 5.36409570e-5
coupled power .3: 4.0537314473 .987115906 .915098873 0 .005455706 2.06022409e-5 8.35047998e-13 -.293296970 2.76229726e-5
coupled random .8: 4.1038257622 -.851306232 -1.00585389 1 .0162541738 5.00124999e-5 1.87442654e-13 -.0202585305 5.32984936e-5
free cos .8: 4.0000566734 1 .999999217 0 9.62315095e-7 1.62056664e-8 8.66344034e-13 0 1.82313453e-8
quintic cos .8: 4.0042095055 .992682900 .986179918 0 .00732304912 3.07901339e-6 8.70784926e-13 0 3.07867793e-6
refined coupled cos .8: 4.1044707378 -.841435568 -1.00505419 1 .0158598966 1.25819113e-5 4.11892742e-13 -.0207649341 1.34027310e-5.
Maximum change in compared metrics under refinement ~4.03e-5. Slight finite-τ overshoot of averaged bound: protected cosine min margin −.00659838 of own q0, power −.00774908, consistent with approximation; do not claim exact physical invariant barrier. Controls not exactly matched physical energy (H spread 2.61% relative to free), total initial mean harmonic action matched. Work sign refers to C subsystem, not shared term, no assertion of net physical power without dimensional calibration.

Discriminator: in two degenerate-polarization expanding gapped medium, independently calibrate g,κ and N,z via displacement/velocity quadratures, prepare δ≈π/2 with measured unequal actions and monitor local q zero crossings, relative phase and receiver component work. Leading threshold z²=2κ/(3g−κ) shifts under independent change of κ/g; local sign persists below, unwrapped angle winds above. At constant material and similar amplitude, protected prep can transfer much more C energy than reversing prep over same T; signed torque reversal is not an energy-transfer proxy. Compare matched phase-random and power-law spatial profiles and uncoupled free/quintic controls. Detector loss, detuning, true expansion profile, component energy convention and imperfect preparation can invalidate model; finite-grid test only, one seed, fixed gap, combined refinement and no lab/CI replay. This does not yield arithmetic modes or demonstrate a fundamental physical law.

RESUME HERE: manager M136 proper-time receiver charge/work: L36 supplies separatrix-discriminated log-time entrainment and independent work identity. Next test genuinely unequal linear gaps (independently calibrated, no fit) and the near-resonant scaling of entrainment under expansion; can weak finite detuning destroy locking at a specific proper time without destroying total energy? Avoid generic nonlinear parameter sweeps. Existing prior work unchanged, no protected files/workflows altered.

### Exact executed script

```python
import numpy as np
from scipy.integrate import solve_ivp

# Proper-time two-polarization Klein-Gordon carrier, quartic cross interaction.
# No fitted frequencies. Equal total leading action for paired preparations.
def experiment(label, z0, profile='cos', kappa=.5, power=3, n=48, dt=1/16, tau0=128.):
    eta=2*np.pi*np.arange(n)/n
    rng=np.random.default_rng(361207)
    if profile=='cos': mod=.25*np.cos(eta)
    elif profile=='power': mod=sum(np.cos(j*eta)/j**2 for j in range(1,5)); mod*=.25/max(abs(mod))
    elif profile=='random':
        mod=sum(np.cos(j*eta+rng.uniform(0,2*np.pi))/j**2 for j in range(1,5)); mod*=.25/max(abs(mod))
    else: mod=np.zeros(n)
    N=4*(1+mod)
    # theta_C=0, theta_F=-pi/2, positive initial angular moment.
    x=np.vstack([np.sqrt(N*(1+z0)),np.zeros(n)])
    p=np.vstack([np.zeros(n),np.sqrt(N*(1-z0))])
    g=0. if label=='free' else 1.
    h=2*np.pi/n; T=2.; steps=round(tau0*np.expm1(T)/dt)
    c,s=np.cos(dt),np.sin(dt)
    a=(power-1)/2
    def lap(x):return (np.roll(x,1,axis=1)+np.roll(x,-1,axis=1)-2*x)/h**2
    def acc(x,t):
        force=g*x**power
        if power==3:force+=kappa*x*x[::-1]**2
        return -force/t**a+(lap(x)-x/4)/t**2
    def observ(x,p,t):
        q=(x[0]*p[1]-x[1]*p[0])/2
        grad=((np.roll(x,-1,axis=1)-x)/h)**2
        pot=g*np.sum(x**(power+1),axis=0)/((power+1)*t**a)
        cross=kappa*x[0]**2*x[1]**2/(2*t) if power==3 else 0.
        geom=np.sum(grad+x*x/4,axis=0)/(2*t*t)
        H=np.mean(np.sum((x*x+p*p)/2,axis=0)+pot+cross+geom)
        loss=np.mean((a*pot+cross+2*geom)/t)
        torque=(g-kappa)*x[0]*x[1]*(x[0]**2-x[1]**2)/(2*t) if power==3 else g*(x[1]*x[0]**power-x[0]*x[1]**power)/(2*t**a)
        work=-kappa*np.mean(x[0]*x[1]**2*p[0])/t if power==3 else 0.
        E1=np.mean((x[0]**2+p[0]**2)/2+g*x[0]**(power+1)/((power+1)*t**a)+(grad[0]+x[0]**2/4)/(2*t*t))
        L1=np.mean(a*g*x[0]**(power+1)/((power+1)*t**(a+1))+(grad[0]+x[0]**2/4)/t**3)
        return q,H,loss,np.mean(torque),work,E1,L1
    def rhs(T,y):
        z,d=y.reshape(2,n)
        return np.r_[kappa*N/4*(1-z*z)*np.sin(2*d),N*z/4*(3*g-2*kappa-kappa*np.cos(2*d))]
    times=np.arange(0,steps+1,16);times=np.unique(np.r_[times,steps]); ts=np.log1p(times*dt/tau0)
    sol=solve_ivp(rhs,(0,ts[-1]),np.r_[np.full(n,z0),np.full(n,np.pi/2)],t_eval=ts,rtol=1e-10,atol=1e-12)
    assert sol.success
    z,d=sol.y.reshape(2,n,-1);pred=N[:,None]/2*np.sqrt(np.maximum(0,1-z*z))*np.sin(d)
    q,H0,loss,torque,work,E1,L1=observ(x,p,tau0);q0=q.copy(); Hledger=H0; Qledger=q.mean(); workint=0.; Eledger=E1
    errH=errQ=errpred=errW=0.; minimum=q.copy();j=0
    for i in range(1,steps+1):
        t=tau0+(i-1)*dt
        p+=dt/2*acc(x,t);x,p=c*x+s*p,c*p-s*x;t+=dt;p+=dt/2*acc(x,t)
        q,H,L,D,W,E1,newL1=observ(x,p,t)
        Hledger-=dt*(L+loss)/2; Qledger+=dt*(D+torque)/2;workint+=dt*(W+work)/2
        Eledger+=dt*(W+work-newL1-L1)/2
        errW=max(errW,abs(E1-Eledger)/H0)
        loss,torque,work,L1=L,D,W,newL1
        errH=max(errH,abs(H-Hledger)/H0);errQ=max(errQ,abs(q.mean()-Qledger)/q0.mean())
        minimum=np.minimum(minimum,q)
        if i==times[j+1]:
            j+=1
            model=pred[:,j] if power==3 else q0
            errpred=max(errpred,np.mean(abs(q-model))/q0.mean())
    barrier=N/2*np.sqrt(max(0,1-(3*g-kappa)*z0*z0/(2*kappa))) if kappa>0 and power==3 else np.zeros(n)
    # Correct barrier factor: q^2>= N^2*(2k-(3g-k)z^2)/(8k).
    vals=np.array([q.mean()/q0.mean(),min(minimum/q0),np.mean(minimum<0),errpred,errH,errQ,workint/H0,errW])
    print(label,profile,'z',z0,'n',n,'dt',dt,'H0',H0,'results',vals,'min barrier margin',np.min((minimum-barrier)/q0),flush=True)
    assert errH<.002 and errQ<.003 and errpred<.15 and errW<.002
    if kappa==.5 and z0<.6 and power==3: assert min(minimum/q0)>.3
    if kappa==.5 and z0>.7 and power==3: assert np.mean(minimum<0)>.9
    return vals

if __name__=='__main__':
    low=experiment('coupled',.3)
    high=experiment('coupled',.8)
    experiment('coupled',.3,'power')
    experiment('coupled',.8,'random')
    experiment('free',.8,kappa=0.)
    experiment('quintic',.8,kappa=0.,power=5)
    fine=experiment('coupled',.8,n=96,dt=1/32)
    assert max(abs(fine-high))<.025
```


## L37 — 2026-12-07: fixed physical gap detuning destroys log-time phase trapping; quantitative proper-time crossover and action freeze

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped finite-grid analytic results and executed experiment. P1/G1 OPEN; no user notification. Continuity: L36 commit b879e14461c5bf580e3605780e81bd60946faa08, LOG_TIME blob c7741e766d84a88e71c28a4865cfe3e00f6861f6. Manager M143 BOARD blob 400043ea264efc11fe8670a5c1008d25c254986d accepts L36 scoped barrier/ledger, explicitly assigns this lane physical unequal-gap detuning. Read root AGENTS a45bff80, relevant prior state 91e1c96f, queue 4fccb595, protocol ca67d897, continuity 61459cfd (unchanged from L36); searched board/log for near-resonance, unequal gaps, detuning, nonresonant and phase trapping. Recoil detunings in earlier lane concern triads, not this expanding two-polarization normal form. CI summary 8407fc36 at 18444c5, unrelated PASS, gates open; no verification of this test there. Earlier conversation context partial, Dec 7 modular-wave PDFs not opened here, no claims dependent on them. No literature priority claim.

Physical model: retain the L36 real scalar polarizations on expanding Milne circle, g>κ>0 quartic local positive potential, but use independently measurable constant frequencies u=1+Δ/2 and v=1−Δ/2, 0<Δ<2. Units: τ=ω0 t_proper, frequencies in units ω0, η dimensionless rapidity; reference field unit fixed as in L36. Replace C,F restoring terms C,F by u²C,v²F. No imposed time-dependent frequencies or zeta input; only geometric expansion dilutes the interaction. On a fixed finite periodic lattice, replace mass terms in H by (u²C²+v²F²)/2. H' remains exactly −mean(P+2G)/τ because gaps constant. The q=(CF'−FC')/2 ledger gains the exact torque (u²−v²)CF/2; all other terms identical. E_C and E_F self-energy ledgers use their calibrated gap terms; work −κ CF² C'/τ unchanged. Positive energy and monotonic rescaled H do not preclude phase slips. Conservation of the covariant underlying stress-energy is distinct from rescaled H, which explicitly varies with τ.

Near-resonant limit. Define exact instantaneous canonical quadratures X_j=√(2I_j/w_j)cos θ_j, P_j=−√(2I_j w_j)sin θ_j, w=(u,v). Let δ=θ_C−θ_F, N=I_C+I_F, z=(I_C−I_F)/N. Fix ε=Δτ0 and T=log(τ/τ0). In common unit carrier rotating coordinates, linear term Δ(I_C−I_F)/2. The leading log-time Hamiltonian for bounded T is
 K_T = ε exp(T)(I_C−I_F)/2 + 3g(I_C²/u²+I_F²/v²)/8
       + κ I_C I_F(1+cos(2δ)/2)/(2uv).
 Here K_T denotes a time-dependent Hamiltonian, not its derivative. N conserved in averaged dynamics. The exact reduced averaged equations with retained measured gap factors are
 z_T=κN(1−z²)sin(2δ)/(4uv),
 δ_T=ε exp(T)+3g/4(I_C/u²−I_F/v²)−b(δ)(I_C−I_F),
 b(δ)=κ(1+cos(2δ)/2)/(2uv).
 In the simultaneous τ0→∞, Δ=ε/τ0 limit, u,v→1; keeping the small known corrections does not invalidate error order. Proof: common-rotation Hamiltonian has the slow linear detuning and τ^-1 times quartic polynomial containing finite harmonics of the common fast carrier, exactly the average above. Integrate nonzero harmonics by parts; rotating amplitudes bounded by positivity and derivatives O(τ0^-1)+O(τ^-1) on the fixed log window. Spatial/geometry terms O_grid(τ^-2). Gronwall in T gives O_grid,ε,T(τ0^-1) comparison in Cartesian amplitudes, away from zero actions also in angles. This is not uniform in grid cutoff or arbitrary long T.

Falsifiable unlocking bound (averaged system): define b_-=κ/(4uv), b_+=3κ/(4uv),
 B=N max_{w=u,v; b=b_-,b_+}|3g/(4w²)−b|.
 Because I_C,I_F are nonnegative and sum to N, the nonlinear term in δ_T lies in [−B,B], by convex combination of its two endpoint values and affine dependence on b. Thus for τ>B/Δ the unwrapped relative phase increases strictly for every interior state, not just a frozen equilibrium. Beyond τ_a≥max(τ0,B/Δ), 
 δ(T_b)−δ(T_a) ≥ Δ(τ_b−τ_a)−B log(τ_b/τ_a).
 If this exceeds π, a relative phase half-cycle is traversed; if it exceeds 2π, a complete cycle is guaranteed regardless of starting phase. This is a sufficient bound, not an exact dynamic escape time or separatrix-crossing formula. For degenerate leading factors u=v=1, B=N(3g−κ)/4. At δ=π/2 the frozen center z_* = −4 Δτ/[N(3g−κ)] reaches the action boundary at that same instantaneous number, but actual time-dependent trajectories need not track it. Thus calibrated gap and action, not any universal half-line threshold, set the duration of possible entrainment. Unequal-frequency q differs from sinδ:
 q=√(I_C I_F)[(r+r^-1)sinδ/2+(r−r^-1)sin(θ_C+θ_F)/2], r=√(u/v).
 At δ=±π/2 the sign is unambiguous, provided nonzero actions. No equation assumes arithmetic mode frequencies.

Additional rigorous obstruction at FIXED nonzero Δ for entire late proper-time ray on the fixed finite grid (not obtained by extending finite-window averaging). Use separate physical rotations at u,v and canonical Cartesian amplitudes. Potential quartic contains finite carriers at frequencies ±2u,±4u,±2v,±4v,±2(u+v),±2(u−v) and zero; all listed nonzero for positive unequal gaps. Spatial/geometry terms are integrable O_grid(τ^-2). H bounds amplitudes, their derivatives in separate rotating frame are O(τ^-1). In the action derivative the zero-frequency quartic Hamiltonian
 K_off=3g(I_C²/u²+I_F²/v²)/8 + κ I_C I_F/(2uv)
 contributes zero, since solely a function of actions. Every nonzero harmonic in I'_j is τ^-1 times a bounded polynomial in rotating amplitudes with derivative O(τ^-1); integration by parts from τ to R bounds the tail by C/(τ * min nonzero frequency), uniformly in R, and taking R→∞ yields I_j(τ)=I_j∞+O_{grid,u,v}(τ^-1) at each node. Constants need not be uniform as Δ→0. If both limiting actions on a particular node are positive, the separate phase derivative after subtracting the carrier is the mean ∂_{I_j}K_off/τ plus similarly integrable oscillatory pieces (use compact positive-action neighborhood for late times). Since replacing I_j(τ) by I_j∞ introduces O(τ^-2), integration gives
 θ_C=uτ + [3g I_C∞/(4u²)+κ I_F∞/(2uv)] log τ + γ_C + O_{grid,u,v}(τ^-1),
 θ_F=vτ + [3g I_F∞/(4v²)+κ I_C∞/(2uv)] log τ + γ_F + O_{grid,u,v}(τ^-1).
 Phase lifts continuous eventually; error estimate for fixed positive limiting actions. Thus δ=Δτ+O(logτ) winds without bound and q changes sign infinitely often, by the explicit quadrature formula at δ=±π/2 mod 2π. For fixed unequal gaps and sufficiently late starting time with uniformly nonzero initial actions, action-tail estimate also ensures positive limits (constants depend on bounded amplitude/grid/gaps). No unconditional assertion when a limiting action vanishes; no uniform continuum theorem or conclusion about RH zero modes. Fixed-gap asymptotic and joint near-resonant limit differ: the latter permits long-lived transient locking, not permanent chirality. The mechanism generates material-dependent logarithmic *corrections* to actual linear proper-time phases, not a fundamental logarithmic spectrum.

Executed numerical experiment on actual detuned finite-lattice carrier, split exact unequal-frequency harmonic rotation and nonlinear kicks, independently solved averaged equations by solve_ivp. Python NumPy SciPy local container, OPENBLAS_NUM_THREADS=1 python detuned_log_lock.py, exit 0, eight trajectories. τ0=128 or 256; ε=.75 except degenerate control, g=1 κ=.5, N=4(1+mod), 25% mod sinusoidal/inverse-square Fourier profile/seeded random phases; z0=−4*.75/[N(3−.5)], δ0=π/2, same action prep for controls. This selects initial leading frozen-center phase, not a fit. T_end=2.75; fixed Δ=.75/τ0 in each run. Coarse grid 32 dt=.125, simultaneous refined grid 64 dt=.0625. Measured first q<0 at each node (not identical to sinδ<0 for unequal gaps), median log-time, angle error vs averaged lifted angle, action difference error, exact rescaled H/q/receiver E_C mean ledgers integrated numerically. Controls free and quintic/no cross coupling at same detuning; degenerate quartic same prep. Initial H not exactly identical (range 3.9965–4.0164 at τ0=128). For free, leading analytic first quarter beat T=log(1+π/(2ε))≈1.1309. For detuned quartic, all nodes crossed later. All programmed assertions passed including sufficient averaged monotonicity and integrated phase advance >π beyond bound at T_end. Rows (case, τ0, crossing fraction, median T of first native q<0, median sampled average prediction, min/max phase over nodes and steps, maximum mean absolute angle error, max mean action-difference error relative N, max H/Q/E_C ledger residuals in respective normalization, cumulative receiver work/H0):
detuned cos 128: 1,1.59329265,1.61099919,[1.55337702,10.37741754],.06065987,.02173388,4.50126e-5/7.66681e-5/3.36225e-5,−.13065452.
refined cos 128: 1,1.59329265,1.61021886,[1.55330662,10.37756283],.06087028,.02313434,1.13736e-5/1.91530e-5/8.38658e-6,−.13066541.
scaled cos 256: 1,1.59705690,1.60630802,[1.56161566,10.37147163],.03026944,.01144419,2.31509e-5/3.81829e-5/1.66925e-5,−.13046231.
degenerate cos 128: 0,no crossing,no crossing,[.89847997,1.97989750],.02744810,.02144989,4.53174e-5/1.35003e-12/3.35883e-5,+.21532011.
power 128: 1,1.58432040,1.60159473,[1.55337851,10.21565505],.06231204,.02175196,4.50981e-5/7.93276e-5/3.26608e-5,−.12707215.
random 128: 1,1.60797195,1.62647938,[1.55409031,10.37719315],.06140444,.02174085,4.50389e-5/7.82284e-5/3.33518e-5,−.12982163.
linear 128: 1,1.13096099,1.13190602,[1.57079633,12.55290841],.00021333,.00001368,2.24531e-8/3.06488e-5/2.93443e-8,0.
quintic 128: 1,1.14255441,1.14442182,[1.57079633,12.51884287],.00050912,.00039555,2.33348e-6/3.11118e-5/8.00962e-7,0.
Coarse cosine sufficient monotonicity threshold T range .92332648–1.43415210; doubled τ0 .91980748–1.43063310; first crossing later, not a calibrated exact equality with threshold. Halving Δ and doubling τ0 at fixed ε preserved first-crossing median within .003765 in T, approximately halving angle error, as finite-window singular scaling predicts. Native finite-time trajectory agreement with the average not independent proof of infinite-time theorem. Work sign reversal between detuned and degenerate even though same sign of initial q demonstrates distinct physical observables. A sign of q is not the direction of positive-energy transport. Native q ledger residual from quadrature of detuning torque, not exact discrete integrator preservation. One random seed, chosen parameters, no exact energy match, combined refinement, no lab or independent CI replay.

Bench discriminator: calibrate distinct polarization mass gaps, quartic cross and self coefficients, initial action and phase independently. Use a known expanding guide, measure the q crossing events, actual lifted phase and work across the cross interaction; test whether the transient crossover follows the predicted gap*proper-time versus N scaling. At fixed nonzero gap difference and positive limiting actions, persistent finite relative phase over unbounded proper time is incompatible with the finite-mode model, even without irreversible loss. Compare gap-degenerate, uncoupled, quintic and phase-profile controls. Real material calibration, changing inertial measures, detuning from extra modes, finite boundaries/detector bandwidth and continuum stability limit identification. No new fundamental physical law or broad falsification claimed.

RESUME HERE: report to RH Light Cone Manager through LOG_TIME: exact fixed-gap action freeze and phase-winding obstruction, and distinct finite-window near-resonant crossover verified numerically. Next distinct physical step: investigate a continuum of locally calibrated gap differences with spatial propagation, including gaps approaching zero, where the fixed-grid action-freeze estimates are singular. Derive receiver coherence or work and compare against a generic smooth detuning distribution and randomized profile. Do not just sweep constant Δ; need a new dynamical mechanism or measured coherence observable. Previous notes and protected paths unchanged.

### Exact executed script

```python
import numpy as np
from scipy.integrate import solve_ivp

# Continuation of L36: unequal *constant physical gaps*, no external chirp.
def run(label, tau0=128., eps=.75, profile='cos', k=.5, g=1.,
        power=3, n=32, dt=1/8):
    h=2*np.pi/n
    eta=h*np.arange(n)
    rng=np.random.default_rng(371207)
    if profile=='cos':
        mod=np.cos(eta)
    else:
        mod=sum(np.cos(j*eta+(rng.uniform(0,2*np.pi) if profile=='random' else 0))/j**2 for j in range(1,5))
    mod=.25*mod/max(abs(mod))
    N=4*(1+mod)
    # Identical leading initial action/phase for paired controls.
    z0=-4*.75/(N*(3-.5))
    Delta=eps/tau0
    w=np.array([1+Delta/2,1-Delta/2])[:,None]
    x=np.vstack([np.sqrt(N*(1+z0)/w[0]),np.zeros(n)])
    p=np.vstack([np.zeros(n),np.sqrt(N*(1-z0)*w[1])])
    a=(power-1)/2
    steps=round(tau0*np.expm1(2.75)/dt)
    c,s=np.cos(w*dt),np.sin(w*dt)
    def acc(x,t):
        force=g*x**power
        if power==3:force+=k*x*x[::-1]**2
        lap=(np.roll(x,1,axis=1)+np.roll(x,-1,axis=1)-2*x)/h**2
        return -force/t**a+(lap-x/4)/t**2
    def obs(x,p,t):
        I=(p*p/w+w*x*x)/2
        phase=x-1j*p/w
        delta=np.angle(phase[0]*phase[1].conj())
        q=(x[0]*p[1]-x[1]*p[0])/2
        grad=((np.roll(x,-1,axis=1)-x)/h)**2
        P=g*np.sum(x**(power+1),axis=0)/((power+1)*t**a)
        cross=k*x[0]**2*x[1]**2/(2*t) if power==3 else 0.
        G=np.sum(grad+x*x/4,axis=0)/(2*t*t)
        H=np.mean(np.sum((p*p+w*w*x*x)/2,axis=0)+P+cross+G)
        loss=np.mean((a*P+cross+2*G)/t)
        torque=(w[0,0]**2-w[1,0]**2)*x[0]*x[1]/2
        torque+=g*(x[1]*x[0]**power-x[0]*x[1]**power)/(2*t**a)
        if power==3:torque+=k*x[0]*x[1]*(x[1]**2-x[0]**2)/(2*t)
        W=-k*np.mean(x[0]*x[1]**2*p[0])/t if power==3 else 0.
        E1=np.mean((p[0]**2+w[0,0]**2*x[0]**2)/2+g*x[0]**(power+1)/((power+1)*t**a)+(grad[0]+x[0]**2/4)/(2*t*t))
        L1=np.mean(a*g*x[0]**(power+1)/((power+1)*t**(a+1))+(grad[0]+x[0]**2/4)/t**3)
        return I,delta,q,H,loss,np.mean(torque),W,E1,L1
    # Average at common carrier; retained physical gap factors.
    u,v=w[:,0]
    def rhs(T,y):
        z,d=y.reshape(2,n); A=N*(1+z)/2;B=N*(1-z)/2
        cross=k/(2*u*v)*(1+.5*np.cos(2*d)) if power==3 else 0.
        if power==3:
            return np.r_[k*N/(4*u*v)*(1-z*z)*np.sin(2*d),
                         eps*np.exp(T)+3*g/4*(A/u**2-B/v**2)-cross*(A-B)]
        # Quintic average self potential C^6 coefficient 5 I^3/(12 w^3 tau^2).
        return np.r_[np.zeros(n),eps*np.exp(T)+5*g*(A*A/u**3-B*B/v**3)/(4*tau0*np.exp(T))]
    times=np.unique(np.r_[np.arange(0,steps+1,8),steps])
    T=np.log1p(times*dt/tau0)
    sol=solve_ivp(rhs,(0,T[-1]),np.r_[z0,np.full(n,np.pi/2)],
                  t_eval=T,rtol=2e-10,atol=2e-12)
    assert sol.success
    zref,dref=sol.y.reshape(2,n,-1)
    I,d,q,H0,L,D,W,E1,L1=obs(x,p,tau0)
    phase=d.copy(); prev=d.copy(); q0=q.copy(); Qled=q.mean(); Hled=H0; Eled=E1; Wi=0.
    errH=errQ=errE=errD=errI=0.;first=np.full(n,np.nan); firstref=np.full(n,np.nan)
    maxphase=phase.copy();minphase=phase.copy();j=0
    # Bound on absolute nonlinear correction to relative phase speed.
    b_min=k/(4*u*v); b_max=3*k/(4*u*v)
    B=N*max(abs(3*g/(4*u*u)-b_min),abs(3*g/(4*u*u)-b_max),
            abs(3*g/(4*v*v)-b_min),abs(3*g/(4*v*v)-b_max))
    for i in range(1,steps+1):
        t=tau0+(i-1)*dt
        p+=dt/2*acc(x,t)
        x,p=c*x+s*p/w,c*p-s*w*x
        t+=dt;p+=dt/2*acc(x,t)
        I,d,q,H,l,dtor,work,E1,l1=obs(x,p,t)
        phase+=np.angle(np.exp(1j*(d-prev)));prev=d
        maxphase=np.maximum(maxphase,phase);minphase=np.minimum(minphase,phase)
        Tnow=np.log(t/tau0)
        hit=np.isnan(first)&(q<0);first[hit]=Tnow
        Hled-=dt*(L+l)/2; Qled+=dt*(D+dtor)/2
        Wi+=dt*(W+work)/2; Eled+=dt*(W+work-L1-l1)/2
        L,D,W,L1=l,dtor,work,l1
        errH=max(errH,abs(H-Hled)/H0)
        errQ=max(errQ,abs(q.mean()-Qled)/q0.mean())
        errE=max(errE,abs(E1-Eled)/H0)
        if i==times[j+1]:
            j+=1
            errD=max(errD,np.mean(abs(phase-dref[:,j])))
            errI=max(errI,np.mean(abs((I[0]-I[1])/N-zref[:,j])))
            hit=np.isnan(firstref)&(np.sin(dref[:,j])<0);firstref[hit]=T[j]
    hit=np.isfinite(first)
    med=np.nanmedian(first) if hit.any() else np.nan
    tcrit=np.log(B/eps) if eps>0 and np.all(B>0) and power==3 else np.full(n,np.nan)
    # Once Delta*tau>B, averaged d is necessarily strictly increasing.
    if eps>0 and np.all(B>0) and power==3:
        late=T>=max(tcrit)
        assert all(np.diff(dref[:,late],axis=1).ravel()>0)
        assert min(eps*np.exp(T[-1])-B-B*np.log(eps*np.exp(T[-1])/B))>np.pi
    print(label,tau0,profile,n,dt,'H0',H0,'crossed',hit.mean(),
          'median T',med,'prediction median',np.nanmedian(firstref) if np.isfinite(firstref).any() else np.nan,
          'Tcrit range',np.min(tcrit),np.max(tcrit),
          'phase range',min(minphase),max(maxphase),'phase error',errD,'action error',errI,
          'H,Q,E ledgers',errH,errQ,errE,'work/H0',Wi/H0,flush=True)
    assert errH<.002 and errQ<.003 and errE<.002
    assert errD<.2 and errI<.08
    if eps>0:assert hit.mean()==1.
    else:assert not hit.any()
    return np.array([med,errD,errI,errH,errQ,errE,Wi/H0])

if __name__=='__main__':
    coarse=run('detuned')
    fine=run('refined',n=64,dt=1/16)
    assert abs(coarse[0]-fine[0])<.03
    run('scaled',tau0=256.)
    run('degenerate',eps=0.)
    run('power-profile',profile='power')
    run('random-profile',profile='random')
    run('linear',g=0.,k=0.)
    run('quintic',power=5,k=0.)
```
