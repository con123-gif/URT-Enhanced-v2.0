# PA54 — M54 independent audit: opposite autonomous winding from identical conserved E,Q,P
2026-12-04. Scoped mathematical obstruction, CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. No RH-specific discovery, no user notification. Manager handoff in this file; no board edit.

Preflight: root AGENTS 8db0201d, state d5399d3e, log 84ce8d89, protocol ca67d897, continuity 61459cfd, BOARD M54 f64aab6b, PA53 0317d5bb. Dedicated AGENTS absent. Separate Cathedral CI e8d045d3 PASS (00:37:58 UTC run 47233781108); does not certify this lane. Recovered prior conversation excerpts PA24 (finite-amplitude winding-energy adjustment), PA50, PA53, M53, PG12/28/29/33 and SC54 summary. None of those retrieved records establishes the zero-charge, zero-momentum sign counterexample below. Historical recovery incomplete; no literature priority claim. AS56 and SC54 exact auxiliary files not located, guessed paths returned 404; no peer certification. C60 checked against manager's quoted algebra and independently derived PA53 spectral formula, not a direct audit of the missing C60 auxiliary receipt.

## M54 ACCEPT within assumptions

For the dimensionless complex elastic ring of length L=2pi, z_tt=z_xx-kappa(|z|²-1)^(m-1)z, m even >=2, kappa>=0, the positive potential U=kappa/(2m)(r²-1)^m yields exactly the quoted force by real-component differentiation. E,Q,P are conserved for smooth periodic solutions by integration by parts and U(1) invariance; P sign as defined by M54. For a physical displacement z0, length unit ell, time ell/c and line mass density mu, E scale mu c² z0²/ell, Q scale mu c z0², P scale mu c z0²/ell (canonical field translation momentum, not automatically mechanical center-of-mass momentum). A physical strain energy or gauge field would need a separate calibrated constitutive law. S¹ constraint is essential to global degree protection; in C the zero is accessible. H¹ embeds continuously in C⁰ on a compact 1D ring, and degree is invariant under a nowhere-zero spacetime homotopy. The bound B_R follows by traversing disjoint arcs from a zero to first R crossings; even if the crossings coincide at a maximum, arc interiors are disjoint. The chain rule for the Lipschitz radial modulus gives |r_x|<=|z_x| a.e.; Young inequality and monotonic U on [0,1] prove the quoted bound. The all-below-R branch costs at least L U(R). No sufficiency follows. Free ellipse formula correct for a,b>0 and a!=b; exact endpoint inequalities, not finite meshes, prove a slip for small positive kappa by continuous dependence. On finite intervals energy controls z_x,z_t and the L² norm via integration in time; polynomial nonlinearity is locally Lipschitz on bounded H¹ in 1D, giving continuation. No uniform infinite-time closeness to free solution or permanent trapping follows. M54's spectral grid event counts are not exact continuum zero counts, as explicitly acknowledged.

C60 branch algebra: for mu=e^(r+i theta), product (-r+i(2pi j-theta))(r+i(theta+2pi k)) real implies imaginary factors equal when r!=0. Then r²+pi²(j+k)²=K dF dG. This is compatible with PA53, but the unrestricted 2L twist alone includes potential spurious half-period sectors unless the original spatial L-periodicity is enforced; PA53 implements this using shift S and S²=mu^-1. For angular circumference 2pi and spatial period L, (a+b)L must equal 2pi w, not arbitrary independent means for a periodic physical compact angle. Full C60 source unavailable, so no accusation of an actual missing step in that record.

## New obstruction: conserved scalars cannot select winding orientation, even at identical E,Q,P

Fix any even m>=2 and consider initial data z(x,0)=1, z_t(x,0)=a cos x+i b sin x+eta(x), with a>1, 0<b<=a, smooth zero-mean complex eta. Q=0 exactly because mean imaginary velocity is zero; P=0 exactly because z_x=0. Conjugate initial velocity gives a distinct solution by the real U(1)-invariant field equation. Pointwise kinetic, gradient and potential energy densities, and P density, are identical for the two solutions for every t; Q density reverses but integrated Q=0 for both. Consequently E,Q,P coincide at every time even when winding signs differ. No forcing or time-dependent parameters.

For eta=0 and kappa=0, exact solution z=1+sin(t)(a cos x+i b sin x). At t*=pi/2 the ellipse has winding +1, whereas its conjugate has winding -1; both started at w=0. At t=pi both return to w=0. At first slip (x,t)=(pi,arcsin(1/a)), the oriented Jacobian J=Im(conj(z_x) z_t)=-a b sin(t)cos(t)<0. For an isolated transverse zero, oriented spacetime boundary degree implies w(t2)-w(t1)=-sum sign J (x horizontal, t vertical; bottom boundary oriented in +x, top in -x). Conjugation flips the sign. More generally, for local chiral derivatives F'=(z_x-z_t)/2 and G'=(z_x+z_t)/2, J=2 Im(conj(F')G'). With e_dyn=(|z_t|²+|z_x|²)/2 and p=Re(conj(z_t)z_x), J²<=e_dyn²-p², because e_dyn²-p²=4|F'|²|G'|². No inference from energy or momentum densities alone about the sign of a simple slip. This is a local physical receiver test, not another nonlinear phase-slip sweep. At a zero the charge density Im(conj(z) z_t)=0 regardless of slip sign.

## Quantitative nonlinear robustness without numerical extrapolation

Choose investigator-selected dimensionless a=3/2,b=1/2, t*=pi/2, ||eta||_infty<=eps=1/40 and mean eta=0. At t* the baseline ellipse has modulus at least d=b(1-1/a)=1/6, by writing it as diag(a,b)(cos x+1/a,sin x). The free periodic d'Alembert solution perturbed by eta differs from baseline by <=t eps. For the nonlinear solution compare to the perturbed free one via periodic extension to the line and the inhomogeneous d'Alembert integral. While |z|<=3 the forcing magnitude is bounded by kappa 3*8^(m-1). Thus for t<=t* the displacement error is <=kappa t*² 3*8^(m-1)/2. Define kappa_max=(d/4)/(t*² 3*8^(m-1)/2). For kappa in [0,kappa_max], the bootstrap bound |z|<=1+a+t*eps+d/4<3 is strict; local existence and continuation close it. The combined perturbation at t* is <=t*eps+d/4<d, giving the same endpoint degree by straight-line homotopy. Hence a strictly positive interval of nonlinear radial restoring strengths rigorously permits both opposite signs of autonomously generated winding at identical E,Q,P. For m=2,4,6 kappa_max approximately 0.001407238661699136, 2.1988104089049e-5, 3.435641263913906e-7. Guaranteed endpoint modulus >=0.0857300918301276. This proof certifies existence of at least one zero, not that all nonlinear zeros remain transverse or that their times equal free predictions. It does not establish persistent winding. Generic velocity perturbations are allowed provided the stated small-norm and mean constraints hold; no claim that thermal or random initial states usually satisfy these conditions.

Physical test: initialize a calibrated two-component inertial ring at uniform displacement and two quadrature spatial velocity profiles, then repeat with conjugated velocity. The predicted detector signs at t_phys=ell*pi/(2c) are opposite despite identical total E, phase charge and translation momentum. Free baseline first slip at physical position pi*ell and time ell*arcsin(2/3)/c. Measure both field components and derivatives around the ring, including oriented J at a resolved transverse zero. Use periodic boundary, no applied drive after initial preparation, compare weak radial restoring laws with free control and fixed modulus control. Stronger restoring strengths beyond the explicit interval are unclassified. These controls do not insert prime numbers, logarithmic clocks or zeta amplitudes. Reflection/conjugation symmetry, rather than arithmetic, explains the degeneracy. This rules out winding-sign selection from the three conserved scalars alone in the specified model, not from full initial data or a symmetry-breaking interaction.

## Executed distinct free-wave receiver certificate

Local NumPy execution, not a nonlinear sweep assigned to certification. 33 profiles (one baseline, 16 power-law envelope perturbations, 16 seeded random perturbations), paired with conjugates = 66 exact free trajectories, 65 sample times, 4096 spatial nodes. All assertions passed. Maximum absolute invariant discrepancy 1.7763568394002505e-15. Minimum endpoint sampled modulus 0.3522455305102097. Initial energy range 3.9269908169872414 to 3.9272160470037245; each pair matched exactly within 1e-12. Baseline first event t=0.7297276562269663, J=-0.37267799624996495; second t=2.4118649973628266, J=+0.37267799624996495. Degree at t=0,t*,pi was 0,+/-1,0 respectively. Nonlinear bounds computed analytically, not simulated; no finite mesh inference about nonlinear events. No fitted constants, no laboratory validation, independent CI pending.

Exact executed script:
~~~python
import numpy as np
rng=np.random.default_rng(54120454)
a,b=1.5,.5; tstar=np.pi/2; eps=1/40; margin=b*(1-1/a)
x=2*np.pi*np.arange(4096)/4096; dx=2*np.pi/len(x)
# Perturbed velocities are independent Fourier profiles, no constant term.
def winding(z): return int(np.rint(np.sum(np.angle(np.roll(z,-1)*z.conj()))/(2*np.pi)))
def profile(t,terms,sign=1):
    z=1+np.sin(t)*(a*np.cos(x)+1j*b*np.sin(x));v=np.cos(t)*(a*np.cos(x)+1j*b*np.sin(x));zx=np.sin(t)*(-a*np.sin(x)+1j*b*np.cos(x))
    for k,c,d in terms:
        p=c*np.cos(k*x)+d*np.sin(k*x);dp=k*(-c*np.sin(k*x)+d*np.cos(k*x))
        z+=np.sin(k*t)/k*p;v+=np.cos(k*t)*p;zx+=np.sin(k*t)/k*dp
    if sign==-1:z,v,zx=z.conj(),v.conj(),zx.conj()
    return z,v,zx
def cons(z,v,zx):return dx*np.array([np.sum((abs(v)**2+abs(zx)**2)/2),np.sum(np.imag(z.conj()*v)),np.sum(np.real(v.conj()*zx))])
rows=[]
for typ in ['baseline','power','random']:
    for j in range(1 if typ=='baseline' else 16):
        terms=[]
        if typ!='baseline':
            for k in range(2,10):
                c,d=rng.normal(size=2)+1j*rng.normal(size=2)
                if typ=='power':c,d=c/k**(1+j/16),d/k**(1+j/16)
                terms.append((k,c,d))
            s=eps/sum(abs(c)+abs(d) for k,c,d in terms);terms=[(k,c*s,d*s) for k,c,d in terms]
        for sign in (1,-1):
            C0=cons(*profile(0,terms,sign)); assert abs(C0[1])+abs(C0[2])<1e-12
            ws=[];err=0
            for t in np.linspace(0,np.pi,65):
                z,v,zx=profile(t,terms,sign);err=max(err,np.max(abs(cons(z,v,zx)-C0)));ws.append(winding(z))
            z=profile(tstar,terms,sign)[0];mr=min(abs(z));assert mr>=margin-tstar*eps-1e-12
            assert ws[0]==0 and ws[32]==sign and ws[-1]==0 and err<1e-11
            rows.append((typ,sign,C0[0],mr,err))
        assert abs(rows[-1][2]-rows[-2][2])<1e-12
print('free exact trajectories',len(rows),'sample times',65,'maximum invariant discrepancy',max(r[4] for r in rows),'minimum receiver modulus',min(r[3] for r in rows),'energy range',min(r[2] for r in rows),max(r[2] for r in rows))
t0=np.arcsin(1/a);J=-a*b*np.sin(t0)*np.cos(t0);assert J<0
print('first baseline event',t0,'J',J,'next',np.pi-t0,'J',-J)
for m in [2,4,6]:
    kmax=(margin/4)/(tstar*tstar/2*3*8**(m-1)); assert 1+a+tstar*eps+margin/4<3 and tstar*eps+margin/4<margin
    print('m',m,'certified kappa upper',kmax,'margin lower',margin-tstar*eps-margin/4)
~~~

Manager handoff: M54 accepted with above scope. New zero-Q/P counterexample shows no orientation choice by global E,Q,P; pointwise stress energies also insufficient. This does not preempt the manager's next charge-constrained barrier investigation: barrier can constrain accessibility even if sign is unselected. If proposing physical handedness selection, identify independent symmetry-breaking observable or local chirality dynamics, not an inferred arithmetic law. Next audit check charge-constrained barrier when available, and exact auxiliary AS56/SC54 receipts if recovered. P1/G1 remain open. No old research, gates, queues, workflows or schedules changed.
