"""Exact cyclotomic C10 characteristic polynomials, and C24 winding test."""
# Reuse exact geometric construction only, not the numerical spectral loop.
from pathlib import Path
exec(Path(__file__).with_name('chronology.py').read_text().split('C=[];eigs=[]')[0])
# Q[z]/Phi_10, z^4=z^3-z^2+z-1. coefficient arrays are exact Python objects.
red=np.zeros((7,4),dtype=object);red[:4]=np.eye(4,dtype=int)
for n in range(4,7):red[n]=red[n-1]-red[n-2]+red[n-3]-red[n-4]
def polmul(a,b):
 out=np.zeros(4,dtype=object)
 for i in range(4):
  for j in range(4):out+=a[i]*b[j]*red[i+j]
 return out
one=np.array([1,0,0,0],dtype=object);zero=0*one;zp=[one,np.array([0,1,0,0],dtype=object)]
for _ in range(2,10):zp.append(polmul(zp[-1],zp[1]))
assert np.array_equal(polmul(zp[-1],zp[1]),one)
ph=one+zp[2]-zp[3];assert np.array_equal(polmul(ph,ph),one+ph)
def mm(X,Y):
 O=np.zeros_like(X)
 for i in range(4):
  for j in range(4):
   t=X[i]@Y[j]
   for l in range(4):
    if red[i+j,l]:O[l]+=red[i+j,l]*t
 return O
def eq(X,Y):return np.array_equal(X,Y)
for k in range(10):
 C=np.einsum('ijn,nr->rij',B,np.array([zp[(k*n)%10] for n in range(10)],dtype=np.int64)).astype(object)
 I=np.zeros_like(C);I[0]=np.eye(12,dtype=int);P=I;tr=[12*one]
 for n in range(1,13):P=mm(P,C);tr.append(np.array([np.trace(p) for p in P],dtype=object))
 coeff=[one]
 for j in range(1,13):
  total=-sum((polmul(coeff[j-i],tr[i]) for i in range(1,j+1)),zero.copy());assert all(x%j==0 for x in total);coeff.append(total//j)
 expected={0:[(12*one,1),(4*ph,3),(4*(one-ph),3),(zero,5)],1:[(6*ph,2),(3*one,4),(-2*one,6)],2:[(4*ph,3),(zero,5),(-3*one,4)],3:[(6*(one-ph),2),(3*one,4),(-2*one,6)],4:[(4*(one-ph),3),(zero,5),(-3*one,4)],5:[(-2*one,12)]}[min(k,10-k)]
 check=[one]
 for root,m in expected:
  for _ in range(m):check=[one]+[(check[j] if j<len(check) else zero)-polmul(check[j-1],root) for j in range(1,len(check)+1)]
 assert eq(coeff,check)
 if k==5:assert eq(C,-2*I)
 print('exact charpoly k',k,'PASS')
# Verify all ordered pairs of quotient cells can be reversed by exact left group multiplication.
labels={q:i for i,f in enumerate(cells) for q in f};pairs=set()
for h in quats:
 p=[labels[qm(h,f[0])] for f in cells];assert len(set(p))==12
 for i in range(12):
  j=p[i]
  if p[j]==i:pairs.add((i,j))
assert len(pairs)==144
print('exact ordered cell pair reversal coverage',len(pairs))
# Native 24 clock return probability's twist sensitivity appears at order 24.
# No target, mpmath arbitrary precision numerical confirmation.
import mpmath as mp
mp.mp.dps=100;phi=(1+mp.sqrt(5))/2;r=mp.pi/mp.e;theta=2*mp.pi/phi**2
A=4*(mp.cos(24*theta)-mp.cos(48*theta))/mp.factorial(24)
print('C24 leading coefficient in (r^2 t)^24',mp.nstr(A,35))
for t in [mp.mpf('.1'),mp.mpf('.25'),mp.mpf('.5'),mp.mpf('1')]:
 def stay(q):return abs(sum(mp.exp(2j*r*r*t*mp.cos(q*theta-2*mp.pi*m/24)) for m in range(24))/24)**2
 diff=stay(1)-stay(2);print('C24 tau',t,'stay1-stay2',mp.nstr(diff,25),'leading ratio',mp.nstr(diff/(A*(r*r*t)**24),20))
print('ALL ASSERTIONS PASSED')
