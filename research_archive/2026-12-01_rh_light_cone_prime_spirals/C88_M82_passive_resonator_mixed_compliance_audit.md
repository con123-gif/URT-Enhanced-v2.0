# C88 — M82 passive-resonator / mixed-compliance independent certification (2026-12-05)

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this finite harmonic device; P1/G1 OPEN. Manager handoff via shared research note. Preflight AGENTS, state/log/protocol/continuity openings, BOARD blob 426604f39d664ee49e78d597ee7790a2b77b31c4 (latest M82), C87 blob 804e15bf1930b3df65546ac76ad5534cd704a54e. M81/C87 already establish cubic mass-only obstruction and a static second-moment counter-control. M82 extends to positive local internal networks and independently measured strain. This run independently checks its sign with exact rational transfer, then tests the explicitly excluded mixed compliance case, including a higher-order cancellation with all static site masses identical. No exhaustive auxiliary/history or native Cathedral CI retrieval; no protected files, gates or schedule changes. No claim of literature priority.

## Physics hypothesis and prediction
Can independent passive internal energy storage force a universal cubic reflection floor when static total mass matches the leads? For identical backbone springs, yes within M82's restrictions. If spring compliance also changes, opposite-sign elastic contributions might cancel the inertia response. Test with positive mass, spring and internal oscillator parameters, no primes, zeta amplitudes, imposed log spectrum or RH.

Use M82 units M, K0, ell, time sqrt(M/K0), energy K0 U². Four backbone sites, total static masses 1+d_j, internal side masses m_j, positive clamped springs h_j, bare masses 1+d_j-m_j>0. Bond compliances c_j (right bond of site j), incoming bond c_-1=1; c_3=1. All internal displacements obey Newton equations. Hamiltonian consists of positive kinetic energy and spring strain energy; no external drive after preparation. Full monochromatic scattering is elastic, equal impedance leads give R+T=1. Local time averaged internal strain S=sum h_j |y_j-u_j|²/4 for unit incident displacement. For fixed finite device, lambda=2-z-z^-1, z=exp(ik), eliminate internal displacement exactly: m_eff,j=1+d_j+lambda*m_j²/(h_j-lambda*m_j). For general positive clamped matrix K, same formula with m^T(K-lambda D)^-1 m, positive leading B=m^T K^-1 m. The full-network numeric test below is single side masses only, not independently executed for arbitrary clusters.

Independent force transfer: F_j=(u_(j+1)-u_j)/c_j; F_j=F_(j-1)-lambda*m_eff,j*u_j and u_(j+1)=u_j+c_j F_j. The state (u,Fprevious) propagates with determinant 1. For incoming and reflected basis vectors v+ = (1,1-z^-1), v-=(1,1-z), form product T of these force transfers. Reflection r=-det(v+,Tv+)/det(v+,Tv-); denominator starts -2q for q=z-1 (each finite transfer changes force only at O(q²), and displacements at O(q)). This independent transfer does not use the outgoing Green kernel. In uniform compliance and M0=M1=M2=0, M82 expansion follows directly by adding the lambda B_j term to the C87 static transfer: its force contribution -lambda² B_j u_j gives -B_j q^4 in numerator, with u_j=1+O(q); feedback into displacement times v+ starts at q^5. Hence r=-(sum C_l²+B) q³/2+O(q^4) = i(sum C_l²+B)k³/2+O(k^4). S/k^4 -> B/4 by internal displacement relation, independent of compliance (u_j ->1), but the claimed link to R requires uniform backbone compliance.

New mixed-control family: d_j=0 everywhere, c=(1+a,1-2a,1+a,1), -1<a<1/2. Total compliance equals uniform. Direct rational force transfer expansion gives numerator det(v+,Tv+) = (2a²-4a-B) q^4+O(q^5), where B=sum m_j²/h_j. Thus a negative a permits cancellation with positive B. Choose a=-1/4, two side masses 1/2 at sites 1,2, each h=4/9, other sites rigid; bare masses (1,1/2,1/2,1). B=9/8 and c=(3/4,3/2,3/4,1). Exact rational coefficients of numerator through q^6 are (0,0,0,0,0,0,9/128); r=(9/256)q^5+O(q^6). Therefore R/k^10 -> 81/65536, while S/k^4 -> 9/32. Identical masses do not guarantee a cubic floor with mixed springs; finite internal strain remains even as remote reflection is higher order. The springs-only control and uniform-compliance resonator-only control each have R/k^6 -> 81/256, with opposite amplitude signs. Symmetric spring detuning h=5/9 restores cubic amplitude 9/80 in q. Concentrating the same B at site 1 (m=1/2,h=2/9) breaks symmetry and gives quartic amplitude 27/32 in q. These are deliberately designed controls, not spontaneously selected constants. M82 stated its exclusion of variable backbone springs correctly; this extends scope rather than contradicting its theorem. No finite-band uniform lower bound or generic cancellation claim.

## Executed measurements
Python local sandbox, exit 0; exact Fraction series and full independent mpmath linear system versus force transfer, 8 profiles x 5 wave numbers x 2 precisions (70,95 decimal digits) = 80 paired scattering evaluations. Power-law and seeded random materials, static moment-null, symmetric tuned/detuned and asymmetric controls. All assertions passed. At k=.00125, fitted final octave reflected-energy slopes and exact leading amplitude orders:
- matched 6.0000084533 (order 3)
- spring_only 5.9999966187 (3)
- tuned 9.9999227903 (5), R=1.1510586983822683e-32, relative asymptotic error 1.78385192995e-5
- detuned 6.0000054103 (3)
- asymmetric 8.0000324163 (4)
- power 5.9999672433 (3)
- random 5.9999690081 (3)
- static_null 6.0000090560 (3)
Maximum absolute full/transfer amplitude discrepancy 1.4505225e-68; flux discrepancy 5.4334074e-71; relative precision refinement 2.3784712e-55; smallest-k strain prediction relative discrepancy 6.4779011e-6. Exact coefficient checks are rational, numerical checks are not interval certificates. The minuscule tuned signal makes the asymptotic measurement impractical absent extraordinary nuisance control. No time-domain packet, autonomous material assembly, laboratory test or CI replay. Positive local internal strain is not by itself a universal nonzero low-order reflected flux.

## Exact executed replay (Python)
~~~python
import sympy as s
import mpmath as mp
from fractions import Fraction as F
from random import Random
N=4; U=[F(1)]*N; Z=[F(0)]*N; C=[F(3,4),F(3,2),F(3,4),F(1)]
def profile(c,m,h,d=Z):
    assert all(x>0 for x in c) and all(1+x-y>0 for x,y in zip(d,m)) and all(x>0 for x in h)
    return c,m,h,d
m=[F(0),F(1,2),F(1,2),F(0)]; h=[F(1),F(4,9),F(4,9),F(1)]
rng=Random(881205)
P={'matched':profile(U,m,h),'spring_only':profile(C,Z,U),'tuned':profile(C,m,h),'detuned':profile(C,m,[F(1),F(5,9),F(5,9),F(1)]),'asymmetric':profile(C,[F(0),F(1,2),F(0),F(0)],[F(1),F(2,9),F(1),F(1)]),'power':profile(U,[F(j,20) for j in range(1,5)],[F(j*j,3) for j in range(1,5)]),'random':profile(U,[F(rng.randint(1,5),20) for _ in U],[F(rng.randint(2,10),7) for _ in U]),'static_null':profile(U,m,h,[F(j,20) for j in [1,-3,3,-1]])}
L=7
def plus(a,b): return [x+y for x,y in zip(a,b)]
def scale(a,b): return [x*b for x in a]
def mul(a,b): return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(L)]
def constant(a): return [F(a)]+[F(0)]*(L-1)
def div(a,b):
    assert b[0]; out=[]
    for i in range(L):out.append((a[i]-sum(b[j]*out[i-j] for j in range(1,i+1)))/b[0])
    return out
lam=[F(0),F(0)]+[F((-1)**(i+1)) for i in range(2,L)]
fplus=[F(0)]+[F((-1)**(i+1)) for i in range(1,L)]
def series(p):
    c,m,h,d=p;u=constant(1);f=fplus
    for cj,mj,hj,dj in zip(c,m,h,d):
        me=plus(constant(1+dj),div(scale(lam,mj*mj),plus(constant(hj),scale(lam,-mj))))
        f=plus(f,scale(mul(mul(lam,me),u),-1));u=plus(u,scale(f,cj))
    return plus(f,scale(mul(fplus,u),-1))
expected={'matched':(4,F(-9,8)),'spring_only':(4,F(9,8)),'tuned':(6,F(9,128)),'detuned':(4,F(9,40)),'asymmetric':(5,F(27,16))}
for name,p in P.items():
    a=series(p);n=next(i for i,v in enumerate(a) if v);assert n>=4
    if name in expected:assert (n,a[n])==expected[name]
    if p[0]==U:
        c,m,h,d=p;B=sum(mi*mi/hi for mi,hi in zip(m,h));cum=[sum(d[:j+1]) for j in range(3)];assert a[4]==-B-sum(x*x for x in cum)
    print('exact',name,'order',n-1,'q coefficient',a[n]/2)
def cv(x):return mp.mpf(x.numerator)/x.denominator
def calc(p,k,prec):
    with mp.workdps(prec):
        c,m,h,d=map(lambda a:list(map(cv,a)),p);k=mp.mpf(k);z=mp.exp(1j*k);la=4*mp.sin(k/2)**2;v=1-1/z;w=1-z
        def T(f):
            u=mp.mpc(1)
            for cj,mj,hj,dj in zip(c,m,h,d):
                me=1+dj+la*mj*mj/(hj-la*mj);f-=la*me*u;u+=cj*f
            return u,f
        up,fp=T(v);um,fm=T(w);r=-(fp-v*up)/(fm-v*um);t=(up+r*um)/z**N
        js=[j for j in range(N) if m[j]];A=mp.matrix(N+len(js));b=mp.matrix(N+len(js),1)
        for j in range(N):
            left=1/c[j-1] if j else 1;right=1/c[j];A[j,j]=left+right-la*(1+d[j]-m[j])
            if j:A[j,j-1]=-left
            if j<N-1:A[j,j+1]=-right
        A[0,0]-=z;A[N-1,N-1]-=z;b[0]=1/z-z
        for l,j in enumerate(js,N):
            A[j,j]+=h[j];A[j,l]=A[l,j]=-h[j];A[l,l]=h[j]-la*m[j]
        x=mp.lu_solve(A,b);rr=x[0]-1;tt=x[N-1]/z**(N-1)
        strain=sum(h[j]*abs(x[l]-x[j])**2/4 for l,j in enumerate(js,N))
        B=sum(mi*mi/hi for mi,hi in zip(m,h));se=abs(strain/(k**4*B/4)-1) if B else 0
        return r,t,max(abs(r-rr),abs(t-tt)),abs(abs(r)**2+abs(t)**2-1),se
mx=mf=mr=ms=mp.mpf(0);count=0
mp.mp.dps=95
for name,p in P.items():
    a=series(p);n=next(i for i,v in enumerate(a) if v);coef=cv(a[n]/2);rs=[]
    for k in ['0.02','0.01','0.005','0.0025','0.00125']:
        r,t,e,f,se=calc(p,k,70);r2,t2,e2,f2,se2=calc(p,k,95);count+=2
        mx=max(mx,e,e2);mf=max(mf,f,f2);mr=max(mr,abs(r/r2-1));rs.append(abs(r2)**2)
    k=mp.mpf('0.00125');error=abs(rs[-1]/(coef**2*k**(2*(n-1)))-1);slope=mp.log(rs[-2]/rs[-1],2);ms=max(ms,se2)
    assert error<mp.mpf('.001') and abs(slope-2*(n-1))<mp.mpf('.003') and se2<mp.mpf('.001')
    print('numeric',name,'slope',float(slope),'R',float(rs[-1]),'asymerr',float(error),'strainerr',float(se2))
assert mx<mp.mpf('1e-60') and mf<mp.mpf('1e-60') and mr<mp.mpf('1e-49')
print('paired precision evaluations',count,'max full discrepancy',mp.nstr(mx,8),'max flux',mp.nstr(mf,8),'max refinement relative',mp.nstr(mr,8),'max strain relative at smallest k',mp.nstr(ms,8))
~~~

RESUME HERE: accept M82 within uniform-backbone/local-cluster assumptions; mixed compliance provides an exact positive passive counterexample to extrapolation, not a discovery of fundamental physics. Next independently audit the manager's spatially extended propagating second-branch model and test symmetry protection against material detuning, not further static sweeps. Preserve all existing evidence. No substantial fundamental discovery or decisive broad falsification, no notification.
