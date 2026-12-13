# Supplement — sharper normalized-measure envelope and publication receipt

The full report and replay were committed append-only and read back exactly: replay commit a3cc4429c24dde391c35fc563cc0cc80ad73957d, blob a8859177ca90b1c753e54406ad9c9784ab31fb40; report commit b4120d5e27a48610dcfc11fe008a3b6f8c3212ab, blob 55e36e314e45ed0e7ed66b8c0023c3d85923acf1. Replay SHA256 4be61ad17060799de32dba2f2e54759b584ebe70c35554786fbb2271ea517607. Private unique checkpoint copies saved successfully.

After report publication, sharpen the uniform patch bound without additional model assumptions. If |log w_h-log w_center|<=a pointwise, the normalized density ratio R lies in [m,M] with M/m<=exp(2a) and E_center R=1. For fixed endpoints, E|R-1|<=2(1-m)(M-1)/(M-m) by the secant inequality for |R-1|. Maximizing under the ratio constraint gives m=exp(-a), M=exp(a), hence for |O|<=1, |E_h O-E_center O|<=2 tanh(a/2). This improves exp(2a)-1 in the report. Tested exact same analytic per-mode envelope, conventional binary64 (not formal outward intervals). Wider boxes retain negative conditional harmonic:
```
from patch_bound import envelope
from math import tanh
for L,d,c in [(6,2e-5,-.0590276197813928),(6,2.5e-5,-.0590276197813928),(8,.001,-.4837533142370808),(8,.002,-.4837533142370808),(8,.0022,-.4837533142370808)]:
    a,z,g=envelope(L,d); b=2*tanh(a/2)
    print('sharp',L,d,a,b,c+b,z,g)
```
Executed output:
```
sharp 6 2e-05 0.04191895645155775 0.04191281920127707 -0.017114800580115733 0.22682787406814958 0.7325588470106705
sharp 6 2.5e-05 0.0524031365278002 0.05239114784815354 -0.006636471933239262 0.22683207465218017 0.7325419904349538
sharp 8 0.001 0.20915542606433896 0.20839627092029947 -0.27535704331678135 0.24228629032505414 0.6832450205352107
sharp 8 0.002 0.42552892328779235 0.41922205097853044 -0.06453126325855035 0.2430882506995506 0.6806674431110492
sharp 8 0.0022 0.4696890845799795 0.4612406569661161 -0.022512657270964687 0.24324895575340788 0.6801521499390188
```
Scope unchanged: conditional temporal harmonic on toron submanifold, not full native Gauss measure, physical coupling, or independently validated breakthrough. For L8 sign images, cos(h_i/2)>0 on these boxes. Full spatial weight outside boxes and inhomogeneous link support not controlled. D2 should independently evaluate interval bounds and C1/S1/J1 must establish the common native transfer and actual spatial source. No RH or schedule change. Last calculation 10:37:47 UTC, 625s elapsed from pickup including retrieval/coding/publication; active research time and constructive percentage not metered, no idle padding. Report's earlier 479s calculation proxy was superseded by this executed supplement; do not claim ten active minutes were independently certified.
