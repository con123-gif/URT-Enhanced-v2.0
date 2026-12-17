# N1 covariance benchmark, 2026-12-17T19:35:41Z
Conditional compact face model, not native full action. Archived positive_bare.py supplies b=1/2 quadratic face weight; cosine completion and one shared angle are declared extensions. No target insertion. For normalized Haar measure exp(-S)/Z, F''=<S''>-Var(S'). Single face and common twist on two faces vanish by change of integration variable. Opposite twist gives Z=e^(-2b) I0(2b cos A), F''=2b I1(2b)/I0(2b). This tests screening and source direction, not a physical charge. At 256 points: single dia 0.12124980629040094 covariance 0.12124980629040097; common two-face dia 0.44638996589653446 covariance 0.44638996589653457; opposite dia 0.44638996589653446 covariance zero, finite difference 0.44638984020295425. All 12 checks passed. N2 scale matching remains open. Source: private 8 Dec hidden exchange package, final_two/positive_bare.py; repository STATE.md blob 186b6f25aaa2dd7d52825ae9d4241f89e100fdab, docs/RESEARCH_STATE.md 3e308e61b16e9b270f3ad036d564d14143ebaafd. Latest manager handoff and remaining packages not retrieved in this limited run. Ten-minute active duration not verified. Next: gauge-pole worker supplies stable full action and normalized measure; spectral worker computes conserved Wilson source covariance at two momenta, audit checks Ward and independent finite differences; closure requires physical scale and controlled truncation. No RH changes. Reproduce with Python numpy scipy:
```python
import numpy as np
from scipy.special import iv
b=.5
for n in (32,64,128,256):
 t=2*np.pi*np.arange(n)/n
 for signs in ([1],[1,1],[1,-1]):
  s=np.array(signs); m=len(s); w=np.exp(-m*b*(1-np.cos(t)));w/=w.sum()
  J=b*s.sum()*np.sin(t); D=m*b*np.cos(t)
  dia=w@D; cov=w@(J*J)-(w@J)**2
  def F(a):return -np.log(np.exp(-b*np.sum(1-np.cos(t[:,None]+a*s),axis=1)).mean())
  h=1e-3; fd=(F(h)+F(-h)-2*F(0))/h**2
  exact=0 if abs(s.sum())==m else m*b*iv(1,m*b)/iv(0,m*b)
  assert abs(dia-cov-exact)<1e-13 and abs(fd-exact)<1e-6
  print(n,signs,dia,cov,dia-cov,fd)
```
