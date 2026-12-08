# Open clock collision controller and antipodal repair
20261208T161946Z. New hypothesis, not promoted; manager reproduction requested.

## Source and scope
NOV7 research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py (blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348); December 8 native hidden exchange construction uses U=P5 J P3, energies 3,5. Reviewed STATE.md blob dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and RESEARCH_STATE.md blob 91e1c96fdf5cc470174397d83fde377bc05685fd. Coordination: read sibling commits cf70918ae368a2f09bf0407b52d508ca70818a76 (Euclidean interacting vacuum), 2b0fdca7a7937aaac3fe720a268c3c349d329664 (Haar transfer), cf1d0ab655fef1000c08b61bc90dc1cc0b82dcf1 (nonlinear beam audit); searched private worker checkpoints and seven supplied source archives. No RH work.

## Construction
A charge-two mobile carrier propagates on native 24-clock ring with hopping t=|q|² and phases 2 theta, theta=2 pi/phi². Attach semi-infinite same-hopping lead at node 0. Four J-paired internal doublets have relative energies diag(0,2), X=U+U†; contact t(I-X) is positive, same hopping coefficient as clock, not proved native. Charge-neutral internal mixing; inversion requires oriented contact. Lead phase gauged away. Hamiltonian is a bounded self-adjoint positive operator (graph Laplacians and positive on-site terms), conserves norm and total energy. First-order Schrödinger dynamics, lead, contact geometry, and incident incoherent carrier supply are NEW hypotheses. No measured numbers, Delta or target used. This is not the original nonlinear action and not a derived autonomous preparation.

For total energy E let e_j=E-2j; open channels 0<e_j<4t. Solve e_j=2t(1-cos k_j); outgoing/decaying z_j=exp(i k_j), |z|<=1. Sigma=-t z, Gamma=2t Im z on open channels, otherwise zero. Bare local ring resolvent R_j=24^-1 sum_m [e_j-2t(1-cos(2pi m/24-2theta))+i0]^-1. Add ring-lead edge degree and exchange onsite: effective inverse contact Green has diagonal a_j=1/R_j-2t-Sigma_j and offdiagonal t. Flux-normalized flip probability F(E)=Gamma0 Gamma1 t²/|a0 a1-t²|², obtained by outgoing resolvent amplitudes. No-ring control a_j=e_j-2t-Sigma_j. Equal total energy forward/reverse probability identical by this formula. Numerical i0=1e-10 is regulator only.

Repeated independent collisions with incident kinetic law w give p'=a+(1-a-b)p, a=E_w F(e), b=E_w F(e+2); outgoing orthogonal channels remove coherences for diagonal input. Energy difference goes into the carrier, so local entropy decrease need not violate global conservation. If 0<a+b<2 the basin is all [0,1], p*=a/(a+b); verified five starts. Uniform energy (flux-weight sin k) gives exactly a=b by translating the integral since F supported in [2,4t]. Cold injection at native ring minimum kinetic energy has a=0 and finite b for golden and half-flux, so selects pure P3, not finite universal reverse amplitude. Flat ring minimum at zero kinetic energy is a band-edge limit with no incoming flux. Broad distributions give O(1) p5. The phase is externally held; the isolated ring lowest energy is minimized at trivial total holonomy, not golden, so autonomous locking is not derived.

Second construction: antipodal oriented exchange t(I+X) at node12 (inversion-odd actuator), with same-sign control. Restrict ring resolvent to nodes0,12, diagonal mean denominators, offdiag mean((-1)^m denominators). Invert each block, subtract degree and contact terms, add lead self-energy at node0. F via same flux formula from 4x4 inverse. Coherent two-path cancellation does not suppress broadband p5. No reciprocity evasion.

## Executable certificate
Save code as check.py, run OPENBLAS_NUM_THREADS=1 python check.py with NumPy and SciPy. Numerical i0 only regulator. First route full matrix crosscheck 1.42e-14; mesh differences <=3.34e-5. Second route probability bounds checked, not independently reconstructed or mesh refined.
```python
import numpy as np
from scipy.integrate import simpson
N=24; phi=(1+np.sqrt(5))/2; t=(np.pi/np.e)**2; theta=2*np.pi/phi**2; gap=2.
def roots(E):
    x=1-np.asarray(E,dtype=complex)/(2*t)
    z=np.exp(1j*np.arccos(x))
    return np.where(abs(z)>1+1e-10,1/z,z)
def flip(E,th,ring=True):
    E=np.asarray(E); e=E[...,None]-np.array([0,gap]); z=roots(e); sigma=-t*z
    gamma=np.where((e>0)&(e<4*t),2*t*z.imag,0)
    if ring:
        lam=2*t*(1-np.cos(2*np.pi*np.arange(N)/N-2*th))
        R=np.mean(1/(e[...,None]-lam+1e-10j),axis=-1)
        a=1/R-2*t-sigma
    else:
        a=e-2*t-sigma
    det=a[...,0]*a[...,1]-t*t
    G01=-t/det
    T=gamma[...,0]*gamma[...,1]*abs(G01)**2
    assert np.min(T)>=-1e-12 and np.max(T)<=1+1e-8
    return T
def direct(E,th):
    L=np.eye(N,dtype=complex)*2*t
    for j in range(N):
        k=(j+1)%N; L[k,j]=-t*np.exp(2j*th); L[j,k]=L[k,j].conjugate()
    H=np.kron(np.eye(2),L)+np.kron(np.diag([0,gap]),np.eye(N)); ix=[0,N]
    H[np.ix_(ix,ix)]+=t*np.array([[2,-1],[-1,2]])
    e=E-np.array([0,gap]); z=roots(e); gam=np.where((e>0)&(e<4*t),2*t*z.imag,0)
    M=(E+1e-10j)*np.eye(2*N)-H; M[ix,ix]+=t*z
    G=np.linalg.inv(M)[N,0]; return np.prod(gam)*abs(G)**2
def report(th,ring=True,n=32768):
    k=(np.arange(n)+.5)*np.pi/n; e=2*t*(1-np.cos(k)); up=flip(e,th,ring); dn=flip(e+gap,th,ring)
    rows=[]
    for name,w in [('uniform_k',np.ones(n)),('flux',np.sin(k)),('local_endpoint',np.sin(k)**2)]:
        a=np.dot(w,up)/w.sum(); b=np.dot(w,dn)/w.sum(); p=a/(a+b); rho=abs(1-a-b)
        starts=np.array([0.,.1,.5,.9,1.]); evolved=p+(starts-p)*(1-a-b)**1000
        assert max(abs(evolved-p))<1e-8
        rows.append((name,a,b,p,rho))
    if ring:
        low=np.min(2*t*(1-np.cos(2*np.pi*np.arange(N)/N-2*th)))
        a=float(flip(low,th)); b=float(flip(low+gap,th)); rows.append(('ring_min',a,b,a/(a+b) if a+b else np.nan,abs(1-a-b)))
    return rows
if __name__=='__main__':
    print('t',t,'gap',gap,'golden link theta',theta,'bandwidth',4*t)
    err=max(abs(float(flip(E,th))-direct(E,th)) for th in [theta,0,np.pi/48] for E in np.linspace(2.13,5.2,13)); print('full matrix error',err); assert err<1e-7
    for name,th,ring in [('golden',theta,True),('flat',0,True),('half_flux',np.pi/48,True),('alternate',np.pi/83,True),('no_ring',0,False)]:
        r=report(th,ring); r2=report(th,ring,65536); print(name)
        for x,y in zip(r,r2): print(x[0],*[f'{v:.12g}' for v in y[1:]],'refine',max(abs(np.array(x[1:])-np.array(y[1:]))))
    for E in np.linspace(2.01,4*t-.01,41): assert abs(float(flip(E,theta))-direct(E,theta))<1e-7
    print('PASS')
def signed_flip(E,th,sign=-1):
    E=np.asarray(E); e=E[...,None]-np.array([0,gap]); z=roots(e)
    m=np.arange(N); lam=2*t*(1-np.cos(2*np.pi*m/N-2*th)); d=1/(e[...,None]-lam+1e-10j)
    a=d.mean(-1); b=(d*(-1.)**m).mean(-1); det=a*a-b*b
    K=np.zeros(E.shape+(4,4),complex)
    for j in range(2):
        i=2*j; K[...,i,i]=a[...,j]/det[...,j]-2*t+t*z[...,j]; K[...,i+1,i+1]=a[...,j]/det[...,j]-t
        K[...,i,i+1]=K[...,i+1,i]=-b[...,j]/det[...,j]
    K[...,0,2]=K[...,2,0]=t; K[...,1,3]=K[...,3,1]=sign*t
    G=np.linalg.inv(K)[...,2,0]; gam=np.where((e>0)&(e<4*t),2*t*z.imag,0)
    T=gam[...,0]*gam[...,1]*abs(G)**2; assert T.min()>=0 and T.max()<1+1e-8
    return T
if __name__=='__main__':
    print('ANTIPODAL REPAIR')
    for th in [theta,0,np.pi/48]:
        for sign in [-1,1]:
            k=(np.arange(32768)+.5)*np.pi/32768; e=2*t*(1-np.cos(k)); u=signed_flip(e,th,sign); d=signed_flip(e+gap,th,sign)
            for name,w in [('uniform_k',np.ones_like(k)),('flux',np.sin(k)),('local_endpoint',np.sin(k)**2)]:
                a=np.dot(w,u)/w.sum(); b=np.dot(w,d)/w.sum(); print(f'{th:.9g}',sign,name,*[f'{x:.12g}' for x in (a,b,a/(a+b),abs(1-a-b))])
    print('SIGNED PASS')
```
## Executed output
Columns a,b,p*,contraction, refinement.
```
t 1.3357057070547476 gap 2.0 golden link theta 2.399963229728653 bandwidth 5.34282282821899
full matrix error 1.4210854715202004e-14
golden
uniform_k 0.0867283103645 0.0983851202204 0.468514413516 0.814886569415 refine 2.1116873011761683e-05
flux 0.111183624614 0.111181178647 0.500005499898 0.77763519674 refine 2.7702764188453077e-05
local_endpoint 0.124211665223 0.113548688036 0.522423791522 0.762239646741 refine 3.333369934788166e-05
ring_min 0 0.00272270422854 0 0.997277295771 refine 0.0
flat
uniform_k 0.0859359242603 0.122660220623 0.411972734723 0.791403855116 refine 1.2269300825318297e-07
flux 0.118311296679 0.118311234519 0.500000131348 0.763377468802 refine 1.4393389946576464e-07
local_endpoint 0.136727521339 0.117283830345 0.538273271775 0.745988648315 refine 1.7759615689172392e-07
ring_min 0 0 nan 1 refine 0.0
half_flux
uniform_k 0.088747217182 0.0952642174306 0.48229186066 0.815988565387 refine 2.8670188445545364e-10
flux 0.114202329377 0.114202329279 0.500000000214 0.771595341343 refine 3.3390123999055277e-10
local_endpoint 0.127413912243 0.120752982895 0.513420261682 0.751833104862 refine 3.6271452508174207e-10
ring_min 0 0.004470080564 0 0.995529919436 refine 0.0
alternate
uniform_k 0.0827179464527 0.0933030440838 0.46993228592 0.823979009464 refine 1.835637904662457e-05
flux 0.105528460399 0.105530485494 0.499995202536 0.788941054107 refine 2.484375506089931e-05
local_endpoint 0.117459267143 0.108766963044 0.519211530184 0.773773769812 refine 2.9734698080319255e-05
ring_min 0 0.0028691393084 0 0.997130860692 refine 0.0
no_ring
uniform_k 0.401284878115 0.401284878115 0.5 0.197430243769 refine 1.0933675859137182e-07
flux 0.478734157465 0.478734157465 0.5 0.0425316850697 refine 1.6523958162872887e-07
local_endpoint 0.514038017986 0.514038017986 0.5 0.0280760359725 refine 2.0397591149468042e-07
PASS
ANTIPODAL REPAIR
2.39996323 -1 uniform_k 0.0922036931414 0.103190227564 0.471886191794 0.804606079295
2.39996323 -1 flux 0.11972639979 0.119726399277 0.500000001071 0.760547200932
2.39996323 -1 local_endpoint 0.134241718416 0.124791910855 0.518240503343 0.740966370729
2.39996323 1 uniform_k 0.0963181351609 0.109608447347 0.467730459992 0.794073417493
2.39996323 1 flux 0.125424598237 0.125424597869 0.500000000734 0.749150803894
2.39996323 1 local_endpoint 0.141321725915 0.128591847604 0.523581397083 0.730086426481
0 -1 uniform_k 0.14906011331 0.171715949086 0.464685900179 0.679223937604
0 -1 flux 0.196573382701 0.196573223766 0.500000202131 0.606853393533
0 -1 local_endpoint 0.220640740512 0.210354050382 0.511933659463 0.569005209106
0 1 uniform_k 0.102359368332 0.132685785745 0.43548810327 0.764954845923
0 1 flux 0.131345687675 0.131345641563 0.500000087769 0.737308670763
0 1 local_endpoint 0.145370507044 0.129143041997 0.529556765237 0.72548645096
0.0654498469 -1 uniform_k 0.0887472173112 0.09526421746 0.482291860946 0.815988565229
0.0654498469 -1 flux 0.114202329541 0.11420232929 0.500000000548 0.771595341169
0.0654498469 -1 local_endpoint 0.127413912485 0.120752982949 0.513420262045 0.751833104566
0.0654498469 1 uniform_k 0.0887472173112 0.09526421746 0.482291860946 0.815988565229
0.0654498469 1 flux 0.114202329541 0.11420232929 0.500000000548 0.771595341169
0.0654498469 1 local_endpoint 0.127413912485 0.120752982949 0.513420262045 0.751833104566
SIGNED PASS
```
## Manager handoff
No gate closure. Cold rate regulator and band-edge limit not independently certified. No full nonlinear NOV7 scattering or Q161 charged response; no physical electromagnetic coupling computed. Next repair: derive incident energy law and signed contact vertex from NOV7 pair annihilation/inverse production with self-consistent outgoing radiation and conserved total energy; use spontaneous emission into a continuum, compare incoming/outgoing energy flux instead of assuming repeated fresh carriers; derive first-order time or replace with wave dispersion and compute dynamic holonomy. No autonomous clock lock or finite target reverse rate. Original files and schedules untouched.
