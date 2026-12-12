"""Native conditional Q161 matched-momentum response. Usage: python response.py ROOT."""
import sys, hashlib, time
from pathlib import Path
import numpy as np
from scipy.linalg import null_space
from itertools import product
start=time.monotonic()
root=Path(sys.argv[1]).resolve()
src=root/'research_archive/2026-11-17_q161_thermodynamic_photon/Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py'
raw=src.read_text(); print('Q161 blob',hashlib.sha1(b'blob '+str(len(src.read_bytes())).encode()+b'\0'+src.read_bytes()).hexdigest(),flush=True)
ns={'__file__':str(src),'__name__':'source_prefix'}
exec(compile(raw.split('# Fix: source-native KMS transfer scale')[0],str(src),'exec'),ns)
D=ns['D']; es=np.r_[ns['er'],ns['el']]; ns['M']=float(ns['v'].M_EXACT);ns['pairs']=[(1.,6),(2/3,18),(1/3,18)]
print('native modes',len(es),'zero',sum(abs(es)<1e-8),'sum E2',es@es,'M,r',ns['M'],ns['r'],flush=True)
h=raw[raw.index('def H_original('):raw.index('def K4_original(')]
h=h.replace('def H_original(nt,ns,mode,compressed=True):','def H_original(shape,mode,theta,compressed=True):')
h=h.replace('k=2*np.pi*np.array(mode)/np.array([nt,ns,ns,ns])','k=2*np.pi*np.array(mode)/shape')
a=h.index('    momenta=');b=h.index('    length=',a)
h=h[:a]+'''    momenta=2*np.pi*(np.array(list(product(*[range(n) for n in shape])))+np.array([.5,0,0,0]))/shape
'''+h[b:]
h=h.replace('uu=momenta[pos:pos+4096]@D.T','uu=(momenta[pos:pos+4096]+q*np.array(theta)/shape)@D.T')
exec(h,ns)
Hfn=ns['H_original']; T=np.eye(4);T[0,1:]=-.5

def mass(kappa):
    mm=(kappa*es)**2; key,ix=np.unique(np.round(mm,12),return_inverse=True); w=np.bincount(ix); masses=np.bincount(ix,weights=mm)/w
    assert len(mm)==888 and sum(w)==888 and max(abs(masses[ix]-mm))<1e-11
    ns.update(mu2=mm,masses=masses,weights=w)
    print('kappa',kappa,'mass classes',len(w),'max grouping spread',max(abs(masses[ix]-mm)),flush=True)

def response(shape,mode,theta,full=False):
    shape=np.array(shape);H,ward=Hfn(shape,mode,theta,not full); k=2*np.pi*np.array(mode)/shape
    g=1-np.exp(-1j*D@k); N=null_space(g.conj()[None]); K=N.conj().T@H@N; ev=np.linalg.eigvalsh(K)
    lookup={tuple(d):i for i,d in enumerate(D)}; row=np.zeros(11,complex)
    for i in range(3,11):
        j=lookup[tuple(np.r_[1,-1-D[i,1:]])]
        row[i]+=1/16;row[j]+=np.exp(-1j*D[i]@k)/16
    assert abs(row@g)<1e-12 and abs((T@k)[0])<1e-12
    b=N.conj().T@row.conj(); norm=np.linalg.norm(b); u=b/norm; U=null_space(u.conj()[None]); A=np.vdot(u,K@u).real; cross=U.conj().T@K@u; C=U.conj().T@K@U
    if ev[0]<=0:
        print('UNSTABLE',list(shape),mode,'min',ev[0], 'ward',ward,flush=True);return None
    cov=np.vdot(cross,np.linalg.solve(C,cross)).real; Fh=A-cov; pot=np.vdot(b,np.linalg.solve(K,b)).real
    assert abs(pot*Fh/norm**2-1)<1e-10
    out=dict(shape=shape.tolist(),mode=list(mode),kphys=(T@k).tolist(),minimum=float(ev[0]),ward=float(ward),A=float(A),cov=float(cov),fraction=float(cov/A),F=float(Fh),R=float(pot),inverse=float(4*np.pi/(np.linalg.norm(T@k)**2*pot)))
    print(out,flush=True);return out

if __name__=='__main__':
    theta=np.pi*np.array([0,1.5,1.5,1.5]); rows=[]; mass(1/256)
    for shape in [(4,4,4,4),(4,4,4,8),(8,8,8,4),(8,8,8,8),(12,12,12,8)]:
        for m in [1,2,3] if shape[0]>=8 else [1]:
            rows.append(response(shape,(m,m,m,0),theta))
        if shape== (8,8,8,8): rows.append(response(shape,(1,1,0,1),theta))
    print('full mass control',flush=True)
    a=response([4]*4,(1,1,1,0),theta,full=True)
    assert abs(a['R']/rows[0]['R']-1)<1e-9
    print('zero scale control',flush=True);mass(0.)
    for m in [1,2]: rows.append(response([8]*4,(m,m,m,0),theta))
    print('PASS',time.monotonic()-start,flush=True)
