r"""URT mass audit | one-file reproduction and test of iteration

Run with Python 3.11+ (do not use -O)
  python3 URT_mass_audit.py --core     standard library only
  python3 URT_mass_audit.py            full D4 checks with NumPy and SymPy

The full run writes comparison.csv and backgrounds.csv in a new temporary
directory, printed at the end. No network, extra data files or repository
checkout are required. The complete text of the original derivation is
included at the bottom of this file. The model used for the energy test is
a conditional extension. The 4,851 cases check the implementation of a
mathematical identity. They are not independent evidence for the mass law.

New check 1. Iterating the actual rule
-------------------------------------
For interior shares with x_i+x_(i-1)*x_(i+1)=1, direct substitution gives
(a,b,(1-b)/a,(a+b-1)/(ab),(1-a)/b,a,b). Hence the two-share step map
to the fifth power is the identity, as is its derivative. Repeating the
step cannot multiply a linear perturbation by phi^(-1) each cycle.

New check 2. Can the paired histories themselves be used as the next loop?
-------------------------------------------------------------------------
Let y_i = k*x_i*x_(i+1) with ANY single positive k, even chosen separately
for each history. If y obeys the same URT equation then, for every pair
x=x_i, w=x_(i+1), the residual is

  R = k*x*w + k^2*(1-x)*(1-w) - 1 = 0.

This follows since x_(i-1)*x_(i+1)=1-x_i and x_i*x_(i+2)=1-x_(i+1).
Set v_i=(1+k)*x_i-k. Then
  k*v_i*v_(i+1) = 1+k-k^2 + (1+k)*R.

If 1+k-k^2 is nonzero, every v is nonzero and equality of successive
products forces v_i=v_(i+2). On a five-cycle this makes all shares equal.
The only positive equal solution is r=1/phi. Its paired loop would also
have to be r, requiring k=phi, contradicting the nonzero case.
Otherwise k=phi and every neighbouring pair contains a share equal to r.
On an odd cycle two such shares must be adjacent. Two successive r's
force the entire history to be r. Thus the sole successful rescaled pairing
is the fixed point mapping to itself. This excludes direct successive
product feedback with a common rescaling. More general maps are not covered.

New check 3. What actually shrinks
----------------------------------
If a surviving amount keeps being multiplied by the successive shares
without reinjection, it is multiplied by P=product(x_i) each cycle.
URT gives product(1-x_i)=P^2. With g=P^(1/5) and average share xbar,
AM-GM gives g <= xbar and g^2 <= 1-xbar. Hence g+g^2 <= 1 and
P <= phi^(-5), with equality only for equal shares. Repeating n times
gives P^n, a smaller amount. Its per-step exponential decay rate
-log(P)/5 >= log(phi) stays fixed for a given loop. These are dimensionless
shares and rates, with no conversion to physical energy assumed.
"""
import sys
import math
import tempfile
from fractions import Fraction as Q


def core():
    # Exact rational trajectories and their two log-derivative columns.
    count = 0
    for i in range(1, 100):
        for j in range(101-i, 100):
            a,b = Q(i,100),Q(j,100)
            X = [a,b]
            L = [(Q(1),Q(0)),(Q(0),Q(1))]
            for step in range(5):
                z = X[-1]
                X.append((1-z)/X[-2])
                L.append(tuple(-s-z*t/(1-z) for s,t in zip(L[-2],L[-1])))
            assert X[-2:]==X[:2] and L[-2:]==L[:2]
            X,L = X[:5],L[:5]
            P = math.prod(X)
            assert P**2==math.prod(1-x for x in X)
            # (1/phi)^5 is the positive root of z^2+11*z-1=0.
            assert P*P+11*P<=1
            Y = [X[n]*X[(n+1)%5] for n in range(5)]
            assert all(Y[n]+Y[n-1]*Y[(n+1)%5]<1 for n in range(5))
            for col in (0,1):
                for other in (0,1):
                    # Compare full bilinear forms, including their cross terms.
                    pooled = sum((L[n][col]+L[n-1][col])*(L[n][other]+L[n-1][other]) for n in range(5))
                    separate = sum((2-z/(1-z))*v[col]*v[other] for z,v in zip(X,L))
                    assert pooled == separate
            count+=1
    assert count==4851
    p=(1+math.sqrt(5))/2
    print("Exact rational tests for",count,"loops including return map and derivative")
    print("Maximum surviving fraction per five steps",p**-5)
    print("Minimum per-step negative log survival",math.log(p))
    print("Constant reweighting of both rest and curl leaves the pole unchanged.")
    print("No mass ladder follows from iteration of the interior URT map.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without Python -O to enable the checks")
    if sys.argv[1:]==["--core"]:
        core()
        sys.exit(0)
    if len(sys.argv)>1:
        raise SystemExit("Use --core or no arguments")

# D4 triangle operator from the previous archive, originally tri.py
import numpy as np,itertools as it
E=np.eye(4,dtype=int)
dirs=np.array([E[i]+s*E[j] for i,j in it.combinations(range(4),2) for s in (-1,1)])
index={tuple(s*u):(k,s) for k,u in enumerate(dirs) for s in (-1,1)}
T=[]
O=(0,0,0,0)
for i,u in enumerate(dirs):
    for j in range(i+1,len(dirs)):
        v=dirs[j]; w=tuple(v-u)
        if w in index:
            k,s=index[w]
            T.append(((i,1,u),(k,s,u+v),(j,-1,v)))
assert len(T)==32
ids=np.array([[i for i,s,b in t] for t in T]);sign=np.array([[s for i,s,b in t] for t in T])
mid=np.array([[b for i,s,b in t] for t in T])/2
def curl(t):
    M=np.zeros((32,12),complex)
    M[np.arange(32)[:,None],ids]=sign*np.exp(1j*(mid@t))
    return M
def K(t):
    return 2*np.eye(12)+curl(-t).T@curl(t)
def grad(t):return 2j*np.sin(dirs@t/2)
# Site readout is an average of signed incident links. In the smooth
# limit it returns the vector whose bond projections were put on edges.
def obs(t):return dirs.T*np.cos(dirs@t/2)/(3*np.sqrt(2))
def G(t):
    v=obs(t)
    return v@np.linalg.solve(K(t),v.T)

import csv

import numpy as np
import sympy as sp
from numpy.linalg import norm, eigvalsh
from pathlib import Path

HERE=None  # set at the start of a full run
phi=(1+math.sqrt(5))/2
r=phi-1
eye=np.eye(12)

def cycle(a,b):
    # Rows are d log(x_i) / d(log a,log b), for 0<a,b<1 and a+b>1.
    X=[a,b]
    T=[np.array([1.,0.]),np.array([0.,1.])]
    for i in range(3):
        x=X[-1]
        T.append(-T[-2]-x/(1-x)*T[-1])
        X.append((1-x)/X[-2])
    return np.array(X),np.array(T)

def tangent():
    P=sp.symbols('P')
    def reduce(M):
        return M.applyfunc(lambda f:sp.rem(sp.expand(f),P**2-P-1,P))
    S=sp.eye(5)[[1,2,3,4,0],:]
    T=sp.Matrix([[1,0],[0,1],[-1,-P],[P,P],[-P,-1]])
    assert reduce((P*sp.eye(5)+S+S.T)*T).is_zero_matrix
    assert (sp.ones(1,5)*T).is_zero_matrix
    for F,d in [(sp.eye(5)+S,2-P),(sp.eye(5)-S,2+P),(S+S.T,P+1),
                (sp.eye(5)+S+S**2,2-P)]:
        assert reduce((F.T*F-d*sp.eye(5))*T).is_zero_matrix
    z=sp.symbols('z')
    A=(sp.eye(5)+S).T*(sp.eye(5)+S)
    assert sp.expand(A.charpoly(z).as_expr()-(z-4)*(z**2-3*z+1)**2)==0
    X,L=cycle(r,r)
    assert np.allclose(X,r) and np.allclose(L,np.array(T.subs(P,phi)).astype(float))
    print('Exact tangent, products, differences, complementary routes and lower bound checked')
    return np.linalg.qr(L)[0]

def formulas():
    m,c,C=sp.symbols('m c C')
    x,y,u,v=(1+c)/2,(1+C)/2,(1-c)/2,(1-C)/2
    L=m+8
    a=m+4-16*(1+C)/L
    b=m+4-16*(1+c)/L
    det=a*b-16*u*v
    den=c*(m+16)+3*m+32
    A=(m**3+24*m**2+172*m+320-c*(12*m+128))/(4*den)
    B=4*m*den/L**2
    num=((x*y+u*v)*det/L+b*2*x*(1+4*y/L)**2+a*32*x*u*v/L**2-64*x*u*v/L*(1+4*y/L))/9
    W=(c+1)*(m+8)*(m+12)**4*(m**2+12*m+16*(1-c))/(144*m*den**3)
    assert sp.cancel(det-B*(A-C))==0
    assert sp.cancel(num.subs(C,A)/B-W)==0
    poly=sp.cancel(num/det-W/(A-C))
    assert sp.diff(poly,C,2)==0
    assert sp.cancel(A.subs(c,1)-1-m*(12+m)/16)==0
    assert sp.cancel(sp.diff(A,c).subs(c,1)+(m+8)**2/64)==0
    print('Exact pole, positive coefficient and dispersion derivative checked')
    return sp.lambdify((m,c,C),poly+W/(A-C),'numpy')

def pole(m,c):
    return (m**3+24*m**2+172*m+320-c*(12*m+128))/(4*(c*(m+16)+3*m+32))

def rest(m):
    a=pole(m,1.)
    return math.sqrt(2)*math.acosh(a),math.acosh(a)*(m+8)**2/64/math.sqrt(a*a-1)

def direct(T):
    predict=formulas()
    S=np.roll(np.eye(5),-1,axis=0)
    P=np.eye(5)+S
    models=[('previous',2*np.eye(5),np.eye(5),2),
            ('consecutive product',P.T@P,np.eye(5),2-phi),
            ('same normalised pairing on both terms',P.T@P,P.T@P/2,2),
            ('URT complement product',(S+S.T).T@(S+S.T),np.eye(5),phi**2),
            ('neighbour difference', (np.eye(5)-S).T@(np.eye(5)-S),np.eye(5),2+phi)]
    measured=[]
    with (HERE/'comparison.csv').open('w',newline='') as f:
        output=csv.writer(f);output.writerow(['case','mass_coefficient_over_curl','rest_Ea','slope_E2','max_response_error','max_gradient_error','pole_residual'])
        for label,F,V,m in models:
            M=T.T@F@T;R=T.T@V@T
            assert np.allclose(M,m*R)
            # Both tangent polarisations and all 12 link directions per polarisation.
            def full(t):
                return np.kron(M,eye)+np.kron(R,K(t)-2*eye)
            errors=[]
            for u in np.linspace(0,np.pi,21):
                for w in np.linspace(0,np.pi,21):
                    t=u*E[0]+w*E[3]
                    W=np.kron(np.eye(2),obs(t)[0:1])
                    G=W@np.linalg.solve(full(t),W.T)
                    errors.append(norm(G-predict(m,np.cos(u),np.cos(w))*np.linalg.inv(R)))
            rng=np.random.default_rng(512)
            graderr=0
            for t in rng.uniform(-np.pi,np.pi,(512,4)):
                g=np.kron(np.eye(2),grad(t)[:,None])
                graderr=max(graderr,norm(full(t)@g-g@M)/norm(g))
            energy,slope=rest(m)
            atpole=full(1j*energy*E[3]/np.sqrt(2))
            residual=np.linalg.svd(atpole,compute_uv=False)[-6]
            assert max(errors)<1e-10 and graderr<1e-11 and residual<1e-10
            row=[label,m,energy,slope,max(errors),graderr,residual]
            print(*row);output.writerow(row)
            measured.append(energy)
    print('rest energy reduction percent',100*(1-measured[1]/measured[0]))
    assert abs(measured[0]-measured[2])<1e-12

def reflect(m):
    # Direct reflected covariance for a single tangent polarisation, as in the D4 archive.
    rng=np.random.default_rng(62)
    for axis in [E[3],E[2]+E[3]]:
        R=np.eye(4)-2*np.outer(axis,axis)/(axis@axis)
        ref=np.zeros((12,12))
        for j,n in enumerate(dirs):
            i,sgn=index[tuple(np.rint(R@n).astype(int))]
            ref[i,j]=sgn
        ts=(np.arange(3)[:,None]+np.abs(dirs@axis)[None,:]/2).ravel()
        w=np.arange(128)*2*np.pi/128
        wave=np.exp(1j*np.outer(w,ts))
        worst=1
        for a in np.vstack([np.zeros((1,4)),E[0]*np.pi/3,np.pi*E,rng.uniform(-np.pi,np.pi,(96,4))]):
            p=a-axis*(axis@a)/(axis@axis)
            t=p[None,:]+w[:,None]*axis
            D=np.zeros((len(t),32,12),complex)
            D[:,np.arange(32)[:,None],ids]=sign*np.exp(1j*(t@mid.reshape(-1,4).T).reshape(-1,32,3))
            H=m*eye+D.conj().transpose(0,2,1)@D
            G=np.linalg.inv(H)@ref
            C=np.mean(wave[:,:,None]*np.tile(G,(1,3,3))*wave[:,None,:],axis=0)
            assert norm(C-C.conj().T)<1e-10
            worst=min(worst,eigvalsh(C)[0])
        print('102 reflection tests, axis',axis,'worst eigenvalue',worst)
        assert worst>-1e-11

def asymmetric():
    # Test which parts survive a different five-step background.
    rows=[]
    err=0.
    for i in range(1,100):
        for j in range(101-i,100):
            x,T=cycle(i/100,j/100)
            Q=np.linalg.qr(T)[0]
            F=Q+np.roll(Q,-1,axis=0)
            # The exact projected sum rule. No assumption of equal initial shares.
            num=Q.T@np.diag(x/(1-x))@Q
            err=max(err,norm(F.T@F-(2*np.eye(2)-num)))
            a,b=eigvalsh(F.T@F)
            assert b<2
            assert a>=2-phi-1e-12 and b<=4+1e-12
            rows.append([i/100,j/100,a,b,*[rest(d)[0] for d in (a,b)]])
    with (HERE/'backgrounds.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['x1','x2','low_m','high_m','low_Ea','high_Ea']);w.writerows(rows)
    data=np.array(rows)
    print('sample size',len(rows),'light branch min,max',data[:,4].min(),data[:,4].max(),'heavy branch min,max',data[:,5].min(),data[:,5].max())
    print('samples with both branches lighter',sum(data[:,3]<2))
    print('maximum projected sum rule error',err)
    assert err<1e-10
    # For any two distinct interior histories, log differences obey the same strict inequality.
    X=np.array([cycle(a,b)[0] for a,b in data[:,:2]])
    delta=np.log(X)-np.log(np.roll(X,1,axis=0))
    ratio=np.sum((delta+np.roll(delta,-1,axis=1))**2,axis=1)/np.sum(delta**2,axis=1)
    print('finite relative-change range over adjacent rows',ratio.min(),ratio.max())
    assert np.min(ratio)>=2-phi-1e-11 and np.max(ratio)<2


def exact_repetition():
    a,b,k,x,w=sp.symbols("a b k x w")
    v=[a,b]
    for _ in range(5):
        v.append(sp.factor((1-v[-1])/v[-2]))
    assert v[-2:]==[a,b]
    assert sp.Matrix(v[-2:]).jacobian([a,b])==sp.eye(2)
    R=k*x*w+k**2*(1-x)*(1-w)-1
    assert sp.expand(k*((1+k)*x-k)*((1+k)*w-k)-(1+k-k**2)-(1+k)*R)==0
    assert sp.expand(k**2-k-1).subs(k,(1+sp.sqrt(5))/2).simplify()==0
    print("Symbolic period and scaled consecutive-product test checked")


if __name__=="__main__":
    HERE=Path(tempfile.mkdtemp(prefix="URT_mass_"))
    core()
    exact_repetition()
    # Use a distinct name to keep the triangle list intact.
    T_basis=tangent()
    direct(T_basis)
    reflect(2-phi)
    asymmetric()
    print("Wrote CSV outputs in",HERE)


ORIGINAL_NOTE = r"""
# Can two successive URT shares lower the rest energy?

**What is exact.** Across a closed five-step history, neighbouring changes in log shares are negatively correlated in the sense of their summed products. Pooling consecutive changes before squaring always reduces the result compared with adding their squares.

**What is conditional.** To turn this reduction into a lighter mode I applied it to the local rest cost and kept the D4 circulation cost phase by phase. This changes the long-wavelength mass coefficient. The scalar recurrence does not specify a rest cost or a D4 kinetic law. The extension has no adjustable numerical coefficient and involves a modelling choice. It applies to interior histories with positive shares. It says nothing about reducing the gravitational weight of ordinary matter.

## 1. A bound from the original recurrence

Use cyclic indices, with each share strictly between 0 and 1. Set $u_i=\delta\log x_i$. Differentiate $x_{i-1}x_{i+1}=1-x_i$ to get

$$u_{i-1}+u_{i+1}=-\frac{x_i}{1-x_i}u_i.$$

Multiply by $u_i$ and sum. Each neighbouring product occurs twice, giving an exact identity

$$\sum_i (u_i+u_{i+1})^2=2\sum_i u_i^2-\sum_i\frac{x_i}{1-x_i}u_i^2.$$

The left side measures the squared changes of the logs of the successive products $x_i x_{i+1}$. The first term on the right is what those changes cost if the two steps are measured separately. The subtracted term is positive for any nonzero allowed perturbation. The statement concerns the whole cycle. A given pair need not have opposite signs.

There is a sharp limit. For the five-cycle shift $S$, the matrix $(I+S)^T(I+S)$ has characteristic polynomial $(z-4)(z^2-3z+1)^2$. Its lowest eigenvalue is $2-\varphi$, with $\varphi=(1+\sqrt5)/2$. Thus for every nonzero allowed change the ratio of the left side to $\sum_i u_i^2$ lies in $[2-\varphi,2)$. The scalar fixed point $x_i=1/\varphi$ attains the lower bound on its entire two-dimensional tangent space. There the sum of the five changes vanishes, so the two-step log change equals the negative of the complementary three-step change. This last equality need not hold away from the fixed point.

The interval also bounds the same ratio for finite log differences between any two distinct interior histories. Apply the mean value theorem to $\log(1-e^y)$ at $y=\log x_i$. Its derivative is strictly negative, so each term in the subtracted sum still has a positive coefficient. This finite statement is about the scalar histories. The pole calculation below is linear.

## 2. Translating the identity into a test

The starting model is the [D4 link extension at 02878e5](https://github.com/con123-gif/URT-Enhanced-v2.0/tree/02878e55c5ef741524ad99886fa090b8b232072b/research_archive/2026-12-20_urt_d4_cancellation). The included tri.py is the same 32-triangle operator. Let $D$ sum oriented link values around triangles. At each oriented link put the five linearised relative changes of a loop, with the same background history everywhere. Choose an orthonormal basis $T$ for its two allowed variations. Each phase is a signed link field. The previous model duplicated on these two directions has quadratic form

$$2\sum_i\|u_i\|^2+\sum_i\|D u_i\|^2.$$

Replace the first term by the squared consecutive sums. Each individual phase still occurs twice. The local cross term is new. The two resulting kernels after orthogonal diagonalisation are $K_m=mI+D^*D$, with $m$ an eigenvalue of $T^T(I+S)^T(I+S)T$. The symbol $m$ in the code denotes a dimensionless coefficient, not the rest energy. The bound applies to both eigenvalues. Each is positive, and $D$ kills every link gradient. The two site-plane reflection proofs in the linked archive hold for each kernel. In the crossing-edge argument with $n$ triangles the one changed factor becomes $m/(n+m)>0$.

For axial spatial momentum $p$ and coordinate time $k_4$, put $c=\cos(ap/\sqrt2)$, $C=\cos(ak_4/\sqrt2)$ and $b=c(m+16)+3m+32$. Inverting the same spatial readout as in the D4 archive yields a contact polynomial of degree at most one in $C$, plus $W/(A-C)$ where

$$A=\frac{m^3+24m^2+172m+320-c(12m+128)}{4b},\qquad
W=\frac{(1+c)(m+8)(m+12)^4[m^2+12m+16(1-c)]}{144m b^3}.$$

Here $b\ge 2m+16$ and $W\ge0$. The derivative of $A$ in $c$ is negative, and $A(1)=1+m(12+m)/16>1$. At zero spatial momentum the dimensionless rest energy is

$$E_0 a=\sqrt2\,\mathrm{acosh}\left(1+\frac{m(12+m)}{16}\right).$$

It increases strictly with $m$. With the same link length the old value is 2.36162214 and the lightest possible value for this prescription is 1.06222356. The 55.02% reduction has a floor. Iterating the same five-cycle cannot be claimed to reduce it arbitrarily. The derivative of $(Ea)^2$ with respect to $(pa)^2$ at rest is 1.00096322 for the lightest branch. It remains different from one. No common relativistic speed, spatial trapping, or physical mass in standard units follows.

## 3. Controls and replay

Run `python3 URT_mass_audit.py` with Python 3, NumPy and SymPy. The script regenerates comparison.csv and backgrounds.csv. The archived stdout is results.txt. Seeds select test momenta only. The comparison uses 441 direct inversions per case on the two-polarisation 24-component matrix, 512 gradient checks per case and two sets of 102 reflected matrices for the lightest branch. The asymmetric scan uses 4,851 ordered interior pairs on the hundredth grid. It computes only the two-dimensional projected mass coefficients and converts them using the exact pole formula.

- Using the same normalised pairing on both terms leaves the original energy unchanged. A uniform rescaling cancels from the pole condition.
- Combining the two factors in the original complement $x_{i-1}x_{i+1}$ gives 2.67578 at the symmetric point. These factors are separated by one step. They differ from the successive factors in the telescoping product.
- Using neighbouring differences gives 3.09972.

Only the scalar cancellation and its bound follow from the five-step equation alone. A physical derivation would have to explain why a rest measurement combines consecutive transfers while circulation resolves individual phases. No experimental masses were used.

"""
