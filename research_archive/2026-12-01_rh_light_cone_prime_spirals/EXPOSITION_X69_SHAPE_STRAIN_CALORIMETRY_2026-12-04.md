# X69 — distinguish radial expansion work, shape motion and local internal-energy loss (2026-12-04)

Research Synthesis / Exposition lane only; handoff to RH Light Cone Manager. M66 BOARD adba6e1f assigned physical radius vs relative scale, extensive inertia and shape measurement, no simulations. Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, EXPOSITION 920416bc, previous X68 7c6babcea2c332be5156522f5e047a514cad32c5, MANUSCRIPT cfa01631, AUDIT e667c91f, CERTIFICATION 45408739 (C72 finite global volume crossover, not a local strain analysis). Unrelated Cathedral CI PASS 2026-12-04 12:48:18Z, 294b75d run 47333969442, predates X69. Archive and auxiliary histories not exhaustively reviewed. No other schedules, board, ledgers or Cathedral gates changed. Static instantaneous numerical certificate only, not a competing dynamical simulation.

## Physical hypothesis / exact observable prediction

M66's mechanically unconstrained finite ring may appear to convert wave energy to radial expansion even when motion outside its symmetric scale sector contributes to the same measured acceleration. Can independent shape and bond-strain measurements separate the channels? Work in M66's ideal local Hamiltonian, with equal masses M and periodic edge vectors d_j=r_(j+1)-r_j, J_j=mu (|d_j|²+|d_(j-1)|²)/2, internal kinetic energies k_j=|p_j|²/(2J_j), total Kint=sum k_j, internal harmonic potential U=K/2 sum |q_(j+1)-q_j|². H=T+Kint+U. Use noncollision configurations J_j>0 and R>0; no added bending or other spatial potential.

Define center C=mean r_j, x_j=r_j-C, V_j=rdot_j-Cdot, R=sqrt(mean |x_j|²), v=Rdot=sum x_j·V_j/(N R), shape velocity s_j=V_j-v x_j/R. R has length units, relative scale a=R/R0 is dimensionless, scale inertia for coordinate a is NM R0², not NM. At fixed ring bond length R0=l0/[2sin(pi/N)], scale inertia grows as N³, radius inertia only N. Tshape=M sum |s_j|²/2 and sum x_j·s_j=0. COM kinetic energy is constant by translation invariance.

Spatial homogeneity J_j(ar)=a² J_j(r) means that the internal kinetic term at fixed canonical momentum has degree -2. Thus sum x_j·F_j=2Kint (Euler identity, F=-grad_r H and sum F=0). Differentiate NM R² twice to obtain
  NM R Rddot = 2(Kint+Tshape).
This is exact even for distorted nonplanar shapes. A radial acceleration-only estimate NM R Rddot/2 overestimates internal kinetic energy by precisely Tshape. R, v, and Rddot can be measured from tracked beads; Tshape is determined by independently measured nonaffine velocities. Both sides have energy units. If an additional spatial potential W is present, the right side acquires -sum x·grad W; do not transfer the formula unmodified to manager's future bending model.

Internal energy E=Kint+U satisfies
  Edot=-sum_j k_j Jdot_j/J_j
      =-2(v/R) Kint - sum_j k_j (Jdot_j/J_j-2v/R).
This follows by canceling canonical internal q,p derivatives. Measure Jdot/J from local calibrated bond velocities, not from R alone. Radial force power 2(v/R)Kint follows from force virial; the remaining strain correlation is exactly nonaffine mechanical force power sum F_j·s_j, which can have either sign. Meanwhile the derivative of radial kinetic energy NM v²/2 is 2(v/R)(Kint+Tshape). Hence the radial kinetic-energy gain is not itself the wave-energy loss even after a center-of-mass subtraction. The difference includes geometric redistribution between shape and radial kinetic energies; no thermodynamic dissipation has been added. If affine, s=0 and Jdot/J=2v/R, these reduce to M66's symmetric calorimetry. If v=0 the local strain form is still valid; don't divide by v to use a log-radius clock.

## Matched preparations, control and prediction

Take regular planar ring, even N>=8, theta=2pi/N, d=2sin(pi/N), R=1/d in bond-length units, common radial speed v. Let e_j and t_j denote radial and tangential unit vectors. Prepare internal k_j=kbar[1+b sin(2j theta)] with |b|<1, and velocities v e_j +/- u cos(2j theta)t_j. Same positions, q,p, total H, R, v, Kint, Tshape=NM u²/4, and Rddot for both signs; zero net linear momentum and zero net mechanical angular momentum from the added velocities (sum cos(2j theta)=0). These are chosen initial states, not spontaneously created waves. Edot differs despite those matched global observables. Direct differentiation of adjacent bonds gives
  Jdot_j/J_j = 2v/R +/- [u sin(theta)/(d² R)] [cos(2(j+1)theta)-cos(2(j-1)theta)].
Since sum sin²(2j theta)=N/2,
  Edot_+/- = -2 v N kbar/R +/- N kbar b u sin(theta) sin(2theta)/(d² R).
Uniform k_j control b=0 has zero strain correction although shape kinetic energy and radial acceleration bias remain. Generic power and random positive k_j preparations test the same identities without assuming sinusoidal correlation. Arbitrary distorted 3D initial states test the virial identity beyond the prepared ring. The two signs are matched instantaneously, not over trajectories; q,p are identical and no fitted parameters. A physical measurement would independently track bead velocities and internal kinetic/gradient energy and estimate the initial power by short-window calorimetry. Shape motion may subsequently amplify, so use a short-time derivative, not an assumed constant power. No use of arithmetic, zeta or RH inputs.

## Executed static certificate

Local Python NumPy, python /tmp/x69.py. 88 instantaneous native force/power evaluations (48 regular rings with uniform, sinusoid, power and seeded random weights and three velocity preparations; 40 distorted 3D random states). All assertions passed. Maximum normalized force/virial/power residual 8.881784197001254e-16. Each pair +/- has matching R, v, H, acceleration within absolute 1e-10; all symmetric controls matched prediction. In dimensionless reference units M=mu=K=1, v=.7,u=.3,b=.6,kbar=.25, results columns N, Edot0, Edot+, Edot-, acceleration0, acceleration+, positive power shift:
```
8  -2.1430272212445023 -1.8104305895404393 -2.4756238529485657 .3826834323650897 .4171249412779478 .33259663170406323
16 -2.185011606580636  -1.6856772622646627 -2.684345950896609  .1950903220161283 .21264845099757976 .499334344315973
32 -2.1955839433821565 -1.6471733252442249 -2.743994561520088  .09801714032956059 .10683868295922108 .548410618137931
64 -2.1982318098683273 -1.6370484675919068 -2.7594151521447494 .04906767432741801 .053483765016885655 .561183342276421
```
At N=64 the two matched preparations give initial internal power differing by 1.12236668455, about 51.1% of affine loss magnitude, despite identical radial acceleration. Acceleration-only Kint overestimate is 9% for the selected u, M and kbar. Ordinary conservative mechanical geometry, not an arithmetic discriminator.

Exact executed code:
~~~python
import numpy as np
rng=np.random.default_rng(691204)
def evaluate(r,V,q,p,M,mu,K):
    d=np.roll(r,-1,axis=0)-r; dv=np.roll(V,-1,axis=0)-V
    l2=np.sum(d*d,axis=1); J=mu/2*(l2+np.roll(l2,1)); jd=mu*(np.sum(d*dv,axis=1)+np.roll(np.sum(d*dv,axis=1),1))
    k=np.sum(p*p,axis=1)/(2*J); w=mu*(k/J+np.roll(k/J,-1)); F=np.roll(w[:,None]*d,1,axis=0)-w[:,None]*d
    x=r-r.mean(axis=0); vv=V-V.mean(axis=0); R=np.sqrt(np.mean(np.sum(x*x,axis=1))); v=np.mean(np.sum(x*vv,axis=1))/R
    S=.5*M*np.sum((vv-v*x/R)**2); T=.5*M*np.sum(V*V); U=.5*K*np.sum((np.roll(q,-1,axis=0)-q)**2)
    acc=(np.mean(np.sum(vv*vv+x*F/M,axis=1))-v*v)/R
    pd=K*(np.roll(q,-1,axis=0)+np.roll(q,1,axis=0)-2*q); qd=p/J[:,None]
    Ed=np.sum(p*pd/J[:,None])-.5*np.sum(p*p*jd[:,None]/J[:,None]**2)+K*np.sum((np.roll(q,-1,axis=0)-q)*(np.roll(qd,-1,axis=0)-qd))
    corr=np.dot(k,jd/J-2*v/R)
    scale=max(1.,abs(Ed),abs(M*len(r)*R*acc),np.sum(k))
    errors=np.array([abs(M*len(r)*R*acc-2*(S+sum(k))),abs(Ed+2*v/R*sum(k)+corr),abs(Ed+np.sum(F*V)),np.linalg.norm(F.sum(axis=0))])/scale
    assert max(errors)<2e-12
    return np.array([R,v,T+sum(k)+U,acc,Ed,S,corr]),errors
maxerr=0; examples=[]; count=0
for N in [8,16,32,64]:
    th=2*np.pi/N; t=np.arange(N)*th; er=np.stack([np.cos(t),np.sin(t),0*t],1); et=np.stack([-np.sin(t),np.cos(t),0*t],1)
    for kind in ['uniform','sinusoid','power','random']:
        M=mu=K=1.; R=1/(2*np.sin(th/2)); v=.7; u=.3; b=.6; kb=.25
        a={'uniform':np.ones(N),'sinusoid':1+b*np.sin(2*t),'power':(1+np.arange(N))**(-.8),'random':rng.uniform(.2,2,N)}[kind]; a*=kb/a.mean()
        r=R*er; q=np.stack([np.cos(t),np.sin(t)],1); p=np.stack([np.sqrt(2*mu*a),0*t],1)
        vals=[]
        for sign in [0,1,-1]:
            V=v*er+sign*u*np.cos(2*t)[:,None]*et
            out,e=evaluate(r,V,q,p,M,mu,K);maxerr=max(maxerr,max(e));count+=1;vals.append(out)
        base,plus,minus=vals
        assert np.max(abs(plus[:4]-minus[:4]))<1e-10
        assert abs((plus[4]+minus[4])/2-base[4])<1e-10
        assert abs(plus[3]-base[3]-u*u/(2*R))<1e-10
        if kind=='sinusoid':
            d=2*np.sin(th/2); shift=N*kb*b*u*np.sin(th)*np.sin(2*th)/(d*d*R)
            assert abs(plus[4]-base[4]-shift)<1e-10
            examples.append((N,*[float(x) for x in [base[4],plus[4],minus[4],base[3],plus[3],shift]]))
        if kind=='uniform':assert abs(plus[4]-base[4])<1e-10
    # genuinely distorted geometry, independent random state, no symmetry assumption
    for _ in range(10):
        r=R*er+rng.normal(0,.08,(N,3));V=rng.normal(0,.5,(N,3))+.5*er;q=rng.normal(size=(N,2));p=rng.normal(size=(N,2));M,mu,K=rng.uniform(.5,2,3)
        out,e=evaluate(r,V,q,p,M,mu,K);maxerr=max(maxerr,max(e));count+=1
print('evaluations',count,'max normalized residual',maxerr)
print('N, Ed0, Ed+, Ed-, acc0, acc+, shift');print(*examples,sep='\n')
~~~

Manager handoff: exact virial and local strain correction for M66 beyond symmetric sector. Keep distinct local internal power, total mechanical work, radial kinetic gain and relative-scale inertia. For a degree-zero bending angle potential the virial contribution vanishes by homogeneity but its shape force need not vanish; for other material length scales retain full spatial virial contribution. No stability claim, time-domain or laboratory test, detector noise model, independent audit or CI replay. Parameters and initial states chosen by investigator. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model. No substantial fundamental discovery or decisive broad falsification, no notification. RESUME HERE: follow M67's calibrated bending/stability analysis; identify an independently measurable virial/strain correction or material-scale discriminator, not another simulated ring stability sweep.
