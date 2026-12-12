# Independent distributional derivative cross-check
Post-report supplement in the same run. Fix the orthogonal line residual u and unit coexact direction e=a/||a||, set n=||a||, f(t)=(||u||²+t²)^(-47), z(t)=(u+te)^T M(u+te). Matter source shifts f,z by n epsilon; tent product T(t) stays fixed. The conditional second unnormalized derivatives divided by I=integral T f are n²/I times the distributional integrals of T''f and T''fz. T is continuous compact piecewise polynomial; on each knot interval T''=sum_{i!=j} s_i s_j prod_{k!=i,j} T_k, s_i=-b_i sign(c_i+b_i t). At every internal knot and both support boundaries include derivative jump T'(t+)-T'(t-) times delta_t (zero derivative outside). Two integrations by parts are exact, including coincident knots and vanishing factors. This independently checks the line estimator against differentiating the moving null kernel and its quadratic insertion.

Execute python tent_check.py after the main replay. SciPy adaptive quadrature on 50 evenly spaced saved shapes each volume, compare exact integrands and 64-point line quadrature. Output:
```
V 12 50 independent adaptive quadratures: max abs tent-vs-moving [6.11066753e-13 2.33146835e-15] max abs RB-vs-moving [6.33093578e-12 9.68114477e-14]
relative max [4.80216783e-15 1.02923954e-15]
V 16 50 independent adaptive quadratures: max abs tent-vs-moving [4.97379915e-14 2.22044605e-15] max abs RB-vs-moving [1.08002496e-12 3.88578059e-14]
relative max [7.88709082e-16 5.09003622e-16]
```
Initial list abs print failed after V12 calculation; np.abs correction and both volumes completed. No claim of rigorous numerical error enclosure, independent worker review or chain mixing. This strengthens local estimator identity, not a physical breakthrough. Last substantive execution 20:47:41 UTC; total wall from pickup 1110s including archive publication and source retrieval. Actual active seconds/constructive fraction not independently metered, ten active minutes still not certified; no idle padding. Main report's 536s proxy applies to earlier main calculation only. No schedule or archive changes.
