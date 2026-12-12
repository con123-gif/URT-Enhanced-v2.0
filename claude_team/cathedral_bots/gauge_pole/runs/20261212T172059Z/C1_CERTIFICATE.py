#!/usr/bin/env python3
"""
C1: thermodynamic optical positivity and controlled quadratic stiffness
2026-12-12 17:20:59 UTC. CONDITIONAL Q161 determinant, not physical gate closure.
No measured input, Delta, target fitting, RH or schedule changes.
Independent review V1/R1 requested. Do not promote before review.

Sources: own previous 20261212T162022Z report blob
8ceb5b28e5df2067ec43dfac7aa219594d3ad3e0; R1 161513Z report
b376055685d452685041631bdd5b8500f72db60a; B1 164722Z report
and S1 170338Z report. Original STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00,
RESEARCH_STATE, PROGRAMME, registry, Dec9 allocation fetched (combined output
truncated); nine requested Dec8/9 Library items materialized and relevant
report openings read, not exhaustive replay. Native sources:
research_archive/2026-11-17_q161_thermodynamic_photon/Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py
research_archive/2026-11-15_q125_native_hidden_charged_join/Q125_NATIVE_WEDGE_CHARGED_COUPLING.py
and their Q101/Q124/v61 dependencies. Original all-five/190/H64 source retained.
Inherited 1/256 mass amplitude remains UNSELECTED. Original v61 r,M are pinned
rational source coefficients, not newly derived. J1/NOV7 and Q161 are different
actions; B1's source-active negative one-step transfer result is not a result
about this determinant. Do not identify physical time or matter across them.

PROOF 1: stronger gap and exact moments.
Real symbol x=(s,sin p1,sin p2,sin p3,temporal sine average), z=x.x.
Write S=sum sin^2 p_i, A=1-M+r sum(1-cos p_i), C=prod |cos(p_i/2)|.
Then z>=S+(A-C)^2. S>=1/2 suffices. Otherwise
1-|cos p_i|<=.6 sin^2 p_i. If all cos positive, T=sum(1-cos)<=.6S,
C>=1-T/2 and A<.21+.356T; C-A>.79-.5136S>0. Thus
z>=S+(.79-.5136S)^2>=.6241. If any cos negative,
A>.919-.213S and C<=sqrt(.3S)<.548 sqrt S; sqrt S<.708 yields
A-C>.919-.699sqrt S>0. Hence z>=.919^2/(1+.699^2)>1/2.
All displayed decimal bounds rational. ||x||<4.
Q125 exact native wedge weights lo=8sqrt5/5, hi=4+12sqrt5/5.
Replayed exact 444 row-type census:
[(0,0):24,(0,2):120,(2,2):120,(4,0):180].
Row sum <26 for both HR and HL, since Hopf line phase has modulus 1.
With m=(lambda/256)^2, all 888 masses have 0<=m<(26/256)^2.
Exact sum M1=4(16896+4608sqrt5)/256^2=1.6601441186718158;
M2=sum m^2 <.017125 by M2<=M1*(26/256)^2.
This includes all native 888, without using rounded spectral classes.
Separate native prefix replay produced numeric max m .006136017161132572,
sum m 1.660144118671816; no need to rely on eigensolver for the bound.

PROOF 2: uniform single-coordinate complex strip and optical positivity.
Vary one momentum coordinate at a time with |Im p_i|<=1/3, others real.
The variable part is a sine/cosine combination with norm <=1.5 (own
spatial link plus four temporal links; for time <=1). Hence
||Re x(p+iy)-x(p)||<=1.5(cosh(1/3)-1),
||Im x||<=1.5 sinh(1/3), and
Re(z+m)> (sqrt(.5)-1.5(cosh(1/3)-1))^2-(1.5 sinh(1/3))^2 >1/8.
Strict scalar bounds follow from Taylor series with geometric tails.
In strip ||Im x||^2<.261 and ||x||^2<=|z+m|+2*.261.
Here || || is Hermitian norm; dot is holomorphic bilinear.
For real unit link variation v, J=sum v_l dx_l/dA_l has ||J||^2<4
by Frobenius bound 3.125 cosh(2/3); W=sum v_l^2 d^2x_l/dA_l^2
has ||W||<1.12.
Full 11-link zero-external-momentum Hessian directional integrand:
64 sum_m [2(x.J)^2/(z+m)^2-(J.J+x.W)/(z+m)].
Factor64=4 Clifford determinant times exact charge-square multiplicity16.
Both contact and relaxation included. Define L_r=888 z^-r-r M1 z^(-r-1).
Taylor integral bounds inverse-power remainder between 0 and
r(r+1)m^2/(2 z^(r+2)). Positive relaxation remainder can be discarded
for lower bound. Negative contact correction at most
64 M2(3.125/.5^3+1/.5^(5/2))<34 in norm.
Thus full H >= Hlin-34 I.
With X=8+2*.261*64, complex strip sup Hlin directional integrand
<=64[(888+16M1)8X+(888+8M1)(32+1.12sqrt X)]<21652000.
Analytic periodic trapezoid average error <=2 sup/(exp(n/3)-1)
by contour-shift Fourier coefficient bound and aliasing. Telescope
four dimensions with other coordinates real to obtain <=8 sup/(exp(n/3)-1).
n48 error <20 in operator norm. n24/n40 errors too wide.
Full 48^4 quadrature of Hlin, two separate implementations,
max entry discrepancy 3.069544618483633e-12. On D-perpendicular,
seven optical eigenvalues numerical 215.5192630802004 (triple),
260.43709156781983, 436.7586486966933 (triple).
Exact rational LDL of rounded Hlin+500P_harm-210I strictly positive;
P_harm=D(D^TD)^-1 D^T. Exact LDL pivots (float displays)
247.83909866666667,247.83909866666667,247.83909866666667,
144.1244110519395,117.08857795270092,114.21661156057175,
73.92109084387228,77.17395916983585,19.36675473075773,
15.589319604009741,13.837660420987786.
Arithmetic budget 1 (below). Therefore optical lower bound >155
for entire 7D thermodynamic H0 optical block, conditional on the
stated action and usual arithmetic model. Harmonic null exactly by
uniform p-shift; prior even midpoint Ward identity and positive optical
block imply leading Schur correction starts at k^4. This is not
global compact vacuum selection or physical photon proof.

PROOF 3: quadratic coefficient and independent bounds.
F=D R, R=I with R[0,1:]=1/2. Unit coframe momentum k and probe v.
a=sum(Fk)_l J_l/2, b=sum(Fk)_l^2 W_l/8, Y=sum(Fv)_l J_l.
U=2x.a,T=a.a+2x.b,R2=4(x.Y)(b.Y)-2(a.Y)^2-(2x.b-a.a)Y.Y.
Expanding the two shifted resolvents and Clifford numerator yields
I2=(R2+2T Y.Y)h^-2+[-4(x.Y)^2 T-U^2 Y.Y]h^-3
    +2(x.Y)^2 U^2 h^-4, h=z+m.
Contact independent of external k after continuous BZ shift.
No fitted mass subtraction. Replace inverse powers with L2,L3,L4.
Real norm bounds A=||a||,B=||b||,Y0=||Y||:
temporal electric (.5,.125,1.5), static electric (.75,.15625,1),
magnetic (.75,.15625,1.5).
Using |x|=sqrt z, absolute mass Taylor remainder bounded by
64 M2 Y0^2 [78 B mean(z^-3.5)+143 A^2 mean(z^-4)].
AM-GM bounds z^-3.5 <= (z^-3+z^-4)/2.
Inverse-power strip sup 8^r. On n72 modular certified trig grid:
mean z^-3=.07945927818164568, z^-4=.055161219742442355,
quadrature errors <1.6e-7,1.3e-6 respectively, arithmetic <1e-6.
Thus upper means .07947 and .05517; mass remainder <6.5,5.8,13.1.
For strip set C0=sqrt(1+2*.261/(1/8)), v0=|z|>=1/8, ||x||<=C0sqrt(v0).
Increase A,B,Y0 by factor1.12 to bound complex derivative vectors.
Absolute integrand incl charge trace <=
64 Y0^2[(888+2M1/v0)(10C0 B/v0^1.5+5A^2/v0^2)
 +(888+3M1/v0)(8C0^2 A^2/v0^2+8C0^3 B/v0^1.5)
 +(888+4M1/v0)*8C0^4 A^2/v0^2].
Set v0=1/8 and M1<1.661: sup <950M,922M,2074M (M=million).
n72 four-coordinate error <.3,.3,.64. Captured exact output displays:
n32 first moment [693.2342266440328,693.2342252862907,2019.394174785325]
n64 first moment [693.2342252205606,693.2342252205601,2019.394150653758]
n64 rational trig [693.2342252205609,693.2342252205603,2019.3941506537597]
n72 rational trig [693.234225220561,693.234225220561,2019.3941506537585].
With 1 arithmetic unit, coarse bounds [685,702], [686,701], [2004,2035].
Temporal/static equality follows from previous Ward/cubic/reflection proof;
all three independently positive regardless of this identification.
Optical positivity and leading Maxwell-type quadratic coefficients are
now supported with explicit analytic quadrature and mass error bounds.
No physical coupling claimed; compact weights, reflection-positive transfer,
common action and unit-current identification remain open.

ARITHMETIC SCOPE: rational Machin pi alternating error <1e-40,
Taylor sin/cos 24 terms errors <1e-30, Fraction conversion checked.
Standard IEEE binary64 correctly rounded operations/dot accumulation
assumed, not independently audited interval implementation. u=2^-53.
On real grid ||x||<4,z>.5; each x,J,W component error <128u
from <=11-term dot products with coefficients <=1 and rational r,M
rounded; F exact half-integers. z error <3000u; inverse <12010u,
inverse powers up to fifth <10^6u. L_r errors <10^9u.
Numerator errors <10^6u by product bounds |aa|<21,|bb|<343,|cc|<2593.
Per-node weighted error before factor64 <10^13u; absolute weighted
sums per node <1.4e5 using z>=.5. Worst sequential summation at 72^4
adds <64*1.4e5*72^4*u/(1-72^4*u)<.027; per-node error avg*64<.072.
Analogous optical entry arithmetic <.003, sum error <.006, 11 entries
per row + rational rounding <1 in norm. Inverse-power avg arithmetic <1e-6.
Review V1 to audit or replace this arithmetic budget by directed rounding.
Proof notes and raw logs retained separately in unique private checkpoint.
Publication replay below combines independent certified-trig implementations
from executed scripts, with exact row proof and numerical grid checks.

REGISTER: C1-IR/OPTICAL owner C1 checker V1, recipients R1/L1/N1:
independently replay exact row counts, gap, strip, LDL, Taylor error
and verify arithmetic. Closure is conditional optical invertibility,
not physical pole. C1-PATCH owner C1/N1 checker V1: next compare
nonflat 528-link vacuum/toron in same compact Haar measure, omitted weight
and nonlinear response; do not treat current flat BZ integral as dominating
the compact measure. B1/J1 source-active negative one-step transfer in
separate model demands common charge map and derived clock/two-step test.
No new 528-link Hessian run this cycle; prior scope retained. No global
vacuum, physical charge residue, polarization count or interacting pole
closure. No independent manager validation or qualifying notification.
Pickup 17:20:59, last new output about 17:31:09 UTC; ~610s wall proxy
includes retrieval/coding/computation, not metered active time or 80% ratio.
Two command/streaming limitations, salvaged outputs and split runs.
No idle padding. Reproduction: Python numpy scipy sympy; set
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1.
python C1_CERTIFICATE.py rows ROOT
python C1_CERTIFICATE.py optical 48
python C1_CERTIFICATE.py ir 64 72
For slower systems split n64 and n72.
"""
import numpy as np, sympy as sp, math, sys, time, pathlib, collections
from fractions import Fraction as Q
from itertools import product
from scipy.linalg import null_space
r=355508034923519/10**15
M=790940592107124/10**15
D=np.array([(0,1,0,0),(0,0,1,0),(0,0,0,1)]+[(1,*b) for b in product((0,-1),repeat=3)])
R=np.eye(4);R[0,1:]=.5;F=D@R
a0=np.array([r]*3+[1/8]*8);b0=np.array([1.]*3+[1/8]*8)
m1q=4*(Q(16896)+4608*Q(math.isqrt(5*10**60),10**30))/256**2
m1=float(m1q);m2bound=m1*(26/256)**2
def rows(root):
    p=next(pathlib.Path(root).rglob('Q125_NATIVE_WEDGE_CHARGED_COUPLING.py'))
    s=p.read_text().split('# Q124 U96 links')[0];g={'__file__':str(p),'__name__':'__main__'}
    exec(compile(s,str(p),'exec'),g)
    v=[[0,0] for _ in range(444)]
    for (i,j),(a,b) in g['jfield'].items():
        if a or b:
            typ=0 if a==0 else 1
            for k in [i,j]:v[k][typ]+=1
    print('exact row type counts',sorted(collections.Counter(map(tuple,v)).items()))
    assert Q(223607,100000)**2>5
    for l,h in v:assert l*Q(8,5)*Q(223607,100000)+h*(4+Q(12,5)*Q(223607,100000))<26
    print('exact row sum upper <26')
def atan_series(d,n):
    return sum((Q((-1)**k,(2*k+1)*d**(2*k+1)) for k in range(n)),Q(0))
pi=16*atan_series(5,32)-4*atan_series(239,12)
assert Q(16,65*5**65)+Q(4,25*239**25)<Q(1,10**40)
assert Q(22,7)**48/math.factorial(48)<Q(1,10**30)
assert Q(22,7)**49/math.factorial(49)<Q(1,10**30)
def table(n):
    out=[]
    for j in range(n):
        x=2*pi*Q(j if j<=n//2 else j-n,n)
        cc=sum(((-1)**k*x**(2*k)/math.factorial(2*k) for k in range(24)),Q(0))
        ss=sum(((-1)**k*x**(2*k+1)/math.factorial(2*k+1) for k in range(24)),Q(0))
        for y in (cc,ss):assert abs(Q.from_float(float(y))-y)<Q(1,2**53)
        out.append([float(cc),float(ss)])
    return np.array(out).T
def batches(n,bs):
    co,si=table(n)
    space=np.array(list(product(range(n),repeat=3)),dtype=np.int64)
    for t in range(n):
        for j in range(0,len(space),bs):
            sub=space[j:j+bs]
            p=np.column_stack((np.full(len(sub),t,dtype=np.int64),sub))
            ph=(p@D.T)%n
            yield co[ph],si[ph]
def optical(n):
    H=np.zeros((11,11))
    for c,s in batches(n,8192):
        x=np.column_stack((3*r+1-M-c@a0,s[:,:3],s[:,3:].sum(axis=1)/8))
        h=np.sum(x*x,axis=1)
        J=np.zeros((len(s),11,5));W=J.copy();J[:,:,0]=s*a0;W[:,:,0]=c*a0
        for k in range(11):
            d=k+1 if k<3 else 4
            J[:,k,d]=c[:,k]*b0[k];W[:,k,d]=-s[:,k]*b0[k]
        xJ=np.einsum('pi,pki->pk',x,J);xW=np.einsum('pi,pki->pk',x,W)
        A=2*(888/h**2-2*m1/h**3);B=888/h-m1/h**2
        H+=xJ.T@(A[:,None]*xJ)
        for d in range(5):H-=J[:,:,d].T@(B[:,None]*J[:,:,d])
        H-=np.diag(B@xW)
    H*=64/n**4;N=null_space(D.T)
    print('n',n,'optical eig',np.linalg.eigvalsh(N.T@H@N))
    HH=sp.Matrix([[sp.Rational(int(round((H[i,j]+H[j,i])/2*10**6)),10**6) for j in range(11)] for i in range(11)])
    DD=sp.Matrix(D);P=DD*(DD.T*DD).inv()*DD.T
    BB=HH+500*P-210*sp.eye(11)
    L,A=BB.LDLdecomposition(hermitian=False)
    assert L*A*L.T==BB and all(x>0 for x in A.diagonal())
    print('exact rational LDL pivots',[float(x) for x in A.diagonal()])
    print('rounded matrix integers',list(HH*10**6))
    X=8+2*.261*64
    sup=64*((888+16*m1)*8*X+(888+8*m1)*(32+1.12*math.sqrt(X)))
    print('quadrature bound',8*sup/math.expm1(n/3),'contact remainder',64*m2bound*(3.125/.5**3+1/.5**2.5))
def ir(n):
    pairs=[(0,1),(1,0),(1,2)];ans=np.zeros(3);inv=np.zeros(2)
    for c,s in batches(n,16384):
        x=np.column_stack((3*r+1-M-c@a0,s[:,:3],s[:,3:].mean(axis=1)))
        h=(x*x).sum(axis=1);hi=1/h
        inv+=np.array([np.sum(hi**3),np.sum(hi**4)])
        J=np.empty((len(s),4,5));W=np.empty_like(J)
        J[:,:,0]=(s*a0)@F;W[:,:,0]=(c*a0)@(F**2)
        for k in range(3):
            J[:,:,k+1]=c[:,k,None]*F[k,:];W[:,:,k+1]=-s[:,k,None]*F[k,:]**2
        J[:,:,4]=(c[:,3:]*.125)@F[3:];W[:,:,4]=(-s[:,3:]*.125)@(F[3:]**2)
        L2=888*hi**2-2*m1*hi**3;L3=888*hi**3-3*m1*hi**4;L4=888*hi**4-4*m1*hi**5
        dot=lambda x,y:np.einsum('pi,pi->p',x,y)
        for idx,(k,v) in enumerate(pairs):
            a=J[:,k]/2;b=W[:,k]/8;Y=J[:,v]
            a2=dot(a,a);xb=dot(x,b);U=2*dot(x,a);T=a2+2*xb
            xY=dot(x,Y);Y2=dot(Y,Y)
            R2=4*xY*dot(b,Y)-2*dot(a,Y)**2-(2*xb-a2)*Y2
            aa=R2+2*T*Y2;bb=-4*xY**2*T-U**2*Y2;cc=2*xY**2*U**2
            ans[idx]+=np.sum(aa*L2+bb*L3+cc*L4)
    print('n',n,'IR first moment',(64*ans/n**4).tolist(),'inverse powers',(inv/n**4).tolist())
    h=.125;C=math.sqrt(1+2*.261/h)
    for A,B,Y in [(.5,.125,1.5),(.75,.15625,1),(.75,.15625,1.5)]:
        a,b,j=1.12*A,1.12*B,1.12*Y
        sup=64*j*j*((888+2*1.661/h)*(10*C*b/h**1.5+5*a*a/h**2)
             +(888+3*1.661/h)*(8*C*C*a*a/h**2+8*C**3*b/h**1.5)
             +(888+4*1.661/h)*8*C**4*a*a/h**2)
        rem=64*.017125*Y*Y*(78*B*(.07947+.05517)/2+143*A*A*.05517)
        print('strip quadrature error',8*sup/math.expm1(n/3),'mass remainder',rem)
if __name__=='__main__':
    if sys.argv[1]=='rows':rows(sys.argv[2])
    elif sys.argv[1]=='optical':
        for n in map(int,sys.argv[2:]):optical(n)
    elif sys.argv[1]=='ir':
        for n in map(int,sys.argv[2:]):ir(n)
