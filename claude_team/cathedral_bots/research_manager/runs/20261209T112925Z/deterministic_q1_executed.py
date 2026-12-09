"""Uses exact_certification worker's published certificate.py (unaltered) and native nov7.py.
Run OPENBLAS_NUM_THREADS=1 python -u deterministic_q1.py nov7.py.
All eigenvectors are proposals; validate with outward-rounded interval residuals.
"""
from pathlib import Path
exec(Path(__file__).with_name('certificate.py').read_text())
# Covariance of the full 49 positive vertex modes, exact rank <=8.
Gcov=R(20,20)
for q,GG in zip(c,GsI): Gcov+=q*GG
# Compute a PSD square-root proposal from the actual floating source and free variances.
useidx=lam>1e-8;ls=lam[useidx];V=U[:,useidx];cf=1/(float(r2.mid)*np.sinh(2*np.arcsinh(np.sqrt(ls)/(2*np.sqrt(float(r2.mid))))));A=(B@V)*np.sqrt(cf);Gf=A@A.T
# Represent proposal S0 as a sum of nonnegative rank-one matrices, exactly PSD even with rounding.
ww,QQ=eigh(Gf);ss=[ir(np.sqrt(max(x,0))) for x in ww];Qq=im(QQ);S0=Qq*iv.diag(ss)*Qq.T
# Spectral norm <= Frobenius. For PSD X,Y, ||sqrt X-sqrt Y|| <= sqrt(||X-Y||), by operator monotonicity.
err=norm(S0*S0-Gcov);sn=norm(S0);# Frobenius larger than operator but safe.
# Better operator upper: ||Q||^2 <=1+||Q^TQ-I||_F.
specS=(1+norm(Qq.T*Qq-iv.eye(20)))*max(ss);specGroot=S(specS**2+err)
print('source covariance residual',err,'sqrt proposal norm',specS)
assert err.b<I('.002')
# Exact rational orthogonal basis for each P_s from independent projector columns.
# The chosen order is deterministic, no optimality claim; normalizing square roots interval.
allupper=[]
for j,p in enumerate(Ps):
 vecs=sp.GramSchmidt(p.columnspace(),orthonormal=False);assert len(vecs)==4
 for v0 in vecs:
  nn=sum(x*x for x in v0);v=[si(x)/S(si(nn)) for x in v0];assert abs(sum(x*x for x in v)-1).b<I('1e-30')
  # Approximate eigenvalues of A0 = S0 diag(v) S0, certify via polar residual.
  Ai=S0*iv.diag(v)*S0;Af=np.array([[float(Ai[i,j].mid) for j in range(20)] for i in range(20)]);ll,uu=eigh((Af+Af.T)/2);UU=im(uu);DD=iv.diag([ir(x) for x in ll]);ort=norm(UU.T*UU-iv.eye(20));res=norm(Ai*UU-UU*DD)
  assert ort.b<I('1e-10') and res.b<I('1e-10')
  # Uniform safe 1e-8 polar corrected eigenvalue enclosure for A0, using ||A0||<10.
  ae=max(abs(x).b for x in v)*(specS+specGroot)*S(err)+I('1e-8')
  lo=[max(I(0),(abs(ir(x))-ae).a) for x in ll]
  # Positive decreasing Laplace integrand f(x)=prod(1+4k x sigma²)^(-1/2), k=8/[4(1+d'_j)].
  kk=I(2)/(1+dp[j]);step=I('0.05');N=800;z=I(0);ee=iv.exp(-step);weight=1-ee;powee=I(1)
  for i in range(N):
   f=I(1)
   for x in lo:
    if x>0:f/=S(1+4*kk*step*i*x*x)
   z+=powee*weight*f;powee*=ee
  z+=powee;allupper.append(z);print('quartet',j,'eigenvalue error',ae,'scalar upper',z)
prod=iv.exp(sum(iv.ln(z) for z in allupper)/8)
# q1 outside one-vertex, hidden-vacuum free subspace: >=3 vertex or >=1 hidden and >=1 vertex.
# Recompute tmax and use interval upper bounds directly (the tmax interval encloses exact max).
cut=max((tmax**3).b,(tmax*up[1]).b);q1=F*(cut+(tmax-cut)*eta*prod)
print('deterministic Holder upper',prod,'charge1 eigenvalue upper',q1,'ground lower',lower,'gap lower',iv.ln(lower/q1))
assert q1.b<lower.a
print('ALL CHARGE ONE INTERVAL ASSERTIONS PASSED')
