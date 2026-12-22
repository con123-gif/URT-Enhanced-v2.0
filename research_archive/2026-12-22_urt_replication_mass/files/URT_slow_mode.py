"""Reduced analytic rotating family checked on all 24x190 + 24x64 complex entries.
Runs with Python 3, NumPy, SciPy, mpmath. Use trusted repository revision
02878e55c5ef741524ad99886fa090b8b232072b. The optional --repo path is the
repository root. The only extension to the pinned potential is the canonical
real-time kinetic energy 1/2 (||z_dot||^2+||y_dot||^2), as in the earlier
conditional tests. Clock phases are fixed. No histories eliminated in motion.
"""
from pathlib import Path
from argparse import ArgumentParser
import runpy, sys, importlib.util, tempfile, csv, math
import mpmath as mp
import numpy as np
from numpy.linalg import norm

def load(root):
    car=root/'cathedral_core/native_urt.py'
    src=root/'research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py'
    spec=importlib.util.spec_from_file_location('native_urt',car)
    core=importlib.util.module_from_spec(spec)
    sys.modules[spec.name]=core
    spec.loader.exec_module(core)
    n=runpy.run_path(str(src))
    return core.NativeURTEngine(n),n

def highprecision(a,b,control='native'):
    mp.mp.dps=65
    M=mp.mpf
    a,b=M(str(a)),M(str(b))
    phi=(1+mp.sqrt(5))/2
    delta=M(3)/20-80*mp.pi/(1053*phi)
    if control=='unit stripped':delta=M(1)
    if control=='off':delta=M(0)
    theta=2*mp.pi/phi**2
    def shift(k):return 4*(mp.pi/mp.e)**2*mp.sin(k*(2*mp.pi*9/24-theta)/2)**2
    w2=2+shift(1);H=16+shift(2)
    rho=mp.sqrt(M(27)/20)
    j=mp.sqrt(M(480)/2209)
    def mix(u):return -rho*u/(4-u)
    def scalars(u,v):
        p,q=mp.sqrt(w2+u),mp.sqrt(w2+v)
        D=H-(p+q)**2
        F,G=1+rho*mix(u),1+rho*mix(v)
        h=j*a*b*F*G
        prob=0
        if control=='native':
            prob=1/(1+mp.exp(-mp.log(delta)*delta**2*h*h/4)/delta**2)
        coupling=delta**2*((1+prob)/2-1/D)
        return p,q,F,G,h,delta*h/D,coupling
    def residual(u,v):
        p,q,F,G,h,y,g=scalars(u,v)
        return u-g*j*j*F*(b*G)**2,v-g*j*j*G*(a*F)**2
    u,v=mp.findroot(residual,(0,0),tol=M('1e-57'))
    assert max(abs(t) for t in residual(u,v))<M('1e-53')
    p,q,F,G,h,y,g=scalars(u,v)
    # Stable subtraction at high precision. Zero-amplitude branches are test frequencies only.
    return dict(a=float(a),b=float(b),wp=float(p),wm=float(q),difference=float(q-p),
                plus_high=float(mix(u)),minus_high=float(mix(v)),Y=float(y),source=float(h),
                beat_period=float(2*mp.pi/abs(q-p)) if a*b and abs(q-p)>M('1e-45') else None)

def prepare(eng,n):
    # The original ordering of the three dodecahedral groups is fixed by
    # the missing Cartesian coordinate. Choose a global phase by group.
    g=n['geom']['dodecahedron'];o=g['offset']
    groups=[o+np.flatnonzero(g['points'][:,j]==0) for j in range(3)]
    assert all(len(a)==4 for a in groups)
    d=np.zeros(190,complex)
    for k,group in enumerate(groups):d[group]=np.exp(2j*np.pi*k/3)/np.sqrt(12)
    R=eng.C@eng.Q@eng._V
    j=np.sqrt(480/2209);rho=np.sqrt(27/20)
    h=2*eng.P5@abs(R@d)**2/j
    J=2*eng.P5@np.diag(R@d)@R
    u=(J.conj().T@h/j-d.conj()).conj()/rho
    x=np.column_stack([d,d.conj(),u,u.conj()])
    checks=[norm(x.conj().T@x-np.eye(4)),norm(eng.H@x-x*np.array([2,2,6,6])),
            norm(eng.P5@h-h),abs(norm(h)-1),norm(R@u-rho*(R@d)),
            norm(eng.Hbits@eng.Uh@h-16*eng.Uh@h)]
    # Polynomial identities for arbitrary complex superpositions within this space.
    f=R@d
    checks += [norm(P@f**2) for P in (eng.P3,eng.P5)]
    checks += [norm(eng.P3@abs(f)**2),norm(2*R.T@(f*h)-j*(d+rho*u))]
    assert max(checks)<1e-12,checks
    for k,b in n['geom'].items():
        val=norm(u[b['offset']:b['offset']+b['V']])**2
        assert abs(val-{'octahedron':5/9,'icosahedron':4/9}.get(k,0))<1e-12
    # The lowest 50 of 190 stiffness eigenvectors do not enter the vertex source.
    lam,W=np.linalg.eigh(eng.H)
    keep=lam<2-1e-8
    assert sum(keep)==50 and norm(R@W[:,keep])<1e-10
    m=int(np.argmin([np.abs(np.exp(2j*np.pi*k/24)-np.exp(1j*eng.golden_angle)) for k in range(24)]))
    assert m==9
    print('Carrier winding',m,'max invariant-space residual',max(checks))
    return groups,d,u,h,eng.Uh@h,R

def run(root):
    eng,n=load(root)
    groups,d,u,h,hh,R=prepare(eng,n)
    t=eng.new_state().theta
    D=eng.Delta; eta=eng.eta
    L1,L2=[eng.r**2*eng.clock_laplacian(t,q) for q in (1,2)]
    clock=np.exp(2j*np.pi*9*np.arange(24)/24)[:,None]
    out=Path(tempfile.mkdtemp(prefix="URT_rotation_"))
    def fields(row,phase):
        a,b,p,q=[row[k] for k in ('a','b','wp','wm')]
        # Factor out common lab phase via U(1). 'phase' is the actual slow relative angle.
        left=clock*a*(d+row['plus_high']*u)
        right=clock*b*(d.conj()+row['minus_high']*u.conj())*np.exp(1j*phase)
        y=clock**2*row['Y']*hh*np.exp(1j*phase)
        return left+right, y, 1j*(p*left+q*right),1j*(p+q)*y,-p*p*left-q*q*right,-(p+q)**2*y

    def grad(z,y):
        f,h3,h5=eng.sources(z)
        yface=y@eng.Uh
        rho3=.25*np.sum(abs(h3)**2,axis=1)
        rho5=.25*D**2*np.sum(abs(h5)**2,axis=1)
        p5=1/(1+np.exp(eta*(rho5-rho3))/D**2)
        g3=(1-.5*p5[:,None])*h3-(yface@eng.P3)
        g5=.5*(1+p5[:,None])*D**2*h5-D*(yface@eng.P5)
        gz=z@eng.H.T+L1@z+2*(np.conj(f)*(g3+g5))@R
        gy=y@eng.Hbits.T+L2@y-(h3+D*h5)@eng.Uh.T
        return gz,gy
    # Independent archived potential check and exact Schur gradient cross-check.
    z=n['one'].copy(); y=eng.reduced_energy_and_gradient(eng.new_state(z))[2]
    gz,gy=grad(z,y)
    assert norm(gz-eng.reduced_energy_and_gradient(eng.new_state(z))[1])<1e-10 and norm(gy)<1e-10
    y=y+np.roll(y,1,axis=0)
    gz,gy=grad(z,y)
    for uz,uy in [(gz,0*y),(0*z,gy)]:
        v=norm(uz)+norm(uy)
        uz,uy=uz/v,uy/v
        step=1e-5
        diff=(n['full_action'](z+step*uz,y+step*uy,t)-n['full_action'](z-step*uz,y-step*uy,t))/(2*step)
        assert abs(diff-v)<1e-7,(diff,v)
    print('Full potential and Schur gradient controls passed. Delta',D)
    rows=[]
    for label in ['native','no entropy','unit stripped','off']:
        for a,b in [(1,0),(1,.5),(.5,1),(.5,.25),(.25,.125),(1,1),(.01,.005)]:
            row=highprecision(a,b,label)
            rows.append(dict(control=label,**row))
    def save(name,rows):
        with (out/name).open('w',newline='') as fs:
            w=csv.DictWriter(fs,fieldnames=rows[0].keys())
            w.writeheader();w.writerows(rows)
    save('frequencies.csv',rows)
    samples=[];worst=np.zeros(5)
    for row in rows[:7]:
        data=[]
        a,b,p,q=[row[k] for k in ('a','b','wp','wm')]
        for phase in np.arange(36)*2*np.pi/36:
            z,y,dz,dy,ddz,ddy=fields(row,phase)
            gz,gy=grad(z,y)
            energy=.5*(norm(dz)**2+norm(dy)**2)+n['full_action'](z,y,t)
            charge=(np.vdot(z,dz)+2*np.vdot(y,dy)).imag
            I=np.array([np.sum(abs(z[0,g])**2) for g in groups])
            pred=(a*a+b*b+2*a*b*np.cos(phase-4*np.pi*np.arange(3)/3))/3
            O=np.vdot(z@d.conj(),z@d)/24
            # Direct gauge-invariant, local conserved-charge density and current balance.
            J=np.array([np.vdot(z[0,g],dz[0,g]).imag for g in groups])
            predJ=(p*a*a+q*b*b+(p+q)*a*b*np.cos(phase-4*np.pi*np.arange(3)/3))/3
            loss=np.array([-np.vdot(z[0,g],gz[0,g]).imag for g in groups])
            predLoss=-(p+q)*a*b*row['difference']*np.sin(phase-4*np.pi*np.arange(3)/3)/3
            worst=np.maximum(worst,[norm(gz+ddz),norm(gy+ddy),norm(I-pred),abs(O-a*b*np.exp(1j*phase)),norm(loss-predLoss)])
            assert norm(J-predJ)<1e-12
            data.append((energy,charge))
            if a==1 and b==.5:
                samples.append(dict(fraction=phase/(2*np.pi),I0=I[0],I1=I[1],I2=I[2],Q0=J[0],Q1=J[1],Q2=J[2],full_energy=energy,full_charge=charge))
        variation=np.ptp(data,axis=0)
        assert max(variation)<1e-10
        print('a b',a,b,'relative angular frequency',row['difference'],'beat period',row['beat_period'],'E,Q drift over phase samples',variation)
    assert max(worst)<1e-10
    print('Worst residuals z,y,group intensity,neutral observable,group charge derivative',worst)
    save('cycle.csv',samples)
    for row in rows:
        if row['a']==1 and row['b']==.5: print('control',row['control'],'beat',row['difference'])
    # Spectral protection. Separate the source-free invariant subspaces,
    # containing 50 low modes of the 190 and 56 of the 64 histories.
    W,U=np.linalg.eigh(eng.H)
    dark=U[:,W<2-1e-8]
    P=np.eye(190)-dark@dark.T
    Py=eng.Uh@eng.Uh.T
    assert norm(R@dark)<1e-10 and norm(Py@eng.Hbits-eng.Hbits@Py)<1e-10
    stiff=(W[W>=2-1e-8,None]+np.linalg.eigvalsh(L1)[None,:]).flatten()
    w2=np.min(stiff);omega=np.sqrt(w2)
    ground=U[:,np.abs(W-2)<1e-8]
    # At stiffness 2 there are also pure edge/face spectator modes. Remove
    # all nonvertices by restricting to mean-free vertices for the bound.
    vertex=eng._V
    vlam,ve=np.linalg.eigh(vertex@eng.H@vertex.T)
    active=vertex.T@ve[:,vlam>1e-8]
    assert active.shape==(190,49)
    P=active@active.T
    assert norm(R@P-R)<1e-10 and norm(P@eng.H-eng.H@P)<1e-10
    stiff=(vlam[vlam>1e-8,None]+np.linalg.eigvalsh(L1)[None,:]).flatten()
    assert sum(abs(stiff-w2)<1e-8)==5
    gap=min(stiff[stiff>w2+1e-8])-w2
    assert abs(gap-.060686)<1e-5 and 14-4*w2>4*gap
    print('Protected stiffness, next spacing, excess coefficient',w2,gap,14-4*w2)
    z,y,dz,dy,_,_=fields(rows[1],0)
    def bound(z,y,dz,dy):
        E=.5*(norm(dz)**2+norm(dy)**2)+n['full_action'](z,y,t)
        z,y,dz,dy=z@P,y@Py,dz@P,dy@Py
        Ea=.5*(norm(dz)**2+norm(dy)**2)+n['full_action'](z,y,t)
        Q=(np.vdot(z,dz)+2*np.vdot(y,dy)).imag
        ex=Ea-omega*Q
        assert ex>0
        u=np.sqrt(2*ex/gap)
        leakage=ex+w2*u*u+omega*u*np.sqrt(2*ex)
        return E,Ea,ex,1-(E-Ea+leakage)/E
    tests=[]
    for relative in [0,.001,.01,.05]:
        vals=[]
        for sign in [1,-1,1j,-1j]:
            for k in [int(groups[0][0]),int(groups[1][0]),n['geom']['dodecahedron']['offset'],n['geom']['icosahedron']['offset']]:
                dp=dz.copy()
                dp[0,k]+=sign*relative*norm(dz)
                vals.append(bound(z,y,dp,dy))
        E,Ea,ex,frac=min(vals,key=lambda a:a[-1])
        tests.append(dict(velocity_change=relative,E=E,active_energy=Ea,excess=ex,minimum_fraction=frac))
        print('Velocity impulse, worst all-time lower bound on five-mode energy fraction',relative,frac)
    save('retention.csv',tests)
    print('Output folder',out)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    args=ArgumentParser()
    args.add_argument('--repo',type=Path)
    root=args.parse_args().repo
    if root is None:
        print('Reduced equations only. Supply --repo PATH for full checks.')
        for a,b in [(1,.5),(.5,1),(.5,.25),(1,1)]:
            print(highprecision(a,b))
    else:
        run(root)
