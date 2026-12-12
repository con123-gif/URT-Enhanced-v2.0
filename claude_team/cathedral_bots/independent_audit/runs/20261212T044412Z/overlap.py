import ast,sys,hashlib
from pathlib import Path
import numpy as np
raw=Path(sys.argv[1]).read_bytes();assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
tree=ast.parse(raw.decode().split('# For any 50-component complex vertex scalar')[0]);tree.body=[n for n in tree.body if not(isinstance(n,ast.Assign) and any(isinstance(a,ast.Name) and a.id in ('Delta','eta') for a in n.targets))];s={};exec(compile(tree,'native geometry','exec'),s)
points=np.vstack([s['unitrows'](g['points']) for g in s['geom'].values()]);x,y,z=points.T
spin=np.zeros((len(z),2),complex);k=z>-1+1e-12;spin[k,0]=np.sqrt((1+z[k])/2);spin[k,1]=(x[k]+1j*y[k])/np.sqrt(2*(1+z[k]));spin[~k,1]=1
G=spin.conj()@spin.T;idx=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in s['geom'].values()]);C=s['Cbridge'][np.ix_(idx,idx)]
bridge=C*G;assert np.linalg.eigvalsh(bridge).min()>-1e-10
rows=[[],[]];tails=[[],[]]
for name,g in s['geom'].items():
    o=g['v_offset'];edge=[];W=[]
    for f in g['faces']:
        j=np.array(f)+o;w=np.prod(G[j,np.roll(j,-1)]);W.append(w)
    W=np.array(W);ph=np.angle(W);p=len(g['faces'][0]);nf=g['F'];assert np.max(abs(ph-2*np.pi/nf))<1e-12
    edges=np.argwhere(g['b1'].T!=0).reshape(g['E'],2,2)[:,:,1]+o
    for i,j in edges:
        b=G[i,j];edge.append(abs(b));assert abs(b)>1e-12
        for q,link in enumerate([b,b/abs(b)]):
            for ii,jj,ll in [(i,j,link),(j,i,link.conjugate())]:
                row=np.zeros(50,complex);row[ii]=1;row[jj]=-ll;rows[q].append(row/np.sqrt(2));tails[q].append(ii)
    print(name,'face count',nf,'edge modulus',np.mean(edge),'W modulus',np.mean(abs(W)),'phase',ph[0],'chern sum',sum(ph)/(2*np.pi),'raw face cost',np.mean(1-W.real),'phase face cost',np.mean(1-np.cos(ph)))
    assert np.max(abs(abs(W)-np.mean(edge)**p))<1e-12
rng=np.random.default_rng(12);phase=np.exp(1j*rng.uniform(0,2*np.pi,50));Gp=phase.conj()[:,None]*G*phase[None,:]
for name,B,tt in zip(["raw","unit"],rows,tails):
    B=np.array(B);T=B.conj().T@B+bridge;lam=np.linalg.eigvalsh(T);prob=lam/lam.sum();entropy=-sum(prob[prob>0]*np.log(prob[prob>0]));print(name,'T trace',np.trace(T).real,'min',lam[0],'max',lam[-1],'entropy',entropy,'purity',sum(prob**2))
    assert lam.min()>0
    Bp=B.copy()
    for n,row in enumerate(B):
        i=tt[n]
        Bp[n]=row*phase/phase[i]
    Tp=Bp.conj().T@Bp+C*Gp;assert np.max(abs(Tp-phase.conj()[:,None]*T*phase[None,:]))<1e-12
print('all-five positive overlap alternatives pass; not a native B identification')
