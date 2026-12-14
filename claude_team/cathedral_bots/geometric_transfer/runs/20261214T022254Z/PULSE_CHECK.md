# G1 supplement: independent full nonlinear pulse validation
Same run 20261214T022254Z, same pinned NOV7 source and assumptions in REPORT.md. Actual equilibrium ordinary coordinates on ico are zero: dodeca diagonal circular field, not a literal prepared icosa vertex field; three-phase labels used in impulse.py are the shared portal projection, not a direct ico background. Hence an instantaneous momentum impulse on an actual ico vertex changes neither Q nor the background charge exactly at t=0. Independently solve full 50 vertex+8 history variational response without bright/dark split, compare to central difference of full nonlinear Hamiltonian velocity-Verlet trajectories. Both eps sign and three eps and step sizes, two frozen strobes. Relative error approaches factor-four reduction under timestep halving, down to 2.33e-6 at t1 and 3.75e-6 at t4, Q error <5.7e-14. Finite difference numerical validation of linearized dynamics, not a derived detector or physical measurement. Run `OPENBLAS_NUM_THREADS=1 python pulse_check.py nov7.py` after main replay extraction. Last new calculation 02:34:02 UTC (~668s wall since pickup, includes retrieval/proof/publication; active calculation duration not independently certified, no padding). Original 800 all-holonomy timeout and four failed Q1 roots remain documented. No RH work, no schedules changed.

## Executable pulse_check.py
```python
"""Independent full nonlinear pulse vs all-winding linearization; charge-neutral port."""
from canonical import *
from scipy.linalg import expm
start=geom['icosahedron']['v_offset']; i=start; unit=np.eye(50)[i];times=(1.,4.)
q=24.;Z,_,_,_,om,_=equilibrium(q,0.,1); z0=Z@B.T;y0=np.zeros((1,N,8),complex);p0=1j*om*z0;w0=y0.copy()
print('actual ico equilibrium norm',np.linalg.norm(z0[:,:,start:start+12]),'dodeca support residual',np.linalg.norm(z0[:,:, :geom['dodecahedron']['v_offset']]))
assert abs(z0[0,0,i])<1e-12
# Direct full vertex+history, no bright/dark splitting in Fourier reference.
V=2*Hf.T@np.diag(z0[0,0]@R.T)@R
G=2j*om*np.diag([1.]*50+[2.]*8)
ref={t:[] for t in times}; v=np.r_[np.zeros(58),unit,np.zeros(8)]/sqrt(N)
for n in range(N):
    ell=2*r*r*(1-np.cos(2*pi*n/N)); A=np.block([[K+(ell-om**2)*np.eye(50)+V.conj().T@V/2,-V.conj().T],[-V,H+(ell-4*om**2)*np.eye(8)]])
    dyn=np.block([[np.zeros((58,58)),np.eye(58)],[-A,-G]])
    for t in times:ref[t].append((expm(t*dyn)@v)[:58])
for t in times:
    a=np.fft.ifft(np.array(ref[t]),axis=0)*sqrt(N);a[:,:50]*=np.exp(1j*om*t);a[:,50:]*=np.exp(2j*om*t);ref[t]=a
for dt in [.004,.002,.001]:
    for eps in [1e-2,1e-3,1e-4]:
        z=np.repeat(z0,2,axis=0);y=np.repeat(y0,2,axis=0);p=np.repeat(p0,2,axis=0);w=np.repeat(w0,2,axis=0);p[:,0,i]+=np.array([eps,-eps]);q0=charge(z,y,p,w)
        a,b,_=deriv(z,y,0.,K,R)
        for j in range(1,round(max(times)/dt)+1):
            p-=dt*a/2;w-=dt*b/2;z+=dt*p;y+=dt*w;a,b,_=deriv(z,y,0.,K,R);p-=dt*a/2;w-=dt*b/2
            if j in [round(t/dt) for t in times]:
                t=j*dt; d=np.column_stack([(z[0]-z[1])/(2*eps),(y[0]-y[1])/(2*eps)]);r0=ref[round(t)];err=np.linalg.norm(d-r0)/np.linalg.norm(r0)
                print('dt',dt,'eps',eps,'time',t,'relative linear response error',err,'max abs',np.max(abs(d-r0)),'Q error',np.max(abs(charge(z,y,p,w)-q0)),flush=True)
```

## Exact executed stdout
```text
actual ico equilibrium norm 1.6192166999656354e-15 dodeca support residual 1.4960652840372648e-15
dt 0.004 eps 0.01 time 1.0 relative linear response error 3.725332933147044e-05 max abs 5.11935851089547e-06 Q error 3.552713678800501e-15
dt 0.004 eps 0.01 time 4.0 relative linear response error 6.0074426849186234e-05 max abs 8.249065369992751e-06 Q error 3.552713678800501e-15
dt 0.004 eps 0.001 time 1.0 relative linear response error 3.725487373922551e-05 max abs 5.120076450127138e-06 Q error 1.0658141036401503e-14
dt 0.004 eps 0.001 time 4.0 relative linear response error 6.007604161991064e-05 max abs 8.249197795293567e-06 Q error 1.4210854715202004e-14
dt 0.004 eps 0.0001 time 1.0 relative linear response error 3.72548892058423e-05 max abs 5.120083610019021e-06 Q error 7.105427357601002e-15
dt 0.004 eps 0.0001 time 4.0 relative linear response error 6.007605717978235e-05 max abs 8.249198999323002e-06 Q error 1.0658141036401503e-14
dt 0.002 eps 0.01 time 1.0 relative linear response error 9.311920511761321e-06 max abs 1.2792573959089848e-06 Q error 1.4210854715202004e-14
dt 0.002 eps 0.01 time 4.0 relative linear response error 1.5017220767018406e-05 max abs 2.0621414954321456e-06 Q error 1.4210854715202004e-14
dt 0.002 eps 0.001 time 1.0 relative linear response error 9.313435314182757e-06 max abs 1.2799753171870197e-06 Q error 1.7763568394002505e-14
dt 0.002 eps 0.001 time 4.0 relative linear response error 1.5018811742428838e-05 max abs 2.062273916255377e-06 Q error 1.4210854715202004e-14
dt 0.002 eps 0.0001 time 1.0 relative linear response error 9.313451309250278e-06 max abs 1.2799825834729905e-06 Q error 1.7763568394002505e-14
dt 0.002 eps 0.0001 time 4.0 relative linear response error 1.5018827392762067e-05 max abs 2.0622746490617673e-06 Q error 2.842170943040401e-14
dt 0.001 eps 0.01 time 1.0 relative linear response error 2.326934280473653e-06 max abs 3.1926807563165987e-07 Q error 4.618527782440651e-14
dt 0.001 eps 0.01 time 4.0 relative linear response error 3.75318379312696e-06 max abs 5.154335858675409e-07 Q error 4.618527782440651e-14
dt 0.001 eps 0.001 time 1.0 relative linear response error 2.328329982227883e-06 max abs 3.1998600115885367e-07 Q error 3.907985046680551e-14
dt 0.001 eps 0.001 time 4.0 relative linear response error 3.7546787416520376e-06 max abs 5.155658298070379e-07 Q error 4.973799150320701e-14
dt 0.001 eps 0.0001 time 1.0 relative linear response error 2.3283444786503197e-06 max abs 3.19993140559704e-07 Q error 3.907985046680551e-14
dt 0.001 eps 0.0001 time 4.0 relative linear response error 3.7546924552268546e-06 max abs 5.155666399566203e-07 Q error 5.684341886080802e-14
```
