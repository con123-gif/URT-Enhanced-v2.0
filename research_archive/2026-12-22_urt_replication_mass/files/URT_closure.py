"""Exact test of the force-free five-step URT rule, including zero joins.
Use python3 closure.py with SymPy. No archive data required.
"""
import sympy as s
from itertools import product
from math import prod
from fractions import Fraction as Q
u=s.symbols('a:f')
a,b,c,d,e,f=u
r=[u[j]+u[j-1]*u[j+1]-1 for j in range(1,5)]
# cd(a-f)=d(1-b)-c(1-e)= d-c - bd + ce .
certificate=d*r[0]-r[1]+r[2]-c*r[3]
assert s.expand(c*d*(a-f)-certificate)==0
assert s.expand(prod(u[:5])-prod(u[1:])-b*e*certificate)==0
print("Polynomial certificate including singular joins: verified")
x,y=s.symbols("x y", positive=True)
v=[x,y]
for _ in range(5):v.append(s.factor((1-v[-1])/v[-2]))
assert v[-2:]==v[:2]
P=(1-x)*(1-y)*(x+y-1)/(x*y)
assert s.cancel(prod(v[:5])-P)==0
assert s.Matrix(v[-2:]).jacobian((x,y))==s.eye(2)
print('five-step orbit',v)
# Singular nonunique update, start with identical data and choose any next free value
def singular(p,q):
 return [p,1-p,1,0,1,q,1-q,1,0,1]
count=0
for p,q in product((Q(j,20) for j in range(21)),repeat=2):
 t=singular(p,q)
 assert all(t[i]+t[i-1]*t[i+1]==1 for i in range(1,len(t)-1))
 assert all(prod(t[i:i+5])==0 for i in range(len(t)-4))
 count+=1
print('zero joins',count)
# Any one-site profile translated by g at each tick must be invariant under 5g.
# Test all displacement vectors of the 48-site periodic geometry.
periods=(6,2,2,2)
G=list(product(*(range(n) for n in periods)))
images={tuple(5*j%n for j,n in zip(g,periods)) for g in G}
assert len(images)==48 and all(all((5*j+j)%n==0 for j,n in zip(g,periods)) for g in G)
print('5g = -g for all 48 translations. Every five-periodic profile that shifts by g each step is invariant under g.')
# A free finite mass has X'=X+P/m and P'=P in tick units in the linear drift limit.
mu=s.symbols('inverse_mass')
A=s.Matrix([[1,mu],[0,1]])
assert (A**5)[0,1]==5*mu and s.solve((A**5-s.eye(2))[0,1],mu)==[0]
print('five-tick derivative of free drift with respect to momentum:',5*mu)
