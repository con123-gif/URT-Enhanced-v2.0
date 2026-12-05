# PSI82 — two spatially separated reciprocal emitters: radiation-null obstruction and optimized linewidth
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (specified linear waveguide model); P1/G1 OPEN. Manager handoff. Root AGENTS.md, state/log/protocol openings, continuity, BOARD.md opening, SPIRAL_INTERACTIONS.md opening, and exact PSI81 commit 47415476a108318acc1cb651ac661023fb08fe82 were retrieved. PSI81's common boundary is frequency independent; test here replaces that assumption with two separated coupling points and exact bidirectional propagation. Dedicated instructions/full historical transcripts and complete manager board/CI not recovered. No edits to prior records, workflows, gates or schedules. Known BIC context, not claimed novel in physics: https://doi.org/10.1103/PhysRevLett.107.183901 and https://arxiv.org/abs/2507.14371 (symmetry/spacing conditions in other waveguide models). Our calculation is an independent classical spring-string model.

## Exact conservative model and no-go
Normalize string tension, mass density, wave speed, impedance and two oscillator masses to one (choose consistent reference mass, time and length); two planar oscillator coordinates q_j couple via springs K_j>0 to the infinite planar string y at r_1=0,r_2=L. Onsite squared frequencies O_j(x)=w^2-K_j+c_j x>0 locally. x is a single geometric setting; if it is mechanical, add positive kinetic and confining potential terms and reciprocal force -sum c_j |q_j|^2/2 locally. No externally maintained drive. Energy for fixed x is sum of oscillator kinetic and onsite terms, K_j|q_j-y_j|^2/2, and integral (|y_t|^2+|y_r|^2)/2. The string force f_j=K_j(q_j-y_j) acts oppositely on oscillators, so total energy is conserved. For moving x the additional mechanical energy cancels the x-dependent power. The locally affine onsite law may be extended smoothly to stay positive; the argument is local.

For a nonzero-frequency circular periodic finite-energy state at static x, the string must vanish outside [0,L]: a sinusoidal Helmholtz wave on either half-line is not square integrable unless zero. Continuity then sets y(0)=y(L)=0. If the interior field is zero, derivative jumps force both f_j=0 and hence q_j=0. Otherwise interior y is a nonzero multiple of sin(m*pi*r/L), both endpoint derivative jumps are nonzero, and both oscillators must be excited. Their equations require
  Omega^2=w^2+c_1 x=w^2+c_2 x=(m*pi/L)^2.
These conditions are also sufficient, using the derivative jumps to set q_j. If c_1 != c_2, exact confinement needs x=0 and L=m*pi/w. For small nonzero detuning of L around L0=pi/w, no static-geometry circular confined orbit exists even after optimizing x. This specifically falsifies robustness of PSI81's common-null mechanism to spatial phase delay with only one independently tunable geometry variable. Does not exclude noncircular or time-dependent confined solutions, other mechanical coordinates, band gaps or nonlinear frequency shifts. Does not falsify RH as physics. Equal slopes c_1=c_2 !=0 constitute an exact positive control: adjust x=((pi/L)^2-w^2)/c_1.

## Exact retarded pole and quadratic optimum
Outgoing Green function for temporal exponent s is G(r)=exp(-s|r|)/(2s), initially Re s>0, then analytically continued; resonant modes with Re s<0 are not global finite-energy eigenvectors. From (s^2+O_j)q_j=-f_j and q_j=y_j+f_j/K_j obtain
  [diag(a_1,a_2)+G_matrix] f=0, a_j=1/K_j+1/(s^2+O_j).
G_matrix has diagonal g=1/(2s) and off-diagonal g exp(-sL). Its determinant D=(a_1+g)(a_2+g)-g^2 exp(-2sL). No Markov approximation.
At s0=iw, L0=pi/w, x=0: a_j=0; null force vector e=(1,1)/sqrt(2); bright e_perp=(1,-1)/sqrt(2), bright eigenvalue 1/s0. For length change d and small x let s=iw+i nu+O((|x|+|d|)^2). Write r_j=1/K_j^2, C=(c_1 r_1+c_2 r_2)/2, B=w(r_1+r_2)+L0/(2w)>0. First-order dark diagonal equation gives
  nu=(C x-d/2)/B, theta=L0 nu+w d,
  b=((2w nu-c_1 x)r_1-(2w nu-c_2 x)r_2)/2.
Derivative of dark diagonal wrt s is nonzero (=-i B), so analytic simple-root branch by implicit function theorem. Bright force component is -iw b to first order when dark amplitude normalized to one. The left/right outgoing endpoint force sums are i(theta-2w b)/sqrt(2) and i(theta+2w b)/sqrt(2) at first order (up to irrelevant overall sign). In particular their squared sum is theta^2+4w^2 b^2; cancellation of one output cannot cancel the other unless both terms vanish.

Interior stored energy at the base BIC is E0=w^2(r_1+r_2)/2+L0/4 for this force normalization: q_j=f_j/K_j at the nodes; standing wave amplitude |f_1|/w. For the exact analytically continued pole the interior energy including both oscillator spring terms evolves as exp(2 Re(s)t); each outgoing boundary supplies flux |y_t|^2, with y_t equal to half its force sum. Hence exact interior energy identity -2 Re(s) E=P_out, with E continuous and positive near base. This avoids invoking nonnormal-mode energy on the infinite tails. Energy linewidth is
  Gamma=-2 Re(s)=[theta^2+4w^2 b^2]/(4E0)+O((|x|+|d|)^3).
Define p=(theta,2w b) at (x,d)=(1,0), q at (0,1). For unequal slopes the map (x,d)->(theta,2w b) is injective: if theta=b=0, first-order dark equation and b imply both a_j=0; thus c_1 x=c_2 x=2w nu, then x=nu=d=0. Therefore p nonzero and q not parallel to p. Optimizing static geometry x locally gives
  x_opt=-(p dot q)/(p dot p) d+O(d^2),
  Gamma_min=[|q|^2-(p dot q)^2/|p|^2] d^2/(4E0)+O(d^3)>0 to leading order.
Local minimizer follows from positive x curvature and implicit function theorem. This is a physical discriminator: tune the mechanical equilibrium or externally set x, measure the energy ringdown pole and minimum linewidth versus separation. Independently calibrated springs, mass, wave impedance and onsite slopes fix the coefficient, no fitted constants. A second independent variable (or equal slopes) can remove the floor. This is a static-tuning bound, not a lower bound on arbitrary time-varying nonlinear dynamics.

## Executed pole certificate
Container Python mpmath at 60 decimal digits, 40 roots: four spring profiles (equal, golden, generic power, seeded random), fixed/leading-optimal x with unequal slopes at four signed/refined offsets, and two exact equal-slope BIC controls per profile. All determinant residual, rate sign, fine asymptotic error and positive-control assertions passed. Maximum relative fine-width discrepancy 9.27104362743e-5; max fine offset 1e-4. Fixed vs optimized quadratic coefficients respectively:
equal .18876680396, .18291922351; golden .29145027303, .28439957843; power .29254800023, .28533935051; random .24976028593, .15900303408. The optimum reduces but does not remove leakage. No numerical time-domain or lab experiment, interval certification or CI executed. Parameters chosen for discrimination, not derived from URT, zeta or measured data. Random spring strengths are controls, not replacements for native Cathedral matrices. Golden does not select a unique behavior; generic power is nearly identical here and random yields a smaller optimized width. The result does not establish a prime hierarchy, critical energy threshold or logarithmic chirp. Do not notify as a new fundamental discovery: separation-induced BIC fragility is known, and scope here is model-specific.

Replay (executed exactly):
~~~python
import mpmath as m
import random
m.mp.dps=60
w=m.mpf(2); L0=m.pi/w; phi=(1+m.sqrt(5))/2
rng=random.Random(821205)
profiles=[('equal',m.mpf(1),m.mpf(1)),('golden',m.mpf(1),phi),('power',m.mpf(1),m.power(2,m.mpf('.7'))),('random',*[m.mpf(str(rng.uniform(.7,1.5))) for _ in range(2)])]
def data(K,c):
    r1,r2=[1/k**2 for k in K]; C=(c[0]*r1+c[1]*r2)/2; B=w*(r1+r2)+L0/(2*w); E=w*w*(r1+r2)/2+L0/4
    def lin(x,d):
        nu=(C*x-d/2)/B; theta=L0*nu+w*d; b=((2*w*nu-c[0]*x)*r1-(2*w*nu-c[1]*x)*r2)/2
        return nu,(theta,2*w*b)
    _,p=lin(1,0); _,q=lin(0,1); opt=-sum(a*b for a,b in zip(p,q))/sum(a*a for a in p)
    return E,lin,opt
def pole(K,c,x,d,nu):
    def determinant(s):
        a=[1/k+1/(s*s+w*w-k+ci*x) for k,ci in zip(K,c)]; g=1/(2*s); off=g*m.exp(-s*(L0+d)); return (a[0]+g)*(a[1]+g)-off**2
    s=m.findroot(determinant, (1j*(w+nu),1j*(w+nu)-m.mpf('0.00001')),tol=m.mpf('1e-53'))
    assert abs(determinant(s))<m.mpf('1e-48')
    return s
maxerr=0; count=0
for name,*K in profiles:
    E,lin,opt=data(K,(1,3)); print(name,'K',*[float(k) for k in K],'x/dL optimum',float(opt))
    for mode,r in [('fixed',0),('optimized',opt)]:
        errors=[]
        for d in map(m.mpf,['.01','.001','.0001','-.0001']):
            nu,v=lin(r*d,d); pred=sum(a*a for a in v)/(4*E); s=pole(K,(1,3),r*d,d,nu); rate=-2*s.real; assert rate>0 and pred>0
            err=abs(rate/pred-1); errors.append(float(err)); count+=1
            if abs(d)<=m.mpf('.0001'): maxerr=max(maxerr,float(err)); assert err<m.mpf('.002')
        print(mode,'coefficient',float(pred/d**2),'errors',errors)
    for d in map(m.mpf,['.001','-.001']):
        f=m.pi/(L0+d); x=f*f-w*w; s=pole(K,(1,1),x,d,f-w); assert abs(s-1j*f)<m.mpf('1e-48'); count+=1
print('count',count,'max fine relative error',maxerr)
~~~

RESUME HERE: redirect from progressively tuning dark modes toward independently generated multiscale branching and log-frequency statistics, as PSI81 proposed if no arithmetic discriminator emerges. First test a conservative fragmentation/coalescence or branching wave model with independently set energy/length conservation, compare log-spacing density and repeated-path degeneracies against equal/power/random controls, and distinguish multiplicative geometry from arithmetic uniqueness. Manager audit pending.