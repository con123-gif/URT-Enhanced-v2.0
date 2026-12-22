"""URT | First exit, feedback and the absence of a selected cycle count.

Run with python3 URT_first_exit.py. Only the standard library is needed.
No fitted parameters. No clock, spacetime metric, amplitude postulate
or physical mass identification is used.

1. Which amount multiplies?
For 0<x_i<1 with x_i + x_(i-1) x_(i+1)=1 the list repeats after five
steps. S_0=1, S_k=S_(k-1) x_k and E_k=S_(k-1)-S_k are the original
telescoping split. Track only the part that has never taken an exit.
A portion leaves that account at first exit, even if the shared vertex
recirculates it. No part is physically destroyed. Using amounts divided
by the initial total as probabilities is just a way to write the ledger.

Let P=S_5. If T is the first exit step, then for k=1,...,5 and n>=0,
  weight(T=5n+k)=P^n E_k,     weight(T>5n)=P^n.
The fraction finishing exactly n whole cycles before first exit is
(1-P)P^n. The sum over all n is one. No finite n is the final cycle
in the interior. The mode of this count distribution is always zero.
The mean number of complete cycles before first exit is P/(1-P).
The product identity prod(1-x_i)=P^2 and AM-GM imply
P^(1/5)+P^(2/5)<=1, hence P<=phi^(-5), sharply. When P=0, no
initial amount survives the first five factors. The zero boundary
does not require defining a continuation through 0/0 to decide that.

The original recurrence itself returns identical input pairs after
each cycle. Any stopping test of that pair alone gives the same
answer on every return. A criterion using a cumulative quantity or
a threshold is an additional choice.

2. First exit has a sharp mean bound in elementary steps.
Each three consecutive factors multiply to x_(i+1)(1-x_(i+1))<=1/4,
so the tail is summable. In the periodic interior the mean is
  mean(T)=(1+S_1+S_2+S_3+S_4)/(1-P)=N/(1-P).
Put b=x_2, t=x_5=(1-x_1)/b, a=x_1=1-bt. Direct substitution gives
  S_1=a, S_2=ab, S_3=b(1-b), S_4=b(1-b)(1-t)/a, P=t S_4.
Then a[25(1-P)-8N] has the nonnegative decomposition
  (1-t)^2 A + 2t(1-t) B + t^2 C,
  A=(4b-3)^2,
  B=(65b-33)^2/130 + 81/130 + 4b^2(1-b),
  C=(1-b)[(4b-1)^2+8].
Thus the mean is strictly below 25/8 in the interior. It approaches
25/8 as b=3/4, t->0 and attains it at (1,3/4,1/4,1,0). This is a
mean over the original supply, not a deadline or physical duration.
The program checks the identity at a tensor grid of 3 times 4 points.
That is an exact polynomial certificate by interpolation, as both
sides have degrees at most 2 in t and 3 in b after clearing a.

3. A conditional closed vertex test.
If all exits and the fifth survivor return as a single batch the
one-cycle transfer is simply P+sum(E)=1. There is no loss of total.
Another specific connection is immediate restart at phase 1 on any
exit, with the phase-5 survivor also wrapping to phase 1. This choice
is not determined by the scalar rule. For this five-phase transfer M,
  det(zI-M)=(z-1)(z^4+S_1 z^3+S_2 z^2+S_3 z+S_4).
Indeed the first-return weights at lengths 1..5 are E_1..E_4,S_4.
The characteristic polynomial is z^5 minus these weighted powers
z^4 down to 1. Factoring it gives the displayed expression.
For any nonzero z with |arg z|<pi/4 the five terms of the quartic
fit inside one open half-plane after a rotation. Hence no other
eigenvalue can approach +1. Its distance from +1 is at least 1/sqrt(2),
including if z is zero. Oscillatory modes near the unit circle are
not excluded. This statement concerns a particular routing rule for
amounts, not the energy spectrum of a quantum or mechanical field.

At equal shares r=1/phi, the quartic is (z^5-r^5)/(z-r), so the
nonstationary roots are r times the four nontrivial fifth roots of
unity. Even here the shrinking weight r^(5n) and the fixed decay
rate -log(r) are different quantities.

All results concern the scalar split. There is no D4 rest operator
in it. A small weight on a long history is not a small pole energy.
"""
from fractions import Fraction as F
from math import prod, sqrt, log
from itertools import product

def split(x):
    s=[F(1)]
    for u in x:
        s.append(u*s[-1])
    e=[u-v for u,v in zip(s,s[1:])]
    assert sum(e)+s[-1]==1
    return s,e

def certificate(b,t):
    a=1-b*t
    d=b*(1-b)*(1-t)
    lhs=25*(a-t*d)-8*(a*(1+a+a*b+b*(1-b))+d)
    A=(4*b-3)**2
    B=((65*b-33)**2+81)/130+4*b*b*(1-b)
    C=(1-b)*((4*b-1)**2+8)
    rhs=(1-t)**2*A+2*t*(1-t)*B+t*t*C
    assert lhs==rhs
    return rhs

def transfer(x):
    m=[[F(0)]*5 for _ in range(5)]
    for j,u in enumerate(x):
        m[0][j]+=1-u
        m[(j+1)%5][j]+=u
    assert all(sum(col)==1 for col in zip(*m))
    return m

def determinant_at(m,z):
    # Exact elimination at z >= 2 where the column stochastic matrix
    # makes zI-M strictly diagonally dominant by columns.
    A=[[z*(i==j)-m[i][j] for j in range(5)] for i in range(5)]
    det=F(1)
    for i in range(5):
        pivot=A[i][i]
        assert pivot
        det*=pivot
        for j in range(i+1,5):
            if A[j][i]:
                r=A[j][i]/pivot
                for k in range(i,5):
                    A[j][k]-=r*A[i][k]
    return det

def check():
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    for b,t in product([F(i,3) for i in range(4)],[F(i,2) for i in range(3)]):
        certificate(b,t)
    print("Mean bound polynomial certified by exact interpolation.")
    n=0
    for i in range(1,100):
        for j in range(101-i,100):
            a,b=F(i,100),F(j,100)
            seq=[a,b]
            for _ in range(5):
                seq.append((1-seq[-1])/seq[-2])
            assert seq[-2:]==[a,b]
            x=seq[:5]
            s,e=split(x)
            p=s[5]
            assert all(0<u<1 for u in x)
            assert prod(1-u for u in x)==p*p
            assert p*p+11*p<=1
            assert all(x[k-1]*x[k]*x[(k+1)%5]==x[k]*(1-x[k])<=F(1,4) for k in range(5))
            assert sum(s[:5])/(1-p)<F(25,8)
            assert a*(25*(1-p)-8*sum(s[:5]))==certificate(b,x[4])
            ss,ee=split(x*3)
            for h in range(3):
                assert ss[5*h]==p**h
                assert ee[5*h:5*h+5]==[p**h*v for v in e]
            assert sum(ee)+p**3==1
            m=transfer(x)
            assert m[0]==e[:1]+[1-x[k] for k in range(1,4)]+[F(1)]
            # Independently verify the mean using the weighted exit steps.
            assert sum((k+1)*v for k,v in enumerate(e))+5*p==sum(s[:5])
            # Five distinct evaluations suffice since both polynomials are monic quintics.
            if n%100==0:
                for z in range(2,7):
                    assert determinant_at(m,z)==(z-1)*sum(s[k]*z**(4-k) for k in range(5))
            n+=1
    assert n==4851
    edge=[F(1),F(3,4),F(1,4),F(1),F(0)]
    assert all(v+edge[i-1]*edge[(i+1)%5]==1 for i,v in enumerate(edge))
    s,e=split(edge)
    assert s[-1]==0 and sum(s[:5])==F(25,8)
    print("Exact interior loops checked",n)
    print("Immediate return matrix polynomial checked on 49 sampled loops.")
    print("Sharp mean first-exit bound",sum(s[:5]),"steps")
    phi=(1+sqrt(5))/2
    p=phi**-5
    print("Maximum share completing one full cycle",p)
    print("Maximum mean completed cycles before first exit",p/(1-p))
    print("Minimum exponential decay rate per step for the untouched share",log(phi))
    print("All checks passed.")

if __name__=="__main__":
    check()
