"""Real hidden parity pair from each nontrivial even fibre character."""
from hopf import *
for k in [2,4]:
    Qk,_=character(k);Wk=2*Qk@(Qk.conj().T@E)
    O=np.sqrt(2)*np.column_stack((Wk.real,Wk.imag))
    assert np.linalg.norm(O.T@O-np.eye(8))<1e-10
    X=O.T@O[J];U=O.T@O[R];ang=2*np.pi*k/10;Y=(U-U.T)/(2*np.sin(ang))
    assert max(np.linalg.norm(X@X-np.eye(8)),np.linalg.norm(Y@Y+np.eye(8)),np.linalg.norm(X@Y+Y@X),np.linalg.norm(X@Y@X@Y.T+np.eye(8)))<1e-10
    p=(np.eye(8)+X)/2;m=(np.eye(8)-X)/2
    probs=[]
    for n in range(5):
        W=np.linalg.matrix_power(U,n);a=np.linalg.norm(m@W@p)**2/4;b=np.linalg.norm(p@W@m)**2/4
        assert abs(a-b)<1e-10 and abs(a-np.sin(n*ang)**2)<1e-10
        probs.append(float(a))
    assert abs(np.mean(probs)-.5)<1e-10 and np.linalg.norm(np.linalg.matrix_power(U,5)-np.eye(8))<1e-10
    print('real hidden candidate k',k,'rotation sector-switch',probs,'average',np.mean(probs),'no power gives central -I')
