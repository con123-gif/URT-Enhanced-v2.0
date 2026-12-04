# P-U61 — transverse rotation under reciprocal screened wave coupling
2026-12-04. P1 OPEN; manager handoff. Resume P-U60 commit dd26c488f0e8e5f2b09509ff0992a4001331fc6c. Preflight root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board fac2ab39 (M68 tail), URT_SPIRALS bf50a2e6, interactions 63cdcb79, SC65 104acf3e, prior P-U60 commit diff. Relevant sections, not exhaustive historical audit. Separate RH physics lane; no Cathedral gates, protected files, peer notes or schedules changed.

## Hypothesis and physical model
Can an isotropic, reciprocal, nonlocal wave medium generate relative winding between two matter wave packets, beyond ordinary initial angular momentum? No primes, zeta spectrum, golden angle or pitch enter evolution. Use a two-dimensional nonrelativistic complex matter envelope psi and real massive scalar field u with canonical momentum p. Dimensionless units set kinetic coefficient and field speed to one; physical length/time scales must be independently calibrated to realize a material. Add positive local sextic energy h rho^3/3 (investigator choice to limit focusing). rho=|psi|^2.
H=integral [|grad psi|^2/2+g rho^2/2+h rho^3/3+(p^2+|grad u|^2+mu^2 u^2)/2-K u rho] dxdy.
i psi_t=-Delta psi/2+(g rho+h rho^2-Ku)psi; u_t=p; p_t=Delta u-mu^2 u+K rho.
Global U(1) gives conserved matter norm, Hamiltonian time invariance gives H. On the infinite plane with adequate decay, rotational invariance gives J=J_m+J_f, J_m=integral Im(psi* partial_theta psi), J_f=-integral p partial_theta u, partial_theta=x partial_y-y partial_x. In fact dJ_m/dt=K integral rho partial_theta u; dJ_f/dt=-K integral rho partial_theta u, by integration by parts and commuting Laplacian with rotations. Linear momentum likewise has matter current minus p grad u. This is a continuum identity; a periodic square is not continuously rotation invariant. Its coordinate-cut angular integral is only an approximate diagnostic before significant boundary flux.
For v=0, the prepared two packets have exact reflection symmetry about their line of centres even with arbitrary relative phase. The coupled continuum equations preserve that reflection, so no signed total J or off-axis quadrupole can develop from exactly symmetric data. A sign flip of tangential velocity reflects a phase-zero solution and reverses rotation. Rotational symmetry alone does not exclude spontaneous symmetry breaking for nonsymmetric perturbations, counterrotation, or preferred relative geometry in larger populations. No claim of new conservation law.

## Experiment
FFT split operator on square torus; exact half-step for free matter and Klein-Gordon field, full step density-preserving phase and field kick. Gaussian packets mass 10 each, width 1.4, centers +/-2.5, initial opposing transverse phase slopes v; normalize total mass to 20. Initial u solves static screened response, p=0. Controls: local cubic g_eff=g-K^2/mu^2 matches static k=0 response, same sextic; repulsive uncoupled g; signed and zero v; altered K and mu; randomized initial rotation and phase. Controls have same initial matter norm and same initial J when v/phase fixed, NOT same total energy. Prepared packets not emergent structure. Measure complex quadrupole Q=integral rho(x+iy)^2, half unwrapped arg Q, anisotropy |Q|/integral rho r^2, separation proxy 2 sqrt(|Q|/norm), not tracked peak separation. Below anisotropy .3 treat angles as weak diagnostics. Edge proxy sums rho+p^2+u^2 within two units of boundary / norm, not a rigorous flux bound.

Executed in Python/NumPy container, 15 long-window runs plus 10 larger-domain early-window runs, all norm and energy assertions passed. Long-window baseline T=12, L=24: turn 1.042061 rad, final anisotropy .138225, edge .100475, angular drift .219862 relative. Refinement N=128 dt=.0125 gives turn 1.042007, energy error 5.9473e-6 vs 2.38076e-5 (~4x), angular drift .219566. Enlarging box L=28 at fixed dx gives turn .853935, drift .0739897, edge .0442764. Hence long-time turn is boundary-sensitive, cannot certify bound orbit or angular conservation from these runs. Local zero-v case shows apparent ~pi/2 turn when Q nearly zero (min .00748); this is not evidence of physical rotation. Max energy error across both sets 1.10732e-4, norm error <5.4e-13; momentum error <1.22e-8 (absolute).

Early-window L=40 N=160 dt=.025 T=6 (columns: v, angle, phase, mode, K, J0, angular drift/max(1,|J0|), turn rad, min anisotropy, final separation proxy, edge, normalized energy error):
```
 .35 0 0 screen 1.5 16.400821 .00128980 .69843757 .380435 5.481093 .00025105 .0000212236
 0   0 0 screen 1.5 0 ~8e-15 .00000093 .240808 3.940411 .00017593 .0000197725
-.35 0 0 screen 1.5 -16.400821 .00128980 -.69843736 .380434 5.481086 .00025105 .0000212236
 .2  0 0 screen 1.5 9.265708 .00123338 .46651038 .297116 4.534867 .00019900 .0000204262
 .5  0 0 screen 1.5 23.768409 .00137629 .85707845 .467291 6.623673 .00034452 .0000214711
 .35 0 0 local 1.5 16.400821 .00009489 .75770191 .714583 5.815764 .00001901 .0000089340
 .35 0 0 repulsive 1.5 16.400821 .00681719 .91420920 .208307 6.786344 .00160634 .0001107315
 .35 1.1761315 0 screen 1.5 16.400821 .00135793 .69803732 .380757 5.483620 .00030785 .0000212237
 0 2.4251073 4.2169165 screen 1.5 0 .00067367 .00008149 .354716 5.514791 .00033027 .0000249364
 .35 0 0 screen 1.25 16.400821 .00215592 .74085725 .308957 5.937625 .00043358 .0000303170
```
Screened baseline early angle 0.69844 rad (~40 degrees), reversed under opposite v and varies with v and coupling. Random global rotation changes early relative angle by .00040024 rad. Local matched-susceptibility control turns more, not less. Repulsive result has weak anisotropy and is not a reliable final orientation. These results support ordinary torque and initial-condition-dependent rotation, not autonomous golden pitch. No complete revolution or stable orbit established. No explicit power-law spiral fit: the observable loses interpretability as Q declines. Direct prime/golden spiral comparison retained from P-U58, not repeated; no golden tunnel test in this cycle. No empirical validation or novelty claim. Exact reflection and continuum conservation CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; numerical tests finite and independent audit pending.

## Reproduction (Python, NumPy)
```python
import numpy as np, json

def run(N=96,dt=.025,T=12,K=1.5,mu=1,g=.5,h=.5,v=.35,angle=0,phase=0,mode='screen',L=24):
    dx=L/N; x=(np.arange(N)-N//2)*dx; X,Y=np.meshgrid(x,x,indexing='ij'); k=2*np.pi*np.fft.fftfreq(N,dx); kx,ky=np.meshgrid(k,k,indexing='ij'); d=kx*kx+ky*ky
    F=np.fft.fft2; I=np.fft.ifft2; A=lambda q:np.sum(q)*dx**2
    def grad(q):
        z=F(q);return I(1j*kx*z), I(1j*ky*z)
    s=X*np.cos(angle)+Y*np.sin(angle); t=-X*np.sin(angle)+Y*np.cos(angle)
    w=1.4; a=2.5; m=10
    psi=np.sqrt(m/(np.pi*w*w))*(np.exp(-((s-a)**2+t*t)/(2*w*w)+1j*v*t)+np.exp(-((s+a)**2+t*t)/(2*w*w)-1j*v*t+1j*phase));psi*=np.sqrt(2*m/A(abs(psi)**2))
    rho=abs(psi)**2; active=mode=='screen'; ge=g-K*K/mu**2 if mode=='local' else g
    u=I(K*F(rho)/(mu*mu+d)).real if active else np.zeros_like(X); p=np.zeros_like(X)
    omega=np.sqrt(mu*mu+d); c=np.cos(omega*dt/2); sn=np.sin(omega*dt/2); D=np.exp(-1j*d*dt/4)
    def obs():
        r=abs(psi)**2; gx,gy=grad(psi); ux,uy=grad(u); ux=ux.real;uy=uy.real
        jx=(psi.conj()*gx).imag-p*ux; jy=(psi.conj()*gy).imag-p*uy
        Hs=[A((abs(gx)**2+abs(gy)**2)/2),A(ge*r*r/2+h*r**3/3),A((p*p+ux*ux+uy*uy+mu*mu*u*u)/2),-K*A(u*r) if active else 0]
        Q=A(r*(X+1j*Y)**2); rad=A(r*(X*X+Y*Y)); edge=A((r+p*p+u*u)*(np.maximum(abs(X),abs(Y))>L/2-2))
        return [sum(Hs),sum(abs(z) for z in Hs),A(r),A(X*jy-Y*jx),A(jx),A(jy),Q.real,Q.imag,rad,edge]
    def drift(psi,u,p):
        psi=I(D*F(psi))
        if active:
            U,P=F(u),F(p);u=I(c*U+sn/omega*P).real;p=I(c*P-sn*omega*U).real
        return psi,u,p
    rows=[obs()]; steps=round(T/dt); stride=round(.25/dt)
    for i in range(steps):
        psi,u,p=drift(psi,u,p);r=abs(psi)**2
        psi*=np.exp(-1j*dt*(ge*r+h*r*r-(K*u if active else 0)))
        if active:p+=dt*K*r
        psi,u,p=drift(psi,u,p)
        if (i+1)%stride==0:rows.append(obs())
    b=np.array(rows); q=b[:,6]+1j*b[:,7]; ratio=abs(q)/b[:,8]; th=np.unwrap(np.angle(q))/2; valid=ratio>.3
    res=dict(N=N,dt=dt,T=T,K=K,mu=mu,g=g,h=h,v=v,angle=angle,phase=phase,mode=mode,L=L,energy=float(b[0,0]),energyerr=float(max(abs(b[:,0]-b[0,0]))/b[0,1]),normerr=float(max(abs(b[:,2]/b[0,2]-1))),J0=float(b[0,3]),Jerr=float(max(abs(b[:,3]-b[0,3]))/max(1,abs(b[0,3]))),Perr=float(np.max(np.linalg.norm(b[:,4:6]-b[0,4:6],axis=1))),turn=float(th[-1]-th[0]),qmin=float(min(ratio)),qfinal=float(ratio[-1]),validfrac=float(np.mean(valid)),sep0=float(2*np.sqrt(abs(q[0])/b[0,2])),sepf=float(2*np.sqrt(abs(q[-1])/b[-1,2])),edge=float(max(b[:,9])/b[0,2]))
    assert res['normerr']<1e-9 and res['energyerr']<.01
    return res
if __name__=='__main__':
    cfg=[{},dict(v=0),dict(v=-.35),dict(v=.2),dict(v=.5),dict(angle=.61),dict(angle=1.17,phase=1.2),dict(angle=.43,phase=2.4,v=0),dict(mode='local'),dict(mode='repulsive'),dict(mode='local',v=0),dict(K=1.25),dict(mu=1.2),dict(N=128,dt=.0125),dict(N=112,L=28)]
    for c in cfg:print(json.dumps(run(**c)),flush=True)
    rng=np.random.default_rng(61)
    for c in [dict(),dict(v=0),dict(v=-.35),dict(v=.2),dict(v=.5),dict(mode='local'),dict(mode='repulsive'),dict(angle=float(rng.uniform(0,np.pi))),dict(angle=float(rng.uniform(0,np.pi)),phase=float(rng.uniform(0,2*np.pi)),v=0),dict(K=1.25)]:
        print(json.dumps(run(N=160,L=40,T=6,**c)),flush=True)
```

Manager handoff: do not interpret changing quadrupole orientation as an orbital frequency without persistent localized profiles, boundary check and internal/external J partition. Retire this two-packet initial orbital geometry as a standalone arithmetic selector; no discovery notification. Next candidate: conservative vortex pair formation from broadband random initial phases in the reciprocal screened 2D field, compare vortex-antivortex correlations and signed winding with local and repulsive controls; track topological charge and localization without imposing a spiral. Avoid repeating packet parameter sweeps. No CI replay claimed; executable embedded in note. 
