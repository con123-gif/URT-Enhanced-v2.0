#!/usr/bin/env python3
"""Q161 toron-resolved delayed acceptance on the full compact nonflat determinant.
Conditional numerical construction; manager independent reproduction requested.
No gate closure, no notification. 2026-12-09.
Provenance: preceding gauge_pole bundle commit e4e3c00424ab64ecfe605f3b7f365ab2c9661002,
claude_team/cathedral_bots/gauge_pole/runs/20261208T232053Z/certificate_bundle.py.
Extract that bundle into a NEW directory, copy this file into it as delayed.py.
Unchanged native.npz SHA256 645a2054d05b628f9077c83b7c7ddb558f3a023741f2a379a98f8ea217a69f5a;
vacuum.py 2712595a5f377147eeda9a47c6bcc2bd495d1878a3e6d3559d6eb36dd07c96d6;
volume.py 0f7975a3fc2d9e0bb0ca701be28b08d8d2c9fb867b3cccb50ebd5198fdec7eac;
results.json f851a7494f4c0d2956943ef85887493ee9e02135d01a50dbd5e2028e365cd3c9.
Q125 source and v61 source checksums retained in preceding report. All 888 internal
modes (numerically degeneracy-compressed), original charge multiplicities and compact
period 6pi. No bare action, no target, no Delta, no spectral divisor. kappa=.005 is
unselected inherited control, kappa=0 is independently executed comparison.
Read Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and RESEARCH_STATE
3e308e61b16e9b270f3ad036d564d14143ebaafd (tail retrieved; prior lane source definitions
reused); read all seven Dec 8 package openings and previous private checkpoint.
Read spectral_normalization sibling HANDOFF commit 114bcd81f901fe1c5b1220b4f14f1a0ca1fccebd:
Stein score correction complements rather than replaces this sampler. No manager
independent review yet.

DERIVATION: exact target on maximal-tree torus chart pi proportional exp(-S(center+x)).
Surrogate T(x)=V*S_uniform(center+mean(x))+Q(x-mean(x)), where Q is native saddle
quadratic form, no fitted coefficients. On chart, q(y,x)/q(x,y)=exp(lp).
pCN Gaussian ratio exp(Q(y)-Q(x)); circle uniform/wrapped-normal ratio 1;
temporal histogram proposal ratio p(old)/p(new). Reject outside chart. For each
fixed component kernel let a=T(x)-T(y), b=S(x)-S(y), c=lp. Stage1 log r1=a+c,
stage2 log r2=b-a. min(1,exp(r1))*min(1,exp(r2)) divided by reverse factor
equals exp(r1+r2)=exp(b+c), exactly by min(0,r)-min(0,-r)=r. Thus each component
satisfies detailed balance for true compact determinant; deterministic scan preserves
it (not necessarily reversible). Surrogate only proposal efficiency; not a new
physical action. The measurable chart is relative to fixed center, no action changes.
No global mixing or continuum claim. Uniform exact action plus nonconstant harmonic
approximation captures strong toron variations absent from pure quadratic.

REPRODUCE (numpy/scipy, prior bundle):
OPENBLAS_NUM_THREADS=1 python -u delayed.py 6 512 0 1
OPENBLAS_NUM_THREADS=1 python -u delayed.py 6 512 .005 1
OPENBLAS_NUM_THREADS=1 python -u delayed.py 6 512 .005 0
OPENBLAS_NUM_THREADS=4 python -u delayed.py 8 24 .005 1
First two completed. Direct 512 run interrupted with 512 and 406 steps (last log at
400); 8x4 pilot interrupted with 4 saved steps. Do not fabricate complete outputs.
The earlier 128-step kappa=0 trial incorrectly reused the .005 proposal Hessian due
to quote mismatch in cache rename; still a valid MH kernel but not the intended
reference, corrected and discarded for comparisons. Both corrected Hessians positive.
Prior H6.npy cache not used by fixed script. Raw arrays/logs retained in private backup.
Numerical proposal choices: angles, bins, scan order, seeds and burn-in are not
physical coefficients. None selected using measured targets.

EXACT CAPTURED NUMERICAL SUMMARY (corrected):
6x2^3, 2 chains x512 each, 768 retained each model after first 128 per chain.
kappa=.005: exact evals 753 (including two initial), stage1 count 751, accepted 722.
Power 0.00024864108926009695, chains 0.00022683934501440558,0.00027044283350578834.
Gaussian 0.00024231746561740518; finite inverse diagnostic 2560.3964906284255.
Block8 SE 3.4016465085990154e-05; block16 SE 3.999592892640138e-05.
Loops [0.9916356700608518,0.9916302510364775,0.9916234414740198,
0.9838773147818559,0.9834284511098232,0.9832507254872769].
kappa=0: exact evals 746, stage1 count 744, accepted 721.
Power 0.0002814187704249927, chains 0.00030542137532359,0.0002574161655263954.
Gaussian 0.0002418546505165557, finite inverse diagnostic 2262.1794964357623.
Block8 SE 3.466807177530312e-05, block16 SE 4.4506005116062024e-05.
Loops [0.9915856255336545,0.9915847725701528,0.9916667214265161,
0.9837193061565691,0.9833400400518277,0.9833145423298539].
At matched slice steps [128:400) in both .005 chains (544 retained per method):
DA exact proposals 395, accepts 382, power .0002725040150739907;
direct exact proposals 539, accepts 379, power .00033757800028699525.
Thus 26.7% fewer expensive evaluations in matched slice and no measured loss
of acceptance count. Not a certified mixing/ESS speedup. Direct power has chain
disagreement and different point estimate. Correlated finite samples, no equilibrium
error guarantee. 1000 independent detailed balance scalar checks passed.
8x4^3 positive metric min .015402344994806291; Gaussian powers
.0001660838464310964 and .0008278083801527332 at modes [4,2,2,0] and [1,1,0,0].
Four pilot steps accepted; no equilibrium inference. Dense eigenvalue bottleneck
not solved at large volume. For scope, actual physical charge-one pole remains
unproved: need history/gauge joint measure, kappa selection, continuum and scale.
Next repair: replace dense global spectral solve with exact low-rank localized
link determinant ratios, cached sparse shifted resolvents and Woodbury updates;
compare cost and errors to dense, then use low modes + sibling Stein identity.
No RH work. Original sources and other workers untouched.
"""
import sys,time
from pathlib import Path
start=time.monotonic(); kap=float(sys.argv[3]); delayed=bool(int(sys.argv[4])); tag='da' if delayed else 'direct'
p=Path(__file__).with_name('volume.py'); code=p.read_text().split('allrows=[]')[0]
code=code.replace('compressed(.005)','compressed(kap)').replace('[0 if nt==6 else 1]','[(0 if nt==6 else 1)+(2 if kap==0 else 0)]').replace('f"H{nt}.npy"','f"H{nt}_{kap}.npy"')
exec(compile(code,str(p),'exec'))
def surrogate(center,x):
 u=x.mean(axis=0);return V*obj(center[0]+u,pd,mm,w)[0]+quad(x-u)
rg=np.random.default_rng(1337)
for _ in range(1000):
 a,b,c=rg.normal(size=3);r1=a+c;r2=b-a
 assert abs(min(0,r1)+min(0,r2)-min(0,-r1)-min(0,-r2)-(b+c))<1e-12
allrows=[];evals=0
for chain in range(2):
 rng=np.random.default_rng(202612090020+nt+100000*chain);center=(-1)**chain*a0;x=np.zeros_like(a0);sx=action(center);evals+=1;tx=surrogate(center,x);qx=quad(x);rows=[]
 theta=np.array([.8,1.3,1.3,.8]);logp=-V*np.array([obj(center[0]+D[:,0]*Ls[0]*(i+.5)/bins,pd,mm,w)[0] for i in range(bins)]);logp-=logp.max();pw=np.exp(logp);pw=(1-1/bins)*pw/pw.sum()+1/bins**2
 for step in range(N):
  kind=step%8
  if kind>=4:
   d=kind-4;t=coord(x,d)
   if d==0:
    b=rng.choice(bins,p=pw);new=(b+rng.random())*Ls[d]/bins;lp=np.log(pw[binid(t,d)]/pw[b])
   else:
    stepdelta=rng.uniform(-Ls[d]/2,Ls[d]/2) if rng.random()<1/16 else rng.normal(scale=sig[d]);new=(t+stepdelta)%Ls[d];lp=0.
   y=chart(x+(new-t)*directions[d])
  else:
   mask=masks[kind];fx=fft(x);fn=fft(apply(noise,rng.normal(size=x.shape)));fx[mask]=np.cos(theta[kind])*fx[mask]+np.sin(theta[kind])*fn[mask];y=ifft(fx);lp=quad(y)-qx
  u1,u2=np.log(rng.random(2));passed=False;accepted=False;r1=r2=dy=np.nan
  if in_chart(y):
   ty=surrogate(center,y);r1=-(ty-tx)+lp
   if not delayed or u1<r1:
    passed=True;sy=action(center+y);evals+=1;r2=-(sy-sx)+(ty-tx);dy=sy-sx
    accepted=u2<(r2 if delayed else r1+r2)
    if accepted:x,sx,tx,qx=y,sy,ty,quad(y)
  rows.append([kind,int(passed),int(accepted),r1,r2,dy,sx-S0,tx-S0,*measure(center+x),*loops(center+x)])
  np.save(base/f'delayed_{tag}_{nt}_{kap}_{chain}.npy',np.array(rows))
  if step%8==7:print('checkpoint',tag,nt,kap,chain,step+1,'exact_evals',evals,'accept',np.mean(np.array(rows)[:,2]),'elapsed',time.monotonic()-start,flush=True)
 allrows.append(np.array(rows)[N//4:])
raw=np.array(allrows);print('summary',tag,nt,kap,'retained',raw.shape,'evals',evals,'elapsed',time.monotonic()-start,flush=True)
for k in range(8):
 subset=raw[raw[:,:,0]==k];print('kind',k,'stage1',subset[:,1].mean(),'accept',subset[:,2].mean(),'stage2 conditional',subset[:,2].sum()/max(1,subset[:,1].sum()),flush=True)
for i,(_,_,v,k) in enumerate(obs):
 power=raw[:,:,8+6*i];print('power',k.tolist(),power.mean(),'chains',power.mean(axis=1).tolist(),'Gaussian',v,'finite_inverse',4*np.pi/(sum(k[1:]**2)*power.mean()),flush=True)
 for b in (8,16):
  if power.shape[1]>=2*b:
   z=power[:,:power.shape[1]//b*b].reshape(2,-1,b).mean(axis=2).ravel();print('block',b,'se',z.std(ddof=1)/np.sqrt(len(z)),flush=True)
lp=raw[:,:,8+6*len(obs):];print('loops',lp.mean(axis=(0,1)).tolist(),'chains',lp.mean(axis=1).tolist(),flush=True)
if n>=4:
 u=lp.mean(axis=(0,1)).reshape(2,3,2);print('Creutz',(-np.log(u[1,:,1]*u[0,:,0]/(u[1,:,0]*u[0,:,1]))).tolist(),flush=True)
