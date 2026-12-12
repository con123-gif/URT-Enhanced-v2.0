"""Exact character decomposition, no spectroscopy numbers as input."""
import sympy as s
r=s.sqrt(5); p=(1+r)/2; m=(1-r)/2
chi=s.Matrix([[1,1,1,1,1],[3,-1,0,p,m],[3,-1,0,m,p],[4,0,1,-1,-1],[5,1,-1,0,0]])
size=[1,15,20,12,12]
v=list(chi[1,:]); q=list(chi[4,:])
power2=[0,0,2,4,3]; power3=[0,1,0,4,3]
def sym2(x):return [s.simplify((x[i]**2+x[power2[i]])/2) for i in range(5)]
def sym3(x):return [s.simplify((x[i]**3+3*x[i]*x[power2[i]]+2*x[power3[i]])/6) for i in range(5)]
def prod(x,y):return [s.simplify(a*b) for a,b in zip(x,y)]
def decomp(x):return [s.simplify(sum(size[i]*x[i]*chi[j,i] for i in range(5))/60) for j in range(5)]
for name,x in [('dipole',v),('ordinary Raman',sym2(v)),('Gu portal D*Q',prod(v,q)),('Gg portal Sym2 Q',sym2(q)),('fully sym cubic',sym3(v)),('HRS tensor',prod(v,sym2(v))),('four-field Raman tensor',prod(v,sym3(v)))]:print(name,decomp(x))
print('A4 invariant dimension per irrep',[s.simplify((chi[j,0]+3*chi[j,1]+8*chi[j,2])/12) for j in range(5)])
print('A4 cross flavor intertwiner',s.simplify((9+3*1+8*0)/12))
