"""Manager independent certificate. Python 3 + numpy/scipy/mpmath.
Run: OPENBLAS_NUM_THREADS=1 python manager_certificate.py /path/to/native_nov7.py
No target rail or experimental inputs. Unit gains and c=1 are controls only.
"""
import hashlib, sys
from pathlib import Path
import numpy as np
from scipy.linalg import eigvalsh
raw=Path(sys.argv[1]).read_bytes()
sha=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
assert sha=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s=raw.decode().split('def history_source_solve')[0]
s='\n'.join(x for x in s.splitlines() if not x.startswith(('Delta=','eta=')))
g={};exec(compile(s,'native_nov7.py','exec'),g)
N,r=g['N'],g['r']; H=g['Hbits']; U=g['Uh']; P3,P5=g['P3'],g['P5']
K=g['Cbridge'].copy()
for item in g['geom'].values():
    o,V,E,F=[item[x] for x in ('offset','V','E','F')]; b1,b2=item['b1'],item['b2']
    K[o:o+V,o:o+V]+=b1@b1.T
    K[o+V:o+V+E,o+V:o+V+E]+=b2@b2.T
    K[o+V+E:o+V+E+F,o+V+E:o+V+E+F]+=b2.T@b2
assert eigvalsh(K)[0]>-1e-10 and eigvalsh(H)[0]>-1e-10
assert np.linalg.norm(U.T@U-g['Ph'])<1e-10
assert np.linalg.norm(H@U@P3-18*U@P3)<1e-10 and np.linalg.norm(H@U@P5-16*U@P5)<1e-10
R=g['C']@g['Plinear']; Q=R@R.T; w=[2*np.trace(P@(Q*Q)) for P in (P3,P5)]
# Onsite source Gaussian moment independent of the link kinetic coefficient.
# For arbitrary finite gains gs, use E*=N*(190 cz+64 cy+tr(K+H)/2+r²*254+sum(gs² ws)/2).
E0=N*(190+64+(np.trace(K)+np.trace(H))/2+r*r*254+sum(w)/2)
print('native blob',sha)
print('traces',np.trace(K),np.trace(H),'Wick source moments',*[float(x) for x in w])
print('unit control Gaussian variational bound %.12f'%E0)
# Independent Wick control, complex Gaussian with E|x|²=1.
rng=np.random.default_rng(812); ns=40000; x=(rng.normal(size=(ns,50))+1j*rng.normal(size=(ns,50)))/np.sqrt(2)
f=(x@R.T)**2
mc=np.array([np.mean(np.sum(abs(f@P)**2,axis=1)) for P in (P3,P5)])
assert np.max(abs(mc-w)/w)<.025
print('40000 complex Gaussian control',*mc)
# Neutral charge configurations including negative charges and charge-two components.
# E_j-E_{j-1}=ell_j; compact link electric integers, no continuous flux shift.
maxerr=0.
for _ in range(128):
    ell=rng.integers(-3,4,N);ell[-1]=-sum(ell[:-1]); ss=np.cumsum(ell); e=int(rng.integers(-20,21)); E=e+ss
    assert np.array_equal(E-np.roll(E,1),ell)
    # integer arithmetic identity N sum(E²) = (sum E)² + N sum(s²)-(sum s)².
    assert N*sum(E*E)==sum(E)**2+N*sum(ss*ss)-sum(ss)**2
    opt=int(np.floor(-np.mean(ss)+.5)); candidates=np.arange(opt-4,opt+5)
    assert sum((opt+ss)**2)==min(sum((c+ss)**2) for c in candidates)
print('128 exact integer Gauss-law / flux-minimization controls passed')
# Independently verify comparison-rotor inequalities including improved N factor.
# Fourier cutoffs are numerical controls; theorem is integration by parts.
for a in [0.01,1.,100.]:
    for rad in [10.,100.,1000.]:
        b=2*r*r/(np.pi*N)**2; m=np.arange(-100,101,dtype=float); v=b*rad*rad
        mat=np.diag(N*a*m*m+v/2)+np.diag(np.full(len(m)-2,-v/4),2)+np.diag(np.full(len(m)-2,-v/4),-2)
        E,V=np.linalg.eigh(mat); z=V[:,0]; lo=np.sqrt(N*a*b)*rad/(1+2*np.sqrt(N*a/b)/rad)
        assert E[0]>=lo-1e-9
        for k in [1,2,3,4]:
            moment=abs(z[k:]@z[:-k]); bound=2*np.sqrt(max(E[0],0)/(N*a))/k
            assert moment<=bound+1e-9
print('9 collective rotor checks and 36 Fourier inequalities passed')
for multiple in [1,10,100,1000]:
    a=multiple*E0
    print('a/E*=%d, first Fourier upper %.12f, TV upper %.12f'%(multiple,2*np.sqrt(E0/(N*a)),np.sqrt(E0/a)))
print('PASS; finite controls, not full many-body solution')
