# Reuse exact word geometry and projector; skip numerical diagnostics after marker.
from pathlib import Path
exec(Path(__file__).with_name('word_projection.py').read_text().split('# Q161 raw')[0])
rt=s.sqrt(5);phi=(1+rt)/2
V=s.Matrix([(0,a,b*phi) for a,b in product((-1,1),repeat=2)]+[(a,b*phi,0) for a,b in product((-1,1),repeat=2)]+[(a*phi,0,b) for a,b in product((-1,1),repeat=2)]);Vp=V.xreplace({rt:-rt})
sm=lambda A:A.applyfunc(s.simplify)
assert sm(V.T*Vp)==s.zeros(3)
C=s.Matrix(20,12,lambda i,j:int(j in faces[i]));L=s.Matrix(20,20,lambda i,j:3 if i==j else -int(len(set(faces[i])&set(faces[j]))==2));Ph=s.eye(20)-C*(C.T*C).inv()*C.T;P3=Ph*(5*s.eye(20)-L)/2;P5=Ph*(L-3*s.eye(20))/2;K=C.T*P3.multiply_elementwise(P5)*C
if sm(K*V-(5-2*rt)/15*V)==s.zeros(12,3):Vl,Vh=V,Vp
else:Vl,Vh=Vp,V
assert sm(K*Vl-(5-2*rt)/15*Vl)==s.zeros(12,3)
assert sm(K*Vh-(5+2*rt)/15*Vh)==s.zeros(12,3)
O=[];centres=[sum([V.row(k) for k in f],s.zeros(1,3)) for f in faces];W=s.zeros(20)
for i0,f in enumerate(faces):
 i1,j1,k1=f
 if s.sign(s.simplify(s.Matrix.vstack(V.row(i1),V.row(j1),V.row(k1)).det()))<0:j1,k1=k1,j1
 m=s.zeros(12)
 for a1,b1 in ((i1,j1),(j1,k1),(k1,i1)):m[a1,b1]=1;m[b1,a1]=-1
 O.append(m)
 for j0,g in enumerate(faces):
  val=s.simplify(sum(V.row(k).dot(centres[i0].cross(centres[j0])) for k in set(f)&set(g)));W[i0,j0]=s.sign(val)
assert W*W==-15*Ph
opp=s.Matrix(12,12,lambda i,j:int(sm(V.row(i)+V.row(j))==s.zeros(1,3)));Pl=sm(V*(V.T*V).inv()*V.T)+(s.eye(12)+opp)/2-s.ones(12)/12
T=[sm(Vl.T*o*Vh/(4*rt)) for o in O];sf=[]
for word in words:
 h=sm(C*Pl*s.Matrix(word));sf.append(sm(h.multiply_elementwise(h)))
for label,state in [('single',a/s.sqrt(a.dot(a))),('edgepair',w)]:
 p=[k*k for k in state];f=sm(sum([q*h for q,h in zip(p,sf)],s.zeros(20,1)));Y5=sm(Vl.T*s.diag(*(C.T*f))*Vh/(4*rt));Y43=sm(sum([q*t for q,t in zip(P3*f,T)],s.zeros(3)));Y45=sm(sum([q*t for q,t in zip(W*P5*f,T)],s.zeros(3))/s.sqrt(15));print(label,'exact matrices',Y5,Y43,Y45)
 print(label,'exact norms',[s.simplify(s.trace(Y.T*Y)) for Y in (Y5,Y43,Y45)])
 Ya=Y5+Y43+s.I*Y45;Yb=Y5-s.I*Y43+Y45;Ha=sm(Ya*Ya.conjugate().T);Hb=sm(Yb*Yb.conjugate().T);comm=sm(Ha*Hb-Hb*Ha);det=s.simplify(comm.det());print(label,'exact determinant commutator',det,'approx',det.evalf(12));print(label,'char polys',s.factor(Ha.charpoly().as_expr()),s.factor(Hb.charpoly().as_expr()))
