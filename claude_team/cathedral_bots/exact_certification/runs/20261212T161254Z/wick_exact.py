# run exact definitions without polynomial loop
from pathlib import Path
exec(Path(__file__).with_name('phase_exact.py').read_text().split('# Interpolate homogeneous')[0])
O=[dm(C*V[:,k]) for k in range(3)]
E=[dm(C*s.Matrix([V[i,(k+1)%3]*V[i,(k+2)%3] for i in range(12)])) for k in range(3)]
Z=dm(s.zeros(20))
M00=sum((x*x.transpose() for x in O),Z)
M11=sum((x*x.transpose() for x in E),Z)
M01=sum((x*y.transpose()+y*x.transpose() for x,y in zip(O,E)),Z)
M22=dm(q1*q1.T+q2*q2.T/3)
for label,ps,c in [('P5',p5,(2+s.sqrt(5))/3),('P3',p3,s.sqrt(5)-s.Rational(8,3))]:
    v=dm(q1+c*q2)
    T=polys(odd+even,v,ps)[1]; norm=(T.transpose()*T)[0,0].element
    print(label,'Wick coefficient along classical direction; rows M00,M01,M11,M22, columns a,b')
    for M in [M00,M01,M11,M22]:
        co=[]
        for u in [odd,even]:
            hdq=p*had(u,v)*F(2); W=had(p,M)
            w=ps*(had(g,M)*hdq+(had(u,g*W*v)+had(v,g*W*u))*F(2))
            ratio=(T.transpose()*w)[0,0].element/norm
            assert mat((w-T*ratio).transpose()*(w-T*ratio))[0,0]==0
            co.append(F.to_sympy(ratio))
        print(co)
