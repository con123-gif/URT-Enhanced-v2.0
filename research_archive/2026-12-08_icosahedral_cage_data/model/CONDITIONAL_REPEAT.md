# Field-uniform probability of a repeated departure port

For the specified exponential current scatterer, the conditional probability of a repeat after **any** departure is at most **129/868 ≈ 0.148618**. This is the sharp supremum over initial ports and fields. It applies before stationarity. The stored-sign model has supremum **1/4** before stationarity. These bounds concern consecutive physical departures under the specified transition rules.

Write $K=(6I-A)^{-1}$, $f=(6I-A)s$, $z=e^{2u}>0$ and $q_f=2z^f/(1+2z^f)$. For previous departure $i$, the probability of routing to a positive port is $r_i=\sum_v K_{iv}q_{f_v}$. The destination is uniform among the eight positives or the four negatives, so the repeat probability is $r_i/8$ or $(1-r_i)/4$, respectively. A positive origin gives the direct bound $1/8$.

For a negative origin let $\alpha=\sum_{v:f_v>0}K_{iv}$. Exact enumeration of all 30 relative ground layouts gives the following rows. Each occurs twice per layout. The four middle columns are $217$ times the returning probabilities in the four current classes.

| Origin current | −11 | −9 | +5 | +7 | $\alpha$ |
|---:|---:|---:|---:|---:|---:|
| −11 | 64 | 24 | 100 | 29 | $129/217$ |
| −9 | 24 | 71 | 84 | 38 | $122/217$ |

In both rows $r_i\ge 1-\alpha$. The inequalities for the three field ranges are as follows.

- If $0<z\le1$, the least positive-class routing probability is $2z^7/(1+2z^7)$. The greatest negative-class deficit $1-q_f$ is $z^9/(2+z^9)$. The former exceeds the latter because $4z^7\ge z^9$. The positive classes have greater total mass, $\alpha>1/2$, so their contribution offsets the deficit of all negative classes.
- If $z\ge1$ and $z^5\ge2$, each positive class has $q_f\ge4/5$. Thus $r_i\ge4\alpha/5\ge1-\alpha$.
- If $1\le z$ and $z^5\le2$, positive classes have $q_f\ge2/3$, and negative classes have $q_f\ge2/(2+2^{11/5})>1/4$. Thus $r_i\ge 2\alpha/3+(1-\alpha)/4>1-\alpha$.

The negative-origin repeat probability is at most $\alpha/4$. As $z\downarrow0$, negative-class probabilities tend to one and positive-class probabilities tend to zero, so the bound is approached. The larger of the two negative-origin values is $129/868$.

For stored-sign steering an initially negative port at $u\to+\infty$ repeats with probability approaching $1/4$. Arbitrarily long constant-port runs from that initial state approach probability $(1/4)^m$ for $m$ transitions. With a fixed known layout there is also a field-free conditional test. Given the entire sequence of signs and the initial port in a fixed-length record, the subsequent labels are independent and uniform within their sign class. Equal-sign edges have independent repeat indicators with success probability $1/8$ for $++$ or $1/4$ for $--$. Opposite-sign edges cannot repeat. This follows by exposing destinations in order. Each comparison has constant probability conditional on all earlier labels. Port-dependent censoring can invalidate retrospective conditioning on the sign record.

Run `python conditional_repeat.py` with SymPy to verify all exact geometric coefficients and both rational bounds for each origin.
