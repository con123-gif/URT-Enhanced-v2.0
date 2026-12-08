"""Alternative: local outgoing pair packet rather than a preformed bound state.
Second-order symmetric exact subflows on finite periodic spatial regulator.
Run: OPENBLAS_NUM_THREADS=1 python recoil.py
"""
import numpy as np
N=24; A=4*(np.pi/np.e)**2; B=A; theta=2*np.pi/((1+np.sqrt(5))/2)**2
w=-.11193580836631549 # strongest archived conditional channel, not fitted

def run(a0,p0,mode,w,dt=.02,L=256,T=12):
    k=2*np.pi*np.arange(N)/N; l=2*np.pi*np.arange(L)/L
    spatial=B*(1-np.cos(l)); a=a0;p=p0
    # Unitary Fourier convention: coordinate origin has flat normalized momentum amplitude.
    if mode=='local':psi=np.ones((N,L),complex)/np.sqrt(N*L)
    elif mode=='minmode':
        psi=np.zeros((N,L),complex);psi[np.argmin(1-np.cos(k-a)),:]=1/np.sqrt(L)
    else:raise ValueError(mode)
    # Local projector in Fourier basis onto constant vector; exact rank-one kick.
    def kick(s):
        nonlocal psi
        psi+=(np.exp(-1j*w*s)-1)*psi.mean()
    def diag(s):
        nonlocal psi,p
        e=A*(1-np.cos(k-a)); weight=np.sum(abs(psi)**2,axis=1)
        p-=s*np.dot(A*np.sin(a-k),weight)
        psi*=np.exp(-1j*s*(e[:,None]+spatial[None,:]))
    def measure():
        weight=abs(psi)**2; e=A*(1-np.cos(k-a))[:,None]+spatial[None,:]
        q=abs(psi.sum())**2/(N*L)
        return p*p/2+np.sum(weight*e)+w*q,weight.sum(),q
    E0,_,q0=measure(); eerr=nerr=0.; amin=amax=a; qr=[]
    for n in range(round(T/dt)):
        # H = rotor drift + rank-one contact + diagonal pair band.
        a+=dt*p/2;kick(dt/2);diag(dt);kick(dt/2);a+=dt*p/2
        E,norm,q=measure();eerr=max(eerr,abs(E-E0));nerr=max(nerr,abs(norm-1));amin=min(amin,a);amax=max(amax,a)
        if n in (round(T/dt)//4-1,round(T/dt)//2-1,round(T/dt)-1):qr.append(q)
    assert nerr<1e-11 and eerr<2e-3
    print(f'{mode} w={w:.12g} a0={a0:.12g} p0={p0:.4g} dt={dt} L={L}: a={a:.12g} p={p:.12g} range=[{amin:.12g},{amax:.12g}] contact={q0:.12g},{qr} Eerr={eerr:.5g} Nerr={nerr:.5g}')
    return np.array([a,p,*qr])
print('Outgoing packet tests: same dispersion and strongest attractive contact, no imposed damping.')
for mode in ['local','minmode']:
    for a,p in [(theta,0),(theta,.1),(0,0),(np.pi/N,0)]:
        run(a,p,mode,w)
    run(theta,0,mode,0.)
    c=run(theta,.1,mode,w);f=run(theta,.1,mode,w,dt=.01,L=512)
    print('joint time/size refinement max abs',np.max(abs(c-f)))
    assert np.max(abs(c-f))<2e-3
print('PASS')
