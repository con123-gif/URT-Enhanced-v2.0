"""URT return modes. Run python3 URT_return_modes.py with NumPy and mpmath.
No network access, no input files, no fitted masses. Writes three CSVs in a
new temporary folder. Illustrative backgrounds are test inputs, not predictions.
This file includes its proof. See also the accompanying note.

THEOREM: For cyclic x in [0,1]^5, the product of U defined below taken in
order 0,2,4,1,3 is the identity iff x[i]+x[i-1]*x[i+1]=1 for all i.

For any order y, write s_i=sqrt(y_i), c_i=sqrt(1-y_i). U is orthogonal
with determinant one. Identity of the product implies, by cyclic permutation,
U_i U_(i+1)=(U_(i+2) U_(i+3) U_(i+4))^T. Compare the first diagonal entries.
This gives c_i=s_(i+2)*s_(i+3). Conversely under these five equalities the
first row of U_0 U_1 and first column of U_2 U_3 U_4 are respectively
 (c0, s0*s1, -c1*s0) and (s2*s3, c3, -c2*s3).
They coincide by the first two entries, unit lengths and nonpositive thirds.
The second row and column are (0,c1,s1) and
 (c2*c4-c3*s2*s4, s3*s4, c2*c3*s4+c4*s2).
The first component vanishes by the same identities. The other entries
agree by substitution and norms. Positive orientation fixes the third.
Substituting y_j=x_(2j mod 5) gives exactly the URT relation. No division
is required at zero. This is a representation. It does not derive wave
amplitudes, physical time or a spacetime from the scalar rule.

For ordinary order identity would also require x_i+x_(i+2)*x_(i+3)=1.
In the interior, set l_i=log x_i. The two requirements give
 l_(i-1)+l_(i+1)=l_(i-2)+l_(i+2).
Each nonconstant fifth Fourier harmonic has different eigenvalues for
the two sums, so x is constant and equals r=(sqrt(5)-1)/2.
At a zero, the URT neighbours equal one and the other two sum to one.
Their product is at most 1/4, ruling out simultaneous closure.

CONDITIONAL MODEL: Independent signed D4 link fields with three channels at
each of five phases. Sum the squared D4 triangle curls and the squared
differences between the next field and the transported field. Unit weights
for each type of incidence are a choice of relative scale. No bare mass.
Setting every phase shift aside except the last by rotating bases leaves
one twist W. Its eigenvalues are 1 and exp(+/-i theta). Thus each of the
15 internal eigenvalues is 4 sin^2((2 pi k + h)/10), k=0..4, h=0,+/-theta.
For a nonzero twist a pair at m=4 sin^2(theta/10) splits from zero. An
exact zero remains. This model has no strictly positive overall gap.

For a D4 link curl D, the lifted sector has kernel m I + D*D, with m
a coefficient, not the rest energy. At imaginary time momentum in the
axial spatial vector block the 2 by 2 determinant is
 (m+4)(m+8) -32 cosh(Ea/(2 sqrt(2)))^2.
Its positive zero is Ea=sqrt(8) asinh(sqrt(m*(m+12)/32)).
Tests use the full 180 by 180 matrix, then invert only a lifted sector,
since the massless sector has gradient zero modes.

Small asymmetry: put d_i=x_i-r, epsilon=norm(d). To first order the
rotation generators have axes U(r)^i e_2 and coefficients d_i/(2*r^(3/2))
up to a common sign. Adjacent axes have dot product zero and next nearest
axes have dot product r. The linearised recurrence selects harmonics +/-2
of the five-cycle, so sum d_i*d_(i+2)=(r/2)*sum d_i^2 + O(epsilon^3).
It follows that theta^2=(1+r^2)/(4*r^3)*epsilon^2 + O(epsilon^3).
Ea=(sqrt(3)/5)*theta + O(theta^3). A small energy requires small asymmetry.
No physical masses or selected hierarchy follow.

Reference for the prior D4 kernel and conventions
https://github.com/con123-gif/URT-Enhanced-v2.0/tree/02878e55c5ef741524ad99886fa090b8b232072b/research_archive/2026-12-20_urt_d4_cancellation
"""
import math, csv, tempfile
from pathlib import Path
import mpmath as mp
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

r=(math.sqrt(5)-1)/2
I3=np.eye(3)
def loop(a,b):
    return np.array([a,b,(1-b)/a,((a+b)-1)/(a*b),(1-a)/b])

def U(x):
    c,s=math.sqrt(1-x),math.sqrt(x)
    return np.array([[0,c,s],[1,0,0],[0,s,-c]])

def transport(x,step):
    # Row amplitudes multiply on the right. For the incidence matrix use
    # column amplitudes with the transposed transport.
    B=np.zeros((15,15))
    W=I3
    for j in range(5):
        u=U(x[(j*step)%5])
        W=W@u
        block=slice(3*j,3*j+3)
        k=(j+1)%5
        B[block,block]=-u.T
        B[block,3*k:3*k+3]=I3
    return W,B.T@B

def angle(W):
    return math.atan2(np.linalg.norm(W-W.T)/math.sqrt(8),(np.trace(W)-1)/2)

def coeff(t):
    return 4*math.sin(t/10)**2

def energy(m):
    return math.sqrt(8)*math.asinh(math.sqrt(m*(m+12)/32))

def spectrum(t):
    return np.sort([coeff(2*math.pi*j+h) for j in range(5) for h in [0,t,-t]])

def first_return():
    # Shortest two return amplitudes from the hub of a static scatterer.
    # Subsequent first-return amplitudes at lengths n>=3 are x*(-c)^(n-3).
    for x in [0.,0.125,r,0.75,1.]:
        u=U(x)
        assert np.allclose(u.T@u,I3) and abs(np.linalg.det(u)-1)<1e-13
        assert abs((u@u)[0,0]-math.sqrt(1-x))<1e-13
        assert abs((u@u@u)[0,0]-x)<1e-13
        v=np.array([1.,0.,0.])
        for j in range(1,51):
            v=v@u
            expected=0 if j==1 else math.sqrt(1-x) if j==2 else x*(-math.sqrt(1-x))**(j-3)
            assert abs(v[0]-expected)<1e-13
            v[0]=0
    print("First returns through 50 steps checked, including both endpoints.")

def scan(out):
    worst=np.zeros(4); counts=[0,0,0]; ranges=[]
    with (out/'loops.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['case','a','b','star_error','ordinary_angle','split_coefficient','split_Ea'])
        def cases():
            for i in range(1,100):
                for j in range(101-i,100):
                    # Rational numerators avoid rounding outside the unit interval.
                    yield 0,np.array([i/100,j/100,(100-j)/i,100*(i+j-100)/(i*j),(100-i)/j])
            for i in range(101):
                yield 1,np.array([i/100,(100-i)/100,1.,0.,1.])
            yield 2,np.full(5,r)
        for k,x in cases():
            counts[k]+=1
            W,H=transport(x,1)
            V,J=transport(x,2)
            t=angle(W)
            d=coeff(t)
            e=energy(d)
            err=np.array([np.linalg.norm(V-I3),np.linalg.norm(W.T@W-I3),
                np.max(abs(np.linalg.eigvalsh(H)-spectrum(t))),
                np.max(abs(np.linalg.eigvalsh(J)-spectrum(0)))])
            worst=np.maximum(worst,err)
            if k==0:assert t>0
            if k==1:
                assert abs(np.trace(W)-2*math.sqrt(x[0]*x[1]))<1e-12
                assert math.pi/2-1e-12<=t<=2*math.pi/3+1e-12
                ranges.append(e)
            if k==2:assert t<1e-13
            w.writerow([['interior','boundary','equal'][k],*x[:2],err[0],t,d,e])
    assert counts==[4851,101,1] and max(worst)<1e-11
    print('Interior, boundary, equal counts',counts)
    print('Worst errors in star closure, norm, ordinary and star spectra',worst)
    print('Boundary split Ea interval',min(ranges),max(ranges))
    # Check explicitly that a single bad entry breaks star closure.
    for k in range(5):
        x=np.full(5,r);x[k]+=0.01
        assert np.linalg.norm(transport(x,2)[0]-I3)>1e-4
    print('All five single-entry controls broke closure as expected.')

def d4_test():
    # Independent 180-component matrix tests. D4 integer directions are
    # multiplied by physical momentum in link units divided by sqrt(2).
    cases=[loop(.7,.5),loop(.32,.8),loop(r+.01,r),np.array([.5,.5,1,0,1])]
    i12=np.eye(12)
    worst=np.zeros(4)
    for x in cases:
        W,H=transport(x,1)
        t=angle(W); m=coeff(t); Ea=energy(m)
        lam,Q=np.linalg.eigh(H)
        assert np.max(abs(lam[1:3]-m))<1e-12
        def full(q):
            return np.kron(H,i12)+np.kron(np.eye(15),K(q)-2*i12)
        q=1j*Ea*E[3]/np.sqrt(2)
        # For each of 2 split modes, 3 spatial vectors. The projected
        # six orthonormal vectors must be full-matrix null vectors.
        L=K(q)+(m-2)*i12
        B=np.linalg.svd(L)[2].conj().T[:,-3:]
        Z=np.kron(Q[:,1:3],B)
        assert np.allclose(Z.conj().T@Z,np.eye(6))
        residue=np.linalg.norm(full(q)@Z)
        overlap=np.linalg.svd(obs(q)[:3]@B,compute_uv=False)[-1]
        assert overlap>0.1
        for u in [np.array([.2,.8,.4,.5]),np.array([.4,.1,.9,1.1]),np.array([.7,0,0,0])]:
            A=K(u)-2*i12
            ref=np.sort((spectrum(t)[:,None]+np.linalg.eigvalsh(A)).ravel())
            err=max(abs(np.linalg.eigvalsh(full(u))-ref))
            g=np.kron(Q[:,1:3],grad(u)[:,None])
            gerr=np.linalg.norm(full(u)@g-m*g)
            # On the axial slice the formerly negative pole has a
            # nonnegative coefficient for m>0. Test the residue via
            # the independently assembled matrix and local readout.
            c=math.cos(u[0])
            den=c*(m+16)+3*m+32
            pole=(m**3+24*m*m+172*m+320-c*(12*m+128))/(4*den)
            weight=(c+1)*(m+8)*(m+12)**4*(m*m+12*m+16*(1-c))/(144*m*den**3)
            vals=[]
            for C in [-.75,0.,.75]:
                v=u[0]*E[0]+math.acos(C)*E[3]
                b=obs(v)[0]
                vals.append(b@np.linalg.solve(K(v)+(m-2)*i12,b))
            # Second difference cancels the affine contact term.
            fac=1/(pole+.75)+1/(pole-.75)-2/pole
            measured=(vals[0]+vals[2]-2*vals[1])/fac
            assert measured.real>0 and weight>0
            worst=np.maximum(worst,[residue,err,gerr,abs(measured/weight-1)])
        print('a b theta m Ea',*x[:2],t,m,Ea)
    print('Worst full pole residual, spectrum, gradient and relative residue errors',worst)
    assert max(worst)<1e-8

def precision_test(out):
    mp.mp.dps=100
    q=(mp.sqrt(5)-1)/2
    factor=mp.sqrt((1+q*q)/(4*q**3))
    print("Predicted Ea / norm(x-r)",mp.nstr(mp.sqrt(3)*factor/5,15))
    with (out/'precision.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['direction','imposed_offset','norm_x_minus_r','theta','Ea','Ea_over_norm'])
        for i,j in [(1,0),(1,1),(1,-1)]:
            for power in [2,4,6,10,15,19,25,35]:
                h=mp.mpf(10)**(-power)
                a=q+i*h; b=q+j*h
                x=[a,b,(1-b)/a,(a+b-1)/a/b,(1-a)/b]
                W=mp.eye(3)
                for z in x:
                    c,s=mp.sqrt(1-z),mp.sqrt(z)
                    W=W*mp.matrix([[0,c,s],[1,0,0],[0,s,-c]])
                theta=mp.atan2(mp.norm(W-W.T)/mp.sqrt(8),(sum(W[k,k] for k in range(3))-1)/2)
                dist=mp.norm(mp.matrix([z-q for z in x]))
                gap=mp.sqrt(8)*mp.asinh(mp.sqrt((4*mp.sin(theta/10)**2)*(12+4*mp.sin(theta/10)**2)/32))
                assert abs(gap/dist-mp.sqrt(3)*factor/5)<10*h
                w.writerow([str((i,j))]+[mp.nstr(v,38) for v in [h,dist,theta,gap,gap/dist]])
                if i==1 and j==0: print('test offset, Ea',mp.nstr(h,3),mp.nstr(gap,15))
    print('24 small-asymmetry tests at 100 decimal digits passed.')

def two_path_control(out):
    # Two disjoint delay lines with lengths 2 and 3 meeting at one
    # lossless real 2-port vertex. Uniform URT background only.
    # Both choices of route probabilities and every real sign choice.
    rows=[]
    for p in [r,1-r]:
        for i,j,det in it.product([-1,1],repeat=3):
            c,s=i*math.sqrt(p),j*math.sqrt(1-p)
            Q=np.array([[c,s],[-det*s,det*c]])
            M=np.zeros((5,5))
            M[0,1]=M[2,3]=M[3,4]=1
            M[np.ix_([1,4],[0,2])]=Q
            assert np.allclose(M.T@M,np.eye(5))
            z=np.linalg.eigvals(M)
            assert max(abs(z**5-Q[0,0]*z**3-Q[1,1]*z**2+det))<1e-11
            f=sorted(abs(np.angle(z)))
            rows.append([p,i,j,det,*f])
    smallest=min(x for row in rows for x in row[4:] if x>1e-12)
    assert len(rows)==16 and .271<smallest<.272
    with (out/'two_paths.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['diagonal_probability','diagonal_sign','off_diagonal_sign','determinant',
                    'abs_angle_1','abs_angle_2','abs_angle_3','abs_angle_4','abs_angle_5'])
        w.writerows(rows)
    print('Two delay paths at equal shares, 16 real sign/assignment cases')
    print('Smallest nonzero single-step eigenangle in radians',smallest)

def through_zero():
    # Stitch blocks [a,1-a,1,0,1] in every possible pair on a rational
    # grid. The scalar local relation allows all such joins. Demanding
    # that the star product close on EVERY shifted window is extra.
    joins=closed=0
    for i,j in it.product(range(1,51),repeat=2):
        a,b=i/51,j/51
        x=np.array([a,1-a,1.,0.,1.,b,1-b,1.,0.,1.])
        assert np.max(abs(x+np.roll(x,1)*np.roll(x,-1)-1))<1e-12
        joins+=1
        ok=all(np.linalg.norm(transport(x[k:k+5],2)[0]-I3)<1e-12 for k in range(5))
        assert ok==(i==j)
        closed+=int(ok)
    print('Scalar joins',joins,'all shifted windows close',closed)


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions are required.')
    folder=Path(tempfile.mkdtemp(prefix='urt_returns_'))
    first_return()
    two_path_control(folder)
    through_zero()
    scan(folder)
    d4_test()
    precision_test(folder)
    print('Tables written to',folder)
