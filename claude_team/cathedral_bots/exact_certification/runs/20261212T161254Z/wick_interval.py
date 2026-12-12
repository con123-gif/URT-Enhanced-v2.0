# Interval certification of native triplet covariance, independent of diagonalization.
# mpmath.iv outward-rounding arithmetic; exact analytic operator-norm tail.
import mpmath as mp
I=mp.iv; I.dps=35
q=lambda a,b=1:I.mpf(a)/b
sq=I.sqrt; phi=(1+sq(5))/2; r=I.pi/I.e; theta=2*I.pi/phi**2
ell=[q(4),q(2),q(4),3-sq(5),5-sq(5)]
K=I.matrix(5);E=I.matrix(5,2)
for i in range(5):
    for j in range(5):K[i,j]=(ell[i]+5 if i==j else 0)-1
    E[i,0]=sq(q([4,8,6,20,12][i],3))
E[0,1]=sq(q(8,9))
# Non-tetra off-diagonal quadrupole norm squared and eigenvalues.
qspec=[(q(16,9),4),(q(8,3),2),(q(8,5),6)]
S=E.T*E; S[1,1]+=sum(t[0] for t in qspec)
det=S[0,0]*S[1,1]-S[0,1]**2; root=sq(det)
U=sq(S[0,0]+S[1,1]+2*root)*(S+root*I.eye(2))**-1
J=I.matrix(2); nmax=240
for k in range(24):
    shift=r*r*(2-2*I.cos(2*I.pi*k/24-theta))
    B=I.eye(5)-(K+shift*I.eye(5))/16
    current=E.copy(); total=current.copy(); coeff=q(1)
    for n in range(1,nmax+1):
        current=B*current; coeff*=q(2*n-1,2*n); total+=coeff*current
    T=E.T*total/4
    T[1,1]+=sum(n2/sq(lam+shift) for n2,lam in qspec)
    J+=U*T*U/24
# Each truncated f(K+shift) has residual op norm <= 2*(7/8)^241;
# after whitening ||Eglobal||=1, the same bound applies to the collective entry.
tail=2*q(7,8)**(nmax+1); err=I.mpf([-1,1])*tail
cross=J[0,1]+err
# Raw icosahedral face coordinates x and yz, relative to normalized Iico columns.
f0=1/(2*sq(phi+2)); f1=sq(5)/(2*(phi+2))
m01=cross*f0*f1
D=I.matrix([1/sq(2),0,-1/sq(2),0,0]); raw=U*E.T*D
acoef=f0*raw[0]; bcoef=f1*raw[1]
ratio=-2*m01/(acoef*bcoef)
print('tail',tail); print('collective cross',cross);print('m01',m01);print('a',acoef,'b',bcoef);print('ratio',ratio)
assert m01.a>q(0) and acoef.b<q(0) and bcoef.a>q(0)
assert ratio.a>q(7247,10000) and ratio.b<q(7248,10000)
