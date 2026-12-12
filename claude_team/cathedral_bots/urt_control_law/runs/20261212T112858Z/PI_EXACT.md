# Exact sign-flipped control and checkpoint receipt
Independent exact-rational control after the report: run the following in the unpacked replay directory with pinned nov7.py (NumPy/SciPy):
```python
from pathlib import Path
exec(Path('monitored.py').read_text().split('# For every edge')[0])
D[66,86]*=-1; D[86,66]*=-1
B=-D*(D@D@D)
scores=[sum(Fraction(int(B[a,b]),3) for a,b in zip(p,p[1:])) for p in paths[89]]
co=sum(abs(x-sum(scores)/len(scores)) for x in scores)/(2*len(scores))
print('pi-control exact scores',sorted(scores),'TV',co)
assert co==Fraction(6,13)
```
Executed exact output scores: -15, -43/3, four copies of -41/3, six copies of -37/3, -11. TV coefficient 6/13. This uses a literal sign flip rather than floating exp(i*pi).
REPORT.md commit 43b299a6565057b33af73f60ebc3320d232d3041, readback blob 27bddedfeaf792680505b456c26e0856408f44b4 and identical text verified. All replay chunks verified. Private unique checkpoint ZIP uploaded successfully with original pinned source, five replay scripts, exact stdout, proof summary, pi_exact script/output and reproduction instructions; no private IDs published. Final exact control/checkpoint packaging completed by 11:45:02 UTC; full wall interval 16m04s includes writing and connector work, principal calculation interval only 5m37s and active research duration not independently metered. No claim 600s active or 80% verified. No physical promotion, no RH or schedule changes.
