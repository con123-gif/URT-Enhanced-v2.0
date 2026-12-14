# Replay exact proof with additional complement gap, no floating eigensolver.
from pathlib import Path
p=Path(__file__).with_name('proof.py')
needle="  vals=(psdnull(Gram*FQ.from_sympy(L)-d),test(L*rc,rc),test(z0,r0))"
extra="""  Q=Gram*FQ.from_sympy(L)-d
  ker=Q.nullspace()
  if ker.shape[0]:
   W=(ker*Gram).nullspace().transpose()
  else: W=DomainMatrix.eye(len(cols),FQ).to_dense()
  Z=W.transpose()*(Gram*FQ.from_sympy(s.Integer(384))-d)*W
  assert Z==Z.transpose() and psdnull(Z)==0
  print('D complement bound strictly below 384',label,parity,'dim',W.shape[1],flush=True)
"""
code=p.read_text();assert code.count(needle)==1
exec(compile(code.replace(needle,extra+needle),str(p),'exec'))
