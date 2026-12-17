"""Experimental extension, not a derived physical Hamiltonian.
Run python -m cathedral_engine.experimental_thermal_feedback.
Native five-solid geometry, history and clock; higher polytopes and charged join remain open.
"""
import numpy as np
from .geometry import hodge_dirac_190
from .histories import hbits
from .clock import native_clock_spectrum

def run():
    D=np.asarray(hodge_dirac_190(),dtype=float)
    A=D@D
    h=np.linalg.eigvalsh(np.asarray(hbits(),dtype=float))
    c=np.asarray(native_clock_spectrum(2))
    # Experimental common geometric coordinate couples all three spectra.
    # Unit stiffness and coupling are hypotheses, not physical derivations.
    a=np.linalg.eigvalsh(A)
    base=a[:,None,None]+h[None,:,None]+c[None,None,:]
    interaction=(a[:,None,None]-h[None,:,None])*c[None,None,:]
    beta=-2*np.log(0.002489189840420)
    def state(g):
        E=base+g*interaction+g*g/2
        z=-beta*E
        m=z.max()
        w=np.exp(z-m); p=w/w.sum()
        F=-(m+np.log(w.sum()))/beta
        U=np.sum(p*E)
        S=beta*(U-F)
        force=np.sum(p*interaction)+g
        return F,U,S,force
    g=0.
    for _ in range(100):
        F,U,S,f=state(g)
        if abs(f)<1e-10: break
        step=1.
        while state(g-step*f)[0]>F and step>1e-12: step*=.5
        g-=step*f
    print(dict(states=base.size,initial=state(0.),final=state(g),coordinate=g))
if __name__=='__main__': run()
