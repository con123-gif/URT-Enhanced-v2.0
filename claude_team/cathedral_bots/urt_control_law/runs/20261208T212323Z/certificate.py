"""Finite native-clock / infinite relative-line pair recoil. Conditional extension.
Python 3, mpmath. Run: python certificate.py > results.txt
"""
import mpmath as m
m.mp.dps=65
N=24; r=m.pi/m.e; A=4*r*r; B=A; theta=2*m.pi/((1+m.sqrt(5))/2)**2
ks=[2*m.pi*j/N for j in range(N)]
# Native moving-contact projected cross strengths from previous control run,
# R/L, separate/shared quartic. Decimal inputs are numerical eigenvalues,
# not fitted. Alternative strengths have same provenance.
ws=list(map(m.mpf,['-.00987654320987652','-.046090534979423954','-.029292296049437568','-.11193580836631549']))
def fmt(x):return m.nstr(x,14)
def solve(a,w):
    e=[A*(1-m.cos(k-a)) for k in ks]; emin=min(e)
    # E=emin-binding, exact resolvent equation. Monotone in binding.
    def G(d):return sum(1/m.sqrt((v-emin+d)*(v-emin+d+2*B)) for v in e)/N
    lo=m.mpf('1e-65'); hi=abs(w)
    assert G(lo)>1/abs(w)>G(hi)
    for _ in range(190):
        mid=(lo+hi)/2
        if G(mid)>1/abs(w):lo=mid
        else:hi=mid
    d=(lo+hi)/2; E=emin-d
    assert abs(G(d)*abs(w)-1)<m.mpf('1e-38')
    return E

def calc(w):
    E=solve(0,w); d=[A*(1-m.cos(k))-E for k in ks]; f=[A*m.sin(k) for k in ks]
    # Integral I_j(z)=int dp/(2pi)/(d_j+B(1-cos p)-z).
    def I(j,z,retarded=False):
        # product of principal square roots gives negative real beyond upper edge
        v=1/(m.sqrt(d[j]-z)*m.sqrt(d[j]+2*B-z))
        if retarded and m.im(z)<0 and d[j]<m.re(z)<d[j]+2*B:v=-v
        return v
    n2=[(v+B)/(v*(v+2*B))**m.mpf('1.5') for v in d]; C2=N/sum(n2)
    b=C2*sum(A*m.cos(k)*x for k,x in zip(ks,n2))/N
    I2=n2
    I3=[(2*(v+B)**2+B**2)/(2*(v*(v+2*B))**m.mpf('2.5')) for v in d]
    s0=2*C2*sum(fj*fj*x for fj,x in zip(f,I3))/N
    K=b-s0
    def S(z,retarded=False):
        return C2/N/z**2*sum(f[j]**2*(I(j,z,retarded)+I(j,-z)-2*I(j,0)) for j in range(N) if j not in (0,N//2))
    def D(z,retarded=False):return b-z*z-S(z,retarded)
    lower=min(d[j] for j in range(N) if j not in (0,N//2)); upper=max(d[j]+2*B for j in range(N) if j not in (0,N//2))
    assert K>0
    # Recoil stiffness check via independent eigenvalue derivative.
    h=m.mpf('1e-7'); fd=(solve(h,w)+solve(-h,w)-2*E)/h**2
    assert abs(fd-K)<m.mpf('1e-8')
    # Each isolated pole follows from divergence at the outer band edge and monotonicity in z^2.
    def bisect(fun,lo,hi):
        flo=fun(lo); fhi=fun(hi);assert flo*fhi<0,(flo,fhi)
        for _ in range(195):
            mid=(lo+hi)/2
            if fun(mid)*flo>0:lo=mid
            else:hi=mid
        return (lo+hi)/2
    eps=m.mpf('1e-60')
    zl=bisect(D,lower/2,lower-eps) if D(lower/2)>0 else bisect(D,lower*m.mpf('1e-6'),lower-eps)
    zu=bisect(lambda z:m.re(D(z)),upper+eps,upper+10)
    residue=lambda z: m.re(-2*z/m.diff(D,z))
    pl,pu=residue(zl),residue(zu)
    assert 0<pl<1 and 0<pu<1 and pl+pu<1
    # Second-sheet outgoing resonance near sqrt(b). Verify residual and sign.
    z0=m.sqrt(b); root=m.findroot(lambda z:D(z,True),(z0-m.j*m.mpf('1e-8'),z0-m.j*m.mpf('2e-8')),tol=m.mpf('1e-50'))
    assert m.im(root)<0 and abs(D(root,True))<m.mpf('1e-40')
    print('w',fmt(w),'binding',fmt(-E),'C2',fmt(C2),'bare stiffness',fmt(b),'static stiffness',fmt(K),'FD error',fmt(abs(fd-K)))
    print('band',fmt(lower),fmt(upper),'isolated lower detuning',fmt(lower-zl),'residue',fmt(pl),'upper detuning',fmt(zu-upper),'residue',fmt(pu),'continuum weight',fmt(1-pl-pu))
    print('resonance',fmt(m.re(root)),'decay rate',fmt(-m.im(root)),'periods per e-fold',fmt(m.re(root)/(-m.im(root)*2*m.pi)))
    barrier=solve(m.pi/N,w)-E
    print('phase barrier',fmt(barrier),'critical adiabatic rotor momentum',fmt(m.sqrt(2*barrier)))
    for frac in ['0','.25','.5','.75','1']:
        a=m.mpf(frac)*m.pi/N
        ea=solve(a,w);print('phase fraction',frac,'potential above min',fmt(ea-E))
    # Ground-band adiabatic energy conservation gives sufficient confinement
    # (and exact total Hamiltonian lower bound at each a); compare initial conditions.
    for a0,p0 in [(0,'0.1'),(0,'0.4'),(m.pi/(2*N),'0.1'),(m.pi/(2*N),'0.4'),(theta,'0')]:
        a0=m.mpf(a0); p0=m.mpf(p0); excess=solve(a0,w)-E+p0*p0/2
        print('initial a',fmt(a0),'p',fmt(p0),'excess',fmt(excess),'cannot cross half flux',excess<barrier)
    print()
print('A=B',fmt(A),'primitive phase',fmt(theta),'N',N)
for w in ws:calc(w)
print('PASS all assertions')
