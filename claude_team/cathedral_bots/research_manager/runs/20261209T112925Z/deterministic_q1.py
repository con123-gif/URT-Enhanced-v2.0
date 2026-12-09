"""Manager deterministic global-gap certificate extension.
Copy the worker's CHECKPOINT.py at commit db5ab8cfd7df4568f8fd6881539ee77b36a794b0
to certificate.py alongside this file. Obtain original NOV7 blob as nov7.py.
Run OPENBLAS_NUM_THREADS=1 python -u deterministic_q1.py nov7.py.
All eigenvectors are proposals; validate with outward-rounded interval residuals.
Conditional stripped Euclidean transfer, not physical gate closure.
"""
from pathlib import Path
exec(Path(__file__).with_name('certificate.py').read_text())
# Covariance of full 49 positive vertex modes, exact rank <=8.
Gcov=R(20,20)
for q,GG in zip(c,GsI): Gcov+=q*GG
useidx=lam>1e-8;ls=lam[useidx];V=U[:,useidx];cf=1/(float(r2.mid)*np.sinh(2*np.arcsinh(np.sqrt(ls)/(2*np.sqrt(float(r2.mid))))));A=(B@V)*np.sqrt(cf);Gf=A@A.T
# S0 is PSD by construction as a sum of nonnegative rank-one matrices.
ww,QQ=eigh(Gf);ss=[ir(np.sqrt(max(x,0))) for x in ww];Qq=im(QQ);S0=Qq*iv.diag(ss)*Qq.T
# For PSD X,Y, ||sqrt X-sqrt Y|| <= sqrt(||X-Y||), by operator monotonicity.
err=norm(S0*S0-Gcov);sn=norm(S0)
specS=(1+norm(Qq.T*Qq-iv.eye(20)))*max(ss);specGroot=S(specS**2+err)
print('source covariance residual',err,'sqrt proposal norm',specS)
assert err.b<I('.002')
allupper=[]
for j,p in enumerate(Ps):
 vecs=sp.GramSchmidt(p.columnspace(),orthonormal=False);assert len(vecs)==4
 for v0 in vecs:
  nn=sum(x*x for x in v0);v=[si(x)/S(si(nn)) for x in v0];assert abs(sum(x*x for x in v)-1).b<I('1e-30')
  Ai=S0*iv.diag(v)*S0;Af=np.array([[float(Ai[i,j].mid) for j in range(20)] for i in range(20)]);ll,uu=eigh((Af+Af.T)/2);UU=im(uu);DD=iv.diag([ir(x) for x in ll]);ort=norm(UU.T*UU-iv.eye(20));res=norm(Ai*UU-UU*DD)
  assert ort.b<I('1e-10') and res.b<I('1e-10')
  # Polar correction gives eigenvalue error <1e-8 since ||A0||<10.
  ae=max(abs(x).b for x in v)*(specS+specGroot)*S(err)+I('1e-8')
  lo=[max(I(0),(abs(ir(x))-ae).a) for x in ll]
  kk=I(2)/(1+dp[j]);step=I('0.05');N=800;z=I(0);ee=iv.exp(-step);weight=1-ee;powee=I(1)
  for i in range(N):
   f=I(1)
   for x in lo:
    if x>0:f/=S(1+4*kk*step*i*x*x)
   z+=powee*weight*f;powee*=ee
  z+=powee;allupper.append(z);print('quartet',j,'eigenvalue error',ae,'scalar upper',z)
prod=iv.exp(sum(iv.ln(z) for z in allupper)/8)
cut=max((tmax**3).b,(tmax*up[1]).b);q1=F*(cut+(tmax-cut)*eta*prod)
print('deterministic Holder upper',prod,'charge1 eigenvalue upper',q1,'ground lower',lower,'gap lower',iv.ln(lower/q1))
assert q1.b<lower.a
print('ALL CHARGE ONE INTERVAL ASSERTIONS PASSED')
