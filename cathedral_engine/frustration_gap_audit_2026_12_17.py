"""Native spectral feedback audit; exploratory coupling, not a mass derivation."""
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import logsumexp
from cathedral_engine.geometry import hodge_dirac_190, vertices, solid_offsets, SOLIDS
from cathedral_engine.histories import hbits
from cathedral_engine.clock import native_clock_spectrum

def main():
    D=np.asarray(hodge_dirac_190(),float)
    A=D@D
    a,U=np.linalg.eigh(A)
    h=np.linalg.eigvalsh(hbits())
    c=np.asarray(native_clock_spectrum(2))
    phi=(1+np.sqrt(5))/2
    beta=-2*np.log(0.002489189840420)
    base=a[:,None,None]+h[None,:,None]+c
    I=(a[:,None,None]-5)*(h[None,:,None]-10)*np.sin(c*2*np.pi/phi**2)/phi**2
    def F(g):
        return -logsumexp(-beta*(base+g*I+g*g/2))/beta
    xs=np.linspace(-I.max(),-I.min(),301)
    fs=[F(x) for x in xs]
    mins=[minimize_scalar(F,bounds=(xs[i-1],xs[i+1]),method="bounded") for i in range(1,len(xs)-1) if fs[i]<=min(fs[i-1],fs[i+1])]
    g=min([(r.fun,r.x) for r in mins]+[(fs[0],xs[0]),(fs[-1],xs[-1])])[1]
    for label,E in [("control",base),("feedback",base+g*I+g*g/2)]:
        d=E-E.min()
        prob=np.exp(-beta*d);prob/=prob.sum()
        q=(U**2)@prob.sum((1,2))
        print(label,E.min(),np.sum(d<1e-8),d[d>1e-8].min(),1/(q@q))
    K=np.zeros_like(A)
    offsets=solid_offsets()
    for s,t in zip(SOLIDS,SOLIDS[1:]):
        x=np.asarray(vertices(s),float);y=np.asarray(vertices(t),float)
        x/=np.linalg.norm(x,axis=1)[:,None];y/=np.linalg.norm(y,axis=1)[:,None]
        sim=x@y.T
        for i,j in zip(*np.where(np.isclose(sim,sim.max(axis=1)[:,None])|np.isclose(sim,sim.max(axis=0)[None,:]))):
            m,n=offsets[s][0]+i,offsets[t][0]+j
            K[m,m]+=1;K[n,n]+=1;K[m,n]-=1;K[n,m]-=1
    print("links",np.count_nonzero(np.triu(K,1)),"commutator",np.linalg.norm(A@K-K@A))
    for M in [A,A+K]:
        e=np.linalg.eigvalsh(M)
        print("zero modes",sum(abs(e)<1e-8),"positive gap",e[e>1e-8].min())

if __name__=="__main__":
    main()
