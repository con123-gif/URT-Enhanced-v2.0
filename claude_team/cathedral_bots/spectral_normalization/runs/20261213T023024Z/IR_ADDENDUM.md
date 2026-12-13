# N1 native temporal IR addendum (02:42:24 UTC)

Same conditional diagnostic as REPORT section 3, no new physical input. For c=s2/s1, limiting t density p_c(t) proportional to (1+t²)^-47(1+4t²/c²)^-2, relative twist response R(c)=E[1504 t²/((1+t²)(c²+4t²))]. This shifts only the ordinary-null factor, not a common gauge source. At c=2, p_2 proportional to (1+t²)^-49, so the exact beta integral E[t²/(1+t²)^2]=97/9800 and E[t²]=1/95. Hence R(2)=4559/1225 and common shift scaled contact/cov each 4753/50, exactly equal. For c->0 use t=c u, density dominated by (1+4u²)^-2; response product bounded by 376, converges to 1504u²/(1+4u²), yielding R(c)->94 from E[(1+4u²)^-1]=3/4. For c->infty density dominated by (1+t²)^-47 and c² times integrand bounded by 1504, giving c² R(c)->1504/(2*47)=16. Dominated convergence justifies both limits. Thus the ambiguity is exact and cannot be removed by numerical integration precision; any physical use needs a principle selecting or eliminating the regulator ratio. No assignment of this coefficient to alpha or the physical pole.

Original null shifts are not the local U(1) gauge action. At fixed angles, an additive shift w_j in an internal null direction leaves the kinetic term invariant iff w_{j+1}=exp(i q theta_j)w_j, whose periodic solution is nonzero only if exp(i q alpha)=1. At generic holonomy there is no such translation symmetry. Even where it exists, a global free shift does not follow as a redundancy from the native U(1) phase transformation. Gauge-invariant radial norm distinguishes the divergent null configurations. A projection removing all null coordinates at every holonomy is therefore an additional restriction, not a demonstrated quotient by the native phase gauge group. This is a precise constructive test for B1/J1/G1: derive the physical constraint generator or alternative normalized boundary preparation, then verify gauge-invariant correlator equivalence.

Reproduce with `python ir_exact.py` (SymPy, mpmath). Exact executed stdout:

```text
c=2 exact beta ratios 97/9800 variance 1/95 relative 4559/1225 common contact/cov 4753/50
c->0 relative limit 94 c->infty c^2 relative limit 16
c 0.001 relative 93.99773834730632 c^2 relative 9.399773834730632e-05
c 0.01 relative 93.7889629218701 c^2 relative 0.00937889629218701
c 0.1 relative 82.1991105703047 c^2 relative 0.821991105703047
c 1.0 relative 12.484832642882514 c^2 relative 12.484832642882514
c 2.0 relative 3.7216326530612247 c^2 relative 14.886530612244899
c 10.0 relative 0.15950980826007125 c^2 relative 15.950980826007124
c 100.0 relative 0.0015999507713581709 c^2 relative 15.999507713581709
c 1000.0 relative 1.5999995076925204e-05 c^2 relative 15.999995076925204
```
