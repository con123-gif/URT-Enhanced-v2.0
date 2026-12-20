"""Sound on the faithful-rule medium? KPM structure factor of the plain copy rule (massless) on the faithful
3D cluster, against the restricted cluster. Peak position vs q tells whether a wave disperses (a light cone)."""
import numpy as np, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import copy_rules_sqw as S
import copy_rules_cluster as C
_orig = C.cluster
def faithful(D, N):
    z = np.load(os.path.join(HERE, f'faithful_D{D}_N{N}.npz')); return z['P'], z['E']
qs = [0.0, 0.3, 0.6, 0.9, 1.2, 1.5, 1.8]
for name, fn in (('faithful', faithful), ('restricted', _orig)):
    S.cluster = fn
    print(f"== {name} N=8000 ==", flush=True)
    r = S.run(3, 8000, ['scalar'], qs, ndir=4, sigw=3.0, M=1024)
