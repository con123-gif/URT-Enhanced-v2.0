# CM centered-jet reduction: isolate the first-order exponential obstruction
28 Nov 2026. Source-matched human derivation and executed exact rational recurrence tests. Not compact Lean replay, not a proof of full-chain cancellation, not RH closure. Native pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207. Follows 054c5b1e7b185fe0b2b750bbb3898471c8b1766a and c4eb497dfe644d6231532248a7954dce976730ca. Credit the native authors and classical CM theta and Weierstrass theory for the input equations. No historical-priority claim.

## 1. Exact source equations and local inputs
Let C be the native CMLattice of discriminant parameter dK, prime congruent 7 mod 8; let p not divide 2*dK, as at the chosen split primes g_i (retain this guard). Fix the evaluating embedding iota and valuation ring O of C_p. In this note an integral jet means each derivative at zero belongs to O, not necessarily each ordinary Taylor coefficient. The collection J_O of formal series with integral derivatives at zero is a ring: (fg)^(k)(0)=sum binom(k,j) f^(j)(0) g^(k-j)(0); it is also closed under derivative. Multivariate analogues and substitutions by O-linear forms preserve it. All exponential operations here are formal (no p-adic analytic convergence assumption).

In Lib/CM/Sigma/CurveTheta.lean (cd276f383c2768ee6039051e407ecac800a7f0d7), write x=translatedWp, yW=translatedWpDeriv and A=a1. Off the theta zero divisor the exact differential equations and curve relation are
    x'=2yW+A x,
    yW'=1+3x²-A yW,
    yW²+A x yW=x³+x.
The entire degree-three section G=phiThetaCube satisfies sigma²=x theta² and G=yW theta³ there (phiThetaCube_spec). LogTheta.lean (99b01af94328fe9bcfd29a14db9933e72ac5c626), exists_log_theta, gives theta=exp(-L), L''=L2+x, with sqrt(-dK)*L2 integral. At p not dividing dK this makes L2 integral. This is an identity of Taylor series, and the corresponding complex analytic meromorphic identity (theta'/theta)'=-L2_complex-x follows from the source addition formula theta_add_mul_theta_sub by taking two derivatives in the second variable at zero, or from equality of Taylor series and analytic continuation. In particular it holds near ANY point off the divisor, not only zero. Twisted translations multiply theta(z+u) by an exponential linear in z plus a constant, so the second logarithmic derivative is unchanged.

IntegralParameter.lean (9dc955b1e8a0650c27c8eda49f6e4adaf94680bd), norm_a1_le_one, naiveHeight_spec and norm_translate_le_naiveHeight_pow give integral A and integral torsion values of theta, sigma, and G with their respective degree-one/one/three twisted translates. Detail: let U_u denote twistedTranslate 1 u, H(z)=max(|iota sigma(z)|,|iota theta(z)|). Tate's trick with the identity isogeny (degree 1) implies max(|iota U_u sigma(z)|,|iota U_u theta(z)|)<=H(z) for torsion u, and the reverse inequality follows by applying the bound to -u at z+u and multiplying by the common translation factor, using U_-u U_u=I. Thus equality, and at z=0 (sigma(0)=0, theta(0)=1) the max is exactly 1. The degree-three bound uses |G(z)|<=H(z)^3 and twistedTranslate 3. Equivalently the older native grh/src/Lib/CM/Integrality/TorsionValues.lean names max_norm_torsionValue, hasIntegralValues_theta, hasIntegralValues_sigma. No additional assumption of good ordinary torsion reduction is needed for these inputs.

## 2. Centered theta-unit chart
For a torsion u such that |iota (U_u theta)(0)|=1, define F_u(z)=Taylor_iota(U_u theta)(z), lambda_u=F_u'(0)/F_u(0). Then x(u),yW(u) are p-adically integral: ratios of integral degree-two/three twisted section values to corresponding powers of the unit U_u theta(0), by phiThetaCube_spec. All common exponential factors cancel. In particular the complex theta(u) is nonzero.

Define X(z)=Taylor_iota x(u+z), Y(z)=Taylor_iota yW(u+z), B(z)=F_u'(z)/F_u(z)-lambda_u, V(z)=exp(-lambda_u z) F_u(z). Exact system
    X'=2Y+A X,
    Y'=1+3X²-A Y,
    B'=-L2-X,
    V'=B V,
with X(0),Y(0),A,L2 integral, B(0)=0, V(0)=F_u(0) a unit. Taking successive derivatives, the product rule with integer binomial coefficients proves inductively that EVERY derivative at zero of X,Y,B,V is integral. Therefore
    F_u(z)=exp(lambda_u z) V(z), V in J_O, V(0) in O^x.
No dependence on torsion annihilator/congruence depth remains in V. This does not assert the ordinary Taylor coefficients of V are integral at p, nor lambda_u itself integral.

Moreover, if v_p(lambda_u)<0, every k>=1 satisfies EXACTLY
    v_p(F_u^(k)(0)) = k v_p(lambda_u).
Indeed the Leibniz expansion is sum_(i=0)^k binom(k,i) lambda_u^(k-i) V^(i)(0); the i=0 term has valuation k v(lambda_u) because V(0) is a unit, every other term has strictly larger valuation. Thus an actual bad first-order coefficient would make the uncentered pointwise bound sharp at that torsion point. It cannot be bypassed by higher-derivative manipulation alone.

## 3. Complete all torsion points by the sigma-unit chart
If F_u(0) is not a unit (possibly zero), the native max property gives |iota U_u sigma(0)|=1. Let t=C.t be the fixed half-period. CurveTheta.lean defines theta=U_t sigma/c, c=(U_t sigma)(0), with c a p-adic unit because theta(t)=0 and the torsion-value max property at t. The Appell-Humbert thetaShift_thetaShift law makes U_u U_t a scalar root of unity times U_(u+t), since both arguments torsion (their rational Riemann form exponent is rational). Also U_(u+2t) sigma differs from U_u sigma by a root of unity, by lattice quasi-periodicity and the translation law, since 2t is a lattice element. Set u'=u+t. It follows that U_u theta is a unit scalar times U_u' sigma, and U_u' theta(0) is a unit scalar times U_u sigma(0), hence a unit. Thus use the theta-unit chart at u'.

Let R(z)=Taylor_iota [sigma/theta](u'+z). The ratio is analytic near zero because theta(u') is nonzero; twisted translation factors cancel. It satisfies
    R²=X,  RR'=Y+(A/2)X,
    (R')²=1+R⁴+(A²/4)R²,
    R''=2R³+(A²/4)R.
The first two follow from the source section identity and x' equation; square the second and substitute the cubic equation, cancel R² as a meromorphic identity (R not identically zero). Differentiate the resulting equation and cancel R' (not identically zero since sigma/theta is nonconstant). These identities extend at zeros of R by analyticity. R(0) is integral as a ratio of integral torsion values with unit denominator; R'(0) integral by its squared equation and p != 2. The polynomial ODE proves all its derivatives integral. Consequently U_u theta is a unit scalar times exp(lambda_u' z)*V_u'(z)*R(z). The factor V_u'*R is in J_O. This proves the all-torsion statement:
    FOR EVERY torsion u, F_u(z)=exp(lambda z) V(z), with V in J_O,
where lambda is taken at a theta-unit chart (u or u+t). In the nonunit chart V(0) need not be a unit. The construction uses no bound on the order of u. This is the primary new reduction. Formalize by derivative recurrences and analytic identities (or formal series versions), then connect to native jets.

## 4. Unconditional opposite-translation cancellation
A second direct consequence of CurveTheta.lean theta_add_mul_theta_sub, with the two linear exponential twists canceling, is
    F_u(z) F_-u(z)
      = (U_u theta(0))^2 theta(z)^2
        -(U_u sigma(0))^2 sigma(z)^2
(all coefficients and base series evaluated at iota).
First derive off theta zero using x(u)theta(u)^2=sigma(u)^2 and extend to exceptional u by the entire complex identity, then apply Taylor_iota. The squares of both torsion values are integral. Base theta has integral derivatives by the theta-unit chart u=0 (lambda=0 by evenness), and sigma²=x theta² also has integral derivatives by that same chart. Thus the product has integral derivatives at ALL orders without any torsion-depth scaling, even for torsion points in the nonunit chart. This is an exact direct consequence of known addition laws, not a claim of original theta identity.

## 5. Multivariate native theta product
ThetaProducts.lean (044e906a110715710a4a60c0b06d73d70483afda) defines actual thetaProducts as a product of the torsion translates with linear forms l_i(z) as specified there. Provided their coefficients are integral at the evaluating place, apply §2–3 factorwise:
    Theta(z)=exp(sum_x Lambda_x z_x) V(z),
    Lambda_x=sum_i lambda_i * coeff_x(l_i), V in multivariate J_O.
The needed integral linear forms are supplied at the actual unscaled endpoint c=1 in ConjugatesOfJets.lean norm_jetSeries_le's thetaProducts with |b|=|periodFactor|: the source TightFrameExists.lean norm_periodFactor_mul_conj_le_one applied to hw.1 gives coefficient integrality, with a unit ratio b/periodFactor; if any scale differs retain the integrality hypothesis. All V derivatives at zero integral via the multivariate Leibniz rule. For any integral polynomial Q of degree <=W, the exact formula is
    jet_Q(Theta)=jet_(Q(X+Lambda))(V).
The shift Q(X+Lambda) is the original differential polynomial with each variable shifted by the corresponding linear phase. Hence
    v_p(jet_Q(Theta)) >= -W max(0,max_x(-v_p(Lambda_x))).
In particular the ENTIRE degree-dependent torsion-depth loss is gone whenever Lambda is integral. If Q has a special null direction, it is enough that its translated coefficients are integral (possibly weaker than integral Lambda). If Lambda is nonintegral and V(0) is a unit, pure derivatives in a coordinate with nonintegral Lambda attain k*v(Lambda) by the same unique-lowest-term argument. This identifies a concrete finite-dimensional polar obstruction instead of a bound on all high-order theta derivatives.

Do NOT infer that the actual native tight frame forces cancellation of Lambda. IsTightFrame gives second-moment equations on the frame, not a linear torsion-log-derivative relation, and the definition of thetaProducts permits arbitrary torsion shifts satisfying n*delta*y_i in lattice. Opposite pairs with identical linear forms are sufficient, not known to occur in the actual endpoint chain. Next identify the character/exponential first derivatives on the actual finite translations from norm_jetSeries_le, and test cancellation after summing the graph-coupled data or exploit invariance of the actual Schur differential polynomials Q. It is possible that unscaled pointwise first derivatives really have depth-dependent valuation; in that case cancellation must occur in the coupled sum rather than all individual terms. A mere formal multiplication by exp(-Lambda*z) changes the native kernel and cannot be silently inserted. All coefficient and branch denominators from the previous endpoint ledger remain separate.

## 6. Executed exact tests
URT_CM_CENTERED_JET_TEST.py committed at 5e5f31fe14c5c46975d6e6a42c39ff07ff82bb2e. Executed in local Python using Fraction and the actual polynomial ODE forms, but artificial rational initial data, not CM theta values. 72 parameter cases: p in 11,23,43; artificial depth 1,3,7; R(0)=0,1,2,3; degrees 8,16. Set A=R(0)^3, R'(0)=(R(0)^4+2)/2, L2=3; these satisfy the curve relation exactly. Independently evaluate the X,Y,B,V system and R'' scalar system using derivative arrays and binomial multiplication. 2,808 integral-derivative/recurrence checks; 936 checks of X=R²; 936 phase-valuation checks with artificial lambda=p^-depth; 936 opposite-exponential product derivative checks. All passed, total 5,616 counted checks. At p=11 and degree 16 the uncentered valuations are -16,-48,-112 for depths 1,3,7, while centered degree-16 valuation is 0 in these test cases and balanced product minimum valuation is 0. The tests verify the differential reduction and illustrate its mechanism; they do NOT establish any of these artificial first-order coefficients for actual CM torsion points or prove a native cancellation. No new timing or URT superiority claim. No full-chain comparator, no Lean replay, no independent RH proof.
