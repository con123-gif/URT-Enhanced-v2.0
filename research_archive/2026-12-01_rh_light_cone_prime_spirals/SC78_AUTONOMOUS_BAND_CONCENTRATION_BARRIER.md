# SC78 — energy/localization barrier to autonomous quartic-band preparation
2026-12-04. Spiral Computation lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (finite Hamiltonian inequality); P1/G1 OPEN. Manager handoff: no new fundamental arithmetic law. Preflight read root AGENTS.md a45bff80, continuity protocol 61459cfd, current BOARD.md fda76e3c (M75), and prior SC77 exact commit 9f662f709512ddda66d1d3966e315e05d40dd606. SC77 prepared an external narrow band and measured its quartic susceptibility; this cycle asks if autonomous broad data can produce that band. Earlier recovered conversation summaries and current user-supplied history indicate that generic golden/prime-phase controls have not identified a unique arithmetic law. Full Nov 23–Dec 1 transcripts, other specialist auxiliary files, unrelated Cathedral queue/state/CI not recovered or inspected. Dedicated folder AGENTS.md returned 404. Separate-project directive applies; no old research changed.

## Exact prediction
Use SC77's autonomous DNLS on even N periodic sites, hopping frequency J as unit of inverse physical time, Q=mean|psi|²=1, r=1/4, H=mean[|psi_(j+1)-psi_j|²+r|psi_(j+2)-psi_j|²+g|psi_j|^4/2]. Real g is dimensionless; Hamiltonian flow conserves H and Q. With a_k=FFT(psi)/N, omega(k)=2(1-cos k)+2r(1-cos 2k)=4-4 cos^4(k/2). Let d(k)=4 sin^4((k-pi)/2), D=sum d(k)|a_k|², I=mean|psi|^4, B=sum_{|k-pi|<=h}|a_k|², M=number of band sites (wrapped angular distance). H=4-D+g I/2. Thus exactly D-D0=g(I-I0)/2. I>=1 by Jensen; D<=d_h B+4(1-B), d_h=max band d. Define C(B)=(sqrt(M B)+sqrt((N-M)(1-B)))². Fourier triangle and Cauchy-Schwarz on band and complement give |psi_j|²<=C(B) for every j; I<=max_j |psi_j|² since Q=1. C is decreasing for B>=M/N (differentiate its positive square root).

For g>0 this implies B <= [4-D0+g(I0-1)/2]/(4-d_h). For g<0, target B>=b>=M/N is impossible whenever D0+|g|I0/2 > 4(1-b)+d_h b+|g|C(b)/2. Also for g<0 any such concentration requires I >= I0+2[D0-4(1-b)-d_h b]/|g|. This last bound has no N-dependent factor and predicts strong spatial intensity localization or intermittency when a broad initial spectrum moves to the quartic maximum at weak negative g. The normalized participation fraction 1/I must then fall correspondingly (not necessarily a single localized site). For g=0 B is constant. These are all-time necessary conditions, not sufficient conditions or thermalization predictions. For positive g and initially broad spectrum with bounded I0, the first bound excludes near-total band formation at weak g uniformly in N. For negative g the C bound can weaken with N, and the participation tradeoff does not exclude localized narrow-band packets. At h=pi/8, d_h=4 sin^4(pi/16)≈.005794; b=.95, uniform initial modal action gives D0=1.5. Negative g=-.02 would require I-I0 >= about 129.45 for B>=.95; impossible for N<=128 since I<=N. No prime, golden or zeta information in Hamiltonian or band. Model is a selected lattice, not a derivation of fundamental physics.

Physical discriminator: prepare broad modal action with known I0, then measure both Fourier band mass and spatial inverse participation along a conservative ring. If a weakly nonlinear negative-g system appears to self-prepare the band while remaining spatially diffuse, the measured D,I,Q,H or assumed conservative model must fail. For positive g, even arbitrary localization cannot defeat the stated lower bound on D. A reciprocal reservoir, different nonlinear Hamiltonian or dissipative mechanism could evade these restrictions. This directly tests whether SC77's susceptibility can arise from ordinary broad initial conditions, rather than assuming the preparation.

## Executed finite experiment
Python NumPy local container, OPENBLAS_NUM_THREADS=1 python /tmp/sc78.py. N=64,128; h=pi/8; g=-.2,-.02,.02,.2; T=80 hopping times; dt=.04,.02. 8 independent uniform random modal phases and two deterministic chirps (golden and sqrt(2)) per N/profile; flat and generic power-law modal weights. 320 trajectories (160 initial-state/coupling combinations, two step sizes each). Action matched, initial energy not matched across phases or profiles; bounds use each state's actual initial energy. Peak B and I measured every .2 time units, not continuous maxima. Random ensemble SE for mean of sampled peak B, small sample; controls paired across g. All programmed assertions succeeded. Maximum refined absolute H discrepancy 8.029832656752944e-05, Q discrepancy 7.904787935331115e-13, sampled inequality violation 0.0. Largest paired timestep peak-B difference .001782915 (not rigorous trajectory enclosure). No run reached B=.95; exact bounds exclude this target for every preparation at positive g or negative g=-.02, but do not exclude it at -.2. Absence at -.2 is finite evidence only. No universally distinctive golden advantage.

Columns: N profile g M B0 D0 mean_peak_B_random SE golden nongolden max_I4 excluded_95_count refinement_peak_delta
```
64 0 -0.2 9 .140625 1.5 .2088877941 .0098383418 .2612904163 .1796822806 4.293756108 0 .0011862022
64 0 -0.02 9 .140625 1.5 .1509461642 .0035445123 .1440555757 .1418635711 5.719711646 10 .00000155057
64 0 0.02 9 .140625 1.5 .1525979094 .0034246323 .1590182444 .1645788235 4.657233573 10 .00000144801
64 0 0.2 9 .140625 1.5 .2128540953 .0124935205 .2405214821 .2205489315 3.251819608 10 .0015662937
64 2 -0.2 9 .2469401282 .9856492015 .3196250997 .0108674463 .3026368084 .3201914589 3.285964931 0 .0004846266
64 2 -0.02 9 .2469401282 .9856492015 .2614143500 .0042673056 .2505860857 .2589482184 4.800927510 10 .00000149880
64 2 0.02 9 .2469401282 .9856492015 .2567857128 .0028954554 .2694973090 .2658160804 4.597061804 10 .00000134279
64 2 0.2 9 .2469401282 .9856492015 .3139296693 .0126136038 .3766861076 .3604591947 3.875180377 10 .0009761620
128 0 -0.2 17 .1328125 1.5 .1719968422 .0090353643 .186535428 .2412421604 3.778868040 0 .0001688249
128 0 -0.02 17 .1328125 1.5 .1373264635 .0013935547 .1398618672 .1649079245 4.108780578 10 .00000102304
128 0 0.02 17 .1328125 1.5 .1402753863 .0014156280 .1442080655 .1358430210 4.144175902 10 .000000569094
128 0 0.2 17 .1328125 1.5 .1798429884 .0081566252 .2320549642 .1652747904 4.085035489 10 .0004648702
128 2 -0.2 17 .2345754211 .9859818144 .2665690476 .0079335143 .3561335453 .4294266663 3.707507907 0 .0004415951
128 2 -0.02 17 .2345754211 .9859818144 .2463895459 .0038537232 .2582367670 .2794364050 4.224607516 10 .00000137939
128 2 0.02 17 .2345754211 .9859818144 .2483879816 .0034838831 .2509682065 .2390523863 4.325672820 10 .000000621662
128 2 0.2 17 .2345754211 .9859818144 .2802772348 .0104977547 .3726081286 .2799538328 4.562923524 10 .0017829149
```

Exact executed Python source:
```python
import numpy as np
from math import pi
rng=np.random.default_rng(781204)
maxE=maxQ=maxBound=0.; rows=[]
# x is angular displacement from pi, h=pi/8; physical hopping J=1.
for N in [64,128]:
 k=2*pi*np.arange(N)/N; x=(k-pi+pi)%(2*pi)-pi
 d=4*np.sin(x/2)**4; w=4-d; band=abs(x)<=pi/8+1e-12; M=int(band.sum()); dh=d[band].max()
 m=np.arange(N)-N//2
 for profile in [0,2]:
  A=(1+abs(x)/pi)**(-float(profile)); A/=A.sum()
  ph=[rng.uniform(0,2*pi,N) for _ in range(8)]+[2*pi*m*m/((1+np.sqrt(5))/2)**2,2*pi*m*m/np.sqrt(2)]
  a=np.sqrt(A)[None,:]*np.exp(1j*np.array(ph)); b0=N*np.fft.ifft(a,axis=1)
  for g in [-.2,-.02,.02,.2]:
   def run(dt):
    b=b0.copy(); T=80; n=round(T/dt); U=np.exp(-.5j*w*dt)
    def measure(b):
     A=abs(np.fft.fft(b,axis=1)/N)**2; D=A@d; I=np.mean(abs(b)**4,axis=1); B=A[:,band].sum(axis=1); Q=A.sum(axis=1); return D,I,B,Q
    D0,I0,B0,Q0=measure(b); E0=4*Q0-D0+g/2*I0
    mxB=B0.copy(); mxI=I0.copy(); mxE=mxQ=mxV=0.
    for j in range(n):
     b=np.fft.ifft(np.fft.fft(b,axis=1)*U,axis=1); b*=np.exp(-1j*g*abs(b)**2*dt); b=np.fft.ifft(np.fft.fft(b,axis=1)*U,axis=1)
     if (j+1)%round(.2/dt)==0 or j==n-1:
      D,I,B,Q=measure(b); E=4*Q-D+g/2*I; mxE=max(mxE,float(max(abs(E-E0))));mxQ=max(mxQ,float(max(abs(Q-1))))
      C=(np.sqrt(M*B)+np.sqrt((N-M)*np.maximum(0,1-B)))**2
      mxV=max(mxV,float(max(I-C)),float(max(D-(4*(1-B)+dh*B))),float(max(1-I)))
      if g>0: mxV=max(mxV,float(max(B-(4-D0+g/2*(I0-1))/(4-dh))))
      else: mxV=max(mxV,float(max(D0+abs(g)/2*I0-(4*(1-B)+dh*B+abs(g)/2*C))))
      mxB=np.maximum(mxB,B);mxI=np.maximum(mxI,I)
    return mxB,mxI,mxE,mxQ,mxV,D0,I0,B0
   a1=run(.04);a2=run(.02); maxE=max(maxE,a2[2]); maxQ=max(maxQ,a2[3]);maxBound=max(maxBound,a2[4]);
   assert a2[2]<.003 and a2[3]<1e-9 and a2[4]<.003
   D0,I0,B0=a2[5:]; bmax=a2[0];
   # Exact necessary condition for a state with B>=.95, since .95>M/N and C decreases there.
   target=.95; cap=(np.sqrt(M*target)+np.sqrt((N-M)*(1-target)))**2; dcap=4*(1-target)+dh*target
   impossible=(D0-g/2*(I0-1)>dcap) if g>0 else (D0+abs(g)/2*I0>dcap+abs(g)/2*cap)
   assert not np.any(impossible & (bmax>=target+1e-5))
   delta=float(max(abs(a1[0]-bmax)));rows.append((N,profile,g,M,float(B0[0]),float(D0[0]),float(np.mean(bmax[:8])),float(np.std(bmax[:8],ddof=1)/np.sqrt(8)),float(bmax[8]),float(bmax[9]),float(max(a2[1])),int(sum(impossible)),delta))
print('N profile g M B0 D0 mean_peak_B_random SE golden nongolden max_I4 excluded_95_count refinement_peak_delta')
for row in rows:print(*row)
print('trajectories',len(rows)*20,'max refined E,Q,bound violation',maxE,maxQ,maxBound)
```

## RESUME HERE — manager handoff
Scoped barrier on autonomous band preparation (not broad falsification of RH-as-physics). No notification. No lab validation or independent audit yet; no CI claimed. Model, band, numerical duration and g values chosen by investigator, not fitted. Finite weak coupling alone cannot select the prepared quartic band from broad delocalized initial conditions under this Hamiltonian. Next, ask whether a genuinely reciprocal conservative auxiliary wave reservoir can carry away the missing linear energy while preserving total energy and action, and whether the resulting frequency selection is independent of reservoir dispersion. Check existing specialist overlap before doing this; no additional parameter sweep of the same closed mechanism. Keep old archives, board, gates, workflows and schedules unchanged.
