from itertools import product
from random import Random
from sympy import Matrix, eye, zeros, diag, Rational
rng=Random(115)
def v(x,p):
    if not x: return float('inf')
    n,d=map(int,Rational(x).as_numer_denom());n=abs(n);r=0
    while n%p==0:n//=p;r+=1
    while d%p==0:d//=p;r-=1
    return r
def integral(X,p):return all(v(x,p)>=0 for x in X)
def frame(C,p):
    J,l=C.shape;B=C.copy();U=eye(J);W=eye(J)
    for j in range(l):
        i=min(range(j,J),key=lambda i:v(B[i,j],p));assert B[i,j]!=0
        B.row_swap(i,j);U.row_swap(i,j);W.col_swap(i,j)
        for k in range(j+1,J):
            c=B[k,j]/B[j,j];assert v(c,p)>=0
            B[k,:]=B[k,:]-c*B[j,:];U[k,:]=U[k,:]-c*U[j,:];W[:,j]=W[:,j]+c*W[:,k]
    F,A,S=W[:,:l],B[:l,:],U[:l,:]
    assert C==F*A and S*F==eye(l)
    return F,A,S
n=dict(contexts=0,columns=0,nontrivial_unit=0,offdiagonal_H=0,zero_w=0,empty_bad=0,rank_negative_controls=0)
for p,d,A0,trial in product((2,3,5),range(1,5),range(3),range(16)):
    a=p**A0;w=0 if trial%7==0 else p
    q=[0 if (e:=rng.randrange(A0+3))==A0+2 else p**e for i in range(d)]
    bad=[i for i,x in enumerate(q) if v(x,p)>A0];l=len(bad);J=d+l
    Q=eye(J)[:,:d];R=eye(J)[:d,:];I=eye(d)[:,bad];M=zeros(J,d);B=zeros(d,l)
    for i in range(d):
        if i in bad:
            j=bad.index(i); t=p**rng.randrange(A0+1)*rng.choice([k for k in (1,2,3,5,7) if k%p]);B[i,j]=Rational(a,t);M[d+j,i]=t
        else:M[i,i]=Rational(a,q[i])
    beta=Matrix.hstack(diag(*q),B);M+=a*w*Matrix(J,d,lambda i,j:rng.randint(-3,3))
    for _ in range(J):
        if J<2:break
        i,j=rng.sample(range(J),2);c=Rational(rng.randint(-3,3),next(k for k in (2,3,5,7) if k%p))
        Q[i,:]+=c*Q[j,:];M[i,:]+=c*M[j,:];R[:,j]-=c*R[:,i];beta[:,j]-=c*beta[:,i]
    assert R*Q==eye(d) and beta*Q==diag(*q)
    P=eye(J)-Q*R;C=P*M*I;K=I.T*beta;H=K*C/a
    assert integral(H,p) and all(v(x,p)>=1 for x in H-eye(l))
    h=H.det();assert v(h,p)==0
    F,A,S=frame(C,p);D=H.adjugate()*K if l else zeros(0,J)
    assert D*C==a*h*eye(l) and C*D*F==a*h*F and R*F==zeros(d,l)
    V=-w*I*D*F;U=R*M*V;G=h*F;L=Matrix.vstack(R,S*P/h)
    assert integral(G,p) and integral(L,p) and integral(U,p) and integral(V,p)
    assert Q*U-M*V==a*w*G and L*Matrix.hstack(Q,G)==eye(d+l)
    n['contexts']+=1;n['columns']+=l;n['nontrivial_unit']+=h not in (1,-1);n['offdiagonal_H']+=any(H[i,j]!=0 for i in range(l) for j in range(l) if i!=j);n['zero_w']+=w==0;n['empty_bad']+=l==0
for p in (2,3,5):
    # KC=aH but H is not a unit matrix. Collision identity alone does not give a split frame.
    F=Matrix([[0],[1]]);Q=Matrix([[1],[0]]);G=p*F
    assert v(Matrix.hstack(Q,G).det(),p)>0
    n['rank_negative_controls']+=1
print(n)
