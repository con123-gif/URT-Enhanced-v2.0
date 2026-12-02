# PCE9 — autonomous relativistic recoil creates a logarithmic collision clock
2026-12-02 UTC. Internal manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped ideal-model theorem; P1 OPEN. Read AGENTS.md, continuity, manager BOARD blob 4dc838a31eb7c98e4e7b644fe98684870863676f through P-M9. PCE4 is NOT outstanding: file CONE_ENERGY_PCE4_2026-12-01.md blob 0307cc4ae6070b789f3b6a2e1b38c7dd7ca1a8bb, PCE5–7 recorded (PCE7 commit e58a4ce4536c32ccc77f4131efff4c495233db9d). PCE8 filename already exists (phonon conversion, blob 9ef7972aa2c615fe24f126de6af95c3773f5f065); create distinct PCE9 recoil file, no overwrite. This follows PCE7 collision question rather than duplicating phonon conversion, manager soliton/quantized coordinate, peer AS chiral multiport (blob 8b9c227af85b639a7a0b787ebd83f0be9c817651), zero-exclusion elastic resonators (990bb83f1665f9d813d5641ade28c9801252cc9b), or spiral rotor slips (7f3a7c14f353f991e2a2d2240b0f4e2a30683efa). No arithmetic inputs or fitting. No old files, board, protected workflows, gates or schedules edited. Full old transcripts not retrieved. No literature novelty claim.

## Physical dynamics and signed energy
One dimension, two free massive ideal reflecting point particles and a single massless messenger, isolated elastic collisions. Units c=1, mass M0, length L0, time L0/c, energy M0 c². Mirror masses mL,mR>0, rapidities yL,yR, velocities tanh y. Messenger energy e>0, direction d=±1. Initially separated D0>0, photon just inside left mirror moving right, yL<=yR. Conservation of null momentum components E±p at each hit gives exactly:
q=2e exp(-d y)/m, y'=y+d log(1+q), e'=e exp(-2d y)/(1+q), d'=-d.
Total Pplus=mL exp(yL)+mR exp(yR)+2e 1_(d=+1), Pminus=mL exp(-yL)+mR exp(-yR)+2e 1_(d=-1) conserved. Individual mirror impulse d(e+e'), signed work e-e' (can have either sign). In physical units q=2E exp(-d y)/(m_phys c²). This is an ideal single-photon point-collision model, not a prescribed time rescaling or classical continuous field.

Right reflections strictly increase yR; left reflections strictly decrease yL. Rapidities bounded by total energy, hence converge. Strict rapidity gap after first right hit; separation nondecreasing, flights finite since speeds subluminal, no finite-time accumulation since each flight >=D0/2. At complete round-trip starts j, e_(j+1)/e_j=exp(2(yL_j-yR_j))/[(1+qR)(1+qL)]<=r0<1 after first cycle. Each rapidity increment O(e_j), so remaining rapidity errors O(r0^j). The final two-mirror state has zero photon energy; solve conserved momentum exactly: W=sqrt(Pplus Pminus), Y=log(Pplus/Pminus)/2, p*=sqrt((W²-(mL+mR)²)(W²-(mL-mR)²))/(2W), yL*=Y-asinh(p*/mL), yR*=Y+asinh(p*/mR). W>mL+mR from positive initial photon energy and timelike mirror pair. Outward momentum sign follows from ordering. Thus r=exp[-2(yR*-yL*)] in (0,1), and e_(j+1)/e_j=r[1+O(r0^j)]. The summable relative errors imply e_j/r^j tends to a strictly positive finite constant.

## Geometry independently generates a clock and energy exponent
At left cycle start t_j, separation D_j, flight dtR=D_j/(1-vR_j), separation at right D_R=D_j(1-vL_j)/(1-vR_j). After recoil vR', return flight dtL=D_R/(1+vL_j). Hence
D_(j+1)/D_j=[(1-vL_j)/(1-vR_j)][(1+vR')/(1+vL_j)]=r^(-1)[1+O(r0^j)].
Next left recoil does not alter separation instantaneously. Thus D_j r^j tends to a positive finite constant. Full-cycle duration is D_j times a positive factor converging to a finite constant. Sum geometric durations (dominated convergence of backward geometric sums) to obtain t_j r^j -> positive finite constant. Therefore
log(t_j)/j -> 2(yR*-yL*), and e_j t_j -> C in (0,infinity).
Autonomous logarithmic event clock and universal -1 event-energy exponent, but a continuous, preparation-dependent log rate. C has physical units energy*time and depends on initial state. Square root of energy scales t^-1/2 but is only an energy-coordinate norm, not an independently derived detector amplitude or RH exponent. Total signed work on mirrors telescopes to initial photon energy; positivity does not constrain a complex arithmetic spectrum. No prime statistics or zeta modes arise. Generic prescribed-speed receding mirrors (external, not energy-conserving whole system) produce same late power law. Massive messenger control uses ordinary elastic COM reflection y' =2Yc-y for both massive particles; can fail to catch next mirror. No general finite stopping theorem asserted.

## Executed certificate
python /tmp/pce8.py exit 0, local binary64 exact-event formulas, no CI/lab. First attempt stopped at arbitrary hit e/W<1e-13 and failed stringent last-cycle asymptotic assertion in random case; corrected complete round-trip stopping at e/W<1e-15 and reran. Four deterministic, 32 seeded random finite-recoil cases, three prescribed-speed and five massive messenger controls. All final conservation/asymptotic assertions ran.
(mL,mR; yL,yR; e0): predicted r, last e ratio, last t ratio, slope, e*t:
(1,1;0,0;.05): .4118333471097142,.41183334710972236,2.4281666528887467,-1.0000000000006943,.09131488836468205
(1,1;0,0;.5): .07179676972449088,.0717967697244912,13.928203230272658,-1.0000000000000757,.20235026918962898
(1,1;0,0;2): .010205144336438035,.010205144336439207,97.98979485516833,-1.0000000000010774,.2659863237109204
(1,3;-.1,.15;.4): .14008206623449734,.140082066234502,7.138672543026071,-1.0000000000007128,.2590687007124064
Random r range .00651597367–.143907480, time ratio 6.94890910–153.469006, last e*t .108769903–.509872917. Max relative null-momentum conservation error 6.662e-16; random final e*t relative change <=1.863e-12. Deterministic 8–37 full cycles, random 8–18. Final energy/time ratios match predictions within asserted relative 1e-10/1e-8. Fixed speed (-.1,.1),(-.2,.3),(-.6,.4) slopes -1 within 1e-15 after 100 cycles. Massive messenger initial rapidity 2, both mirrors mass 1 at rest, messenger mass .01,.1,.5,1,2: hits before no further encounter 9,3,2,1,1; max normalized energy or momentum discrepancy 2.18e-16. Finite ideal-model results, not statistical tests.

## Reproduce
```python
import numpy as np
def run(m,ys,e,cycles=200):
    m=np.asarray(m,float); y=np.asarray(ys,float).copy(); x=np.array([0.,1.]); t=0.; d=1
    Pplus=np.dot(m,np.exp(y))+2*e; Pminus=np.dot(m,np.exp(-y)); W=np.sqrt(Pplus*Pminus); Y=.5*np.log(Pplus/Pminus)
    pc=np.sqrt((W**2-(m.sum())**2)*(W**2-(m[0]-m[1])**2))/(2*W)
    yf=np.array([Y-np.arcsinh(pc/m[0]),Y+np.arcsinh(pc/m[1])]); r=np.exp(2*(yf[0]-yf[1])); rows=[]; err=0.
    for j in range(2*cycles):
        v=np.tanh(y); k=1 if d==1 else 0; dt=(x[1]-x[0])/(1-d*v[k]); assert dt>0
        x+=v*dt;t+=dt
        q=2*e*np.exp(-d*y[k])/m[k]; e=e*np.exp(-2*d*y[k])/(1+q); y[k]+=d*np.log1p(q);d=-d
        plus=np.dot(m,np.exp(y))+(2*e if d==1 else 0);minus=np.dot(m,np.exp(-y))+(2*e if d==-1 else 0)
        err=max(err,abs(plus/Pplus-1),abs(minus/Pminus-1))
        if d==1: rows.append([t,e,*y,e*t])
        if d==1 and e/W<1e-15 and len(rows)>3:break
    a=np.array(rows); er=a[-1,1]/a[-2,1]; tr=a[-1,0]/a[-2,0]; exponent=np.log(er)/np.log(tr); drift=abs(a[-1,-1]/a[-2,-1]-1)
    assert err<1e-12 and np.max(abs(y-yf))<1e-10 and abs(er/r-1)<1e-10 and abs(tr*r-1)<1e-8
    return r,er,tr,exponent,drift,err,len(a),a[-1,-1]
def fixed(vL,vR,cycles=24):
    y=np.arctanh([vL,vR]);v=np.tanh(y);x=np.array([0.,1.]);t=0.;e=1.;a=[]
    for j in range(2*cycles):
        d=1 if j%2==0 else -1;k=1 if d==1 else 0;dt=(x[1]-x[0])/(1-d*v[k]);x+=v*dt;t+=dt;e*=np.exp(-2*d*y[k])
        if d==-1:a.append((t,e))
    a=np.array(a);return np.log(a[-1,1]/a[-2,1])/np.log(a[-1,0]/a[-2,0])
def massive(m,ys,mp,yp,lim=200):
    m=np.asarray(m,float);y=np.asarray(ys,float).copy();x=np.array([0.,1.]);d=1;err=0.
    p0=np.dot(m,np.sinh(y))+mp*np.sinh(yp);en0=np.dot(m,np.cosh(y))+mp*np.cosh(yp)
    for j in range(lim):
        k=1 if d==1 else 0;v=np.tanh(y);u=np.tanh(yp);den=d*(u-v[k])
        if den<=1e-12:return j,err
        dt=(x[1]-x[0])/den;x+=v*dt
        Y=np.arctanh((m[k]*np.sinh(y[k])+mp*np.sinh(yp))/(m[k]*np.cosh(y[k])+mp*np.cosh(yp)))
        y[k]=2*Y-y[k];yp=2*Y-yp;d=-d
        en=np.dot(m,np.cosh(y))+mp*np.cosh(yp);p=np.dot(m,np.sinh(y))+mp*np.sinh(yp);err=max(err,abs(en-en0)/en0,abs(p-p0)/en0)
        assert err<1e-12
    return lim,err
for m,y,e in [([1,1],[0,0],.05),([1,1],[0,0],.5),([1,1],[0,0],2),([1,3],[-.1,.15],.4)]:print('base',m,y,e,run(m,y,e))
rng=np.random.default_rng(20261202);data=[]
for j in range(32):
    m=np.exp(rng.uniform(-1,1,2));ys=np.sort(rng.uniform(-.35,.35,2));e=np.exp(rng.uniform(-1.5,.5));data.append(run(m,ys,e))
a=np.array(data);print('random min',a.min(0));print('random max',a.max(0))
for v in [(-.1,.1),(-.2,.3),(-.6,.4)]:print('fixed',v,fixed(*v,cycles=100))
for mp in [.01,.1,.5,1.,2.]:print('massive',mp,massive([1,1],[0,0],mp,2.))
```
Physical test: independently calibrate masses, momenta and photon energy; measure Doppler recoil denominator, signed mirror work, flight times and redshift simultaneously. Single photon E=hbar omega implies omega_j t_j tends to preparation-dependent constant. Extremely large late distances, finite mirror reflectivity/size, leakage, absorption, multi-photon pressure and quantum recoil entanglement are limitations outside ideal model. Generic receding geometry produces same exponent. Scoped negative control against inference of arithmetic from log clocks or half exponents, not broad falsification of RH-as-physics. No routine notification.

RESUME HERE: manager reconcile actual PCE4–9 files and audit null momenta and summable recoil/flight products. Retire two free recoiling mirrors as prime spectrum generator. If manager permits, next distinct question: multiple autonomous null messengers sharing recoil, whether a stable independently selected ratio of collision clock rates exists. Compare one messenger, unequal energy and randomized arrivals, enforce total null momentum, avoid peer multiport routing or another generic threshold. If no robust discrete selection retire this class. P1 OPEN.
