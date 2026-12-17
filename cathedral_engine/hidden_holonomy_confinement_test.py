"""Exploratory parameter-free-in-lattice-units test, not a derived physical lattice.
Compare commuting and anticommuting hidden transport on a periodic 2D lattice.
Eight hidden states: four identical copies of the native X,J multiplicity algebra.
"""
import numpy as np
from scipy.sparse import eye, kron, csr_matrix
from scipy.sparse.linalg import eigsh

def run(n, frustrated):
    X=np.diag([-1.,1.])
    J=np.array([[0.,-1.],[1.,0.]])
    U=np.kron(X,np.eye(4))
    V=np.kron(J if frustrated else X,np.eye(4))
    T=csr_matrix(np.roll(np.eye(n),1,axis=0))
    A=kron(kron(T,eye(n)),csr_matrix(U))
    B=kron(kron(eye(n),T),csr_matrix(V))
    H=4*eye(8*n*n)-A-A.T-B-B.T
    # Exact Fourier reduction avoids arbitrary eigenvectors in degenerate spaces.
    bands=[]
    for k in 2*np.pi*np.arange(n)/n:
        for q in 2*np.pi*np.arange(n)/n:
            M=4*np.eye(8)-np.exp(1j*k)*U-np.exp(-1j*k)*U.T-np.exp(1j*q)*V-np.exp(-1j*q)*V.T
            bands.append(np.linalg.eigvalsh(M))
    e=np.array(bands)
    print(n,frustrated,"gap above zero",e.min(),"bandwidth",e[:,0].ptp() if hasattr(e[:,0],"ptp") and np.__version__.startswith("1.") else np.ptp(e[:,0]),"Bloch site IPR",1/n**2)
    assert np.isclose(e.min(),4-2*np.sqrt(2) if frustrated else 0)
if __name__=="__main__":
    for n in (8,16,32):
        for f in (False,True): run(n,f)
