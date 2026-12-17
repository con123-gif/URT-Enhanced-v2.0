# E1/E2 native replay extension, 2026-12-17 18:47:59 UTC
Source: Dec 9 excitation replay collisions/probe.py (git blob 5585dd1ec21712ff45a69098f1acf56d5ce98a7a), native/nov7.py (blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348). Read Dec 8 hidden exchange archive and repository STATE, RESEARCH_STATE, PROGRAMME, registry and initial allocation excerpts. Latest manager handoff not retrieved.
The native vertex products and 24 winding modes are used within the inherited external Lorentzian Born/remixing model, not a derivation of that model. F and R are forward and reverse rates, a and b column sums. dH/dt=-a H+R V, dV/dt=F H-b V. Detailed balance F D=R^T V (column weights). Total energy E sum(H,V) conserved exactly by column sums; numerical eigensolver drift below 3.1e-8. Full stationary measure proportional to (D,V). Unlike conditional parent occupancy, unconditional tagged P5 is D dot f / Z. No bath temperature or target inserted. Three preparations (33 winding18, 55 winding18, ordinary channel18) per shell.
E, parent fraction, unconditional P5, conditional P5, event P5, gap, kinetic w:
9.903332390751846, .034295616665954695,.01812771155542563,.5285722584315282,.14426851936206095,1.9032079877081982e-11,.22028407916374834
11.318450197287852,.045664196307850374,.023300227887746203,.5102515706323849,.1309653793512406,1.604894013418126e-11,.2445941251468945
19.80666478150369,.05855414120740854,.029370453573212937,.5015948140914217,.12107142816207454,2.4352706489901215e-12,.30342711514804344
Max TV after 25 inverse gaps 7.66e-10; reciprocity residual <=6.78e-21. Reservoir energy at equilibrium E*(1-parent fraction).
E2: fixed occupation and physical momentum redshifting with constant masses gives P=-dE_total/dVolume = sum p²(1/e1+1/e2)/(3 Volume). Thus w>=0, <=1/3. Constant density with fixed mean pair energy needs source Gamma/H=3(1+w), respectively 3.66085223749,3.73378237544,3.91028134544. This is a required source, not a derived creation mechanism. A closed total stress tensor must account for the source in another component or metric-dependent native interaction.
Reproduce: extract Dec9 replay; save below as extension.py; OPENBLAS_NUM_THREADS=1 python extension.py collisions/probe.py native/nov7.py.
```python
import sys,numpy as np
from pathlib import Path
from scipy.linalg import eigh
probe=Path(sys.argv.pop(1)); ns={}; exec(probe.read_text().partition("print('native active bands'")[0],ns)
for E in [ns['W'],ns['W']+np.sqrt(ns['A']).min(),2*ns['W']]:
 F,R,D,V,C=ns['calculate'](E,32,True)
 a=F.sum(0); b=R.sum(0); f=np.array([(s+t)/2 for s,t,k in ns['hs']]); Z=D.sum()+V.sum()
 pi=np.r_[D,V]/Z; L=np.block([[-np.diag(a),R],[F,-np.diag(b)]]); root=np.sqrt(pi); S=L*root[None,:]/root[:,None]; vals,U=eigh((S+S.T)/2); gap=-vals[-2]
 assert gap>0 and np.max(abs(L@pi))<1e-12
 print(E,D.sum()/Z,D@f/Z,D@f/D.sum(),(D*a)@f/(D@a),gap)
 for k in [18,90,114]:
  y=np.zeros(len(pi));y[k]=1; z=root*(U@(np.exp(25*vals/gap)*(U.T@(y/root)))); print(k,abs(z-pi).sum()/2,E*(z.sum()-1),E*z[len(D):].sum())
 masses=np.array([(ns['M'][s,k],ns['M'][t,k]) for s,t,k in ns['hs']]+[(ns['A'][i,k],ns['A'][j,k]) for i,j,k in ns['vs']]); x,y=masses.T
 e1=(E*E+x-y)/(2*E); e2=E-e1; p2=e1**2-x; w=pi@(p2*(1/e1+1/e2))/(3*E); assert 0<=w<=1/3
 print(w,3*(1+w))
```
Manager register proposal: E2 metric variation of native interaction, owner Energy Exchange, checker Entropy Dynamics and Independent Audit. Inputs native volume-dependent action and transfer clock. Next test differentiate spectrum under uniform scale with all couplings fixed by action, include interaction stress; closure conserved total energy budget and independently derived pressure. E1 still needs polarization-resolved evolution without imposed remixing and inter-shell redistribution. No independent review, ten-minute active duration not established; no RH changes.