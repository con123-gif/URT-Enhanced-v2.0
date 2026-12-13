# Independent reconstruction: execute each bundle in a fresh directory.
from pathlib import Path
import hashlib

p = Path('selection.out')
data = (
    'normalizer C5 in S5 20 odd normalizer order 4\n'
    'axis cycles 20 vertex lifts 40 all order12; directed order3 square roots 20\n'
    'signed dictionaries 480 proper classes 8 representatives [(0, 2, 4, 7, 9, 10), (0, 2, 7, 4, 11, 8), (0, 2, 9, 10, 7, 4),'
    ' (0, 2, 11, 8, 4, 7), (0, 3, 4, 6, 9, 11), (0, 3, 7, 5, 11, 9), (0, 3, 9, 11, 7, 5), (0, 3, 11, 9, 4, 6)]\n'
    'Q64 direct exact enumeration matches lift-generated set of all eight classes, sigma1 unique\n'
    'likelihood max 42391158275216203514294433201/6758214190822850560000000000000000000000 runner-up ratio 1906108281/4194304'
    '00 4.544516279697418\n'
    'hidden ranks 8,4,4; odd lift preserves? False False True\n'
    'cross traces 4 0 4\n'
    'face count pairs {(np.int64(4), np.int64(1)): 20, (np.int64(1), np.int64(4)): 20, (np.int64(0), np.int64(5)): 12, (np.in'
    't64(5), np.int64(0)): 12}\n'
    'hidden ranks 8,4,4; odd lift preserves? False False True\n'
    'cross traces 4 0 4\n'
    'face count pairs {(np.int64(1), np.int64(4)): 20, (np.int64(4), np.int64(1)): 20, (np.int64(5), np.int64(0)): 12, (np.in'
    't64(0), np.int64(5)): 12}\n'
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == 'b02c8e796daddec041e62e47d564fb6f3f077adb1489262a96d7e10fe86f22af'
p.write_bytes(data)

p = Path('selection.py')
data = (
    "exec(open('lifts.py').read().split('# exact Walsh spectra')[0])\n"
    'from fractions import Fraction as F\n'
    'from functools import reduce\n'
    'from math import prod\n'
    '# Enumerate 46080 raw dictionaries as orbits under the actual 60-element action\n'
    'remaining={tuple(2*a+b for a,b in zip(order,signs)) for order in it.permutations(range(6)) for signs in it.product(range'
    '(2),repeat=6)}\n'
    'allD=[]\n'
    'while remaining:\n'
    ' d=min(remaining);orbit={tuple(p[i] for i in d) for p in Aleft};assert len(orbit)==60;remaining-=orbit;allD.append(d)\n'
    'assert len(allD)==768\n'
    'wordmaps=[np.array([sum((p[2*a+((h>>a)&1)]%2)<<(p[2*a]//2) for a in range(6)) for h in range(64)]) for p in Aleft]\n'
    'Q2=np.zeros((64,64),dtype=np.int64)\n'
    'for h in range(64):\n'
    ' for b in (0,1):Q2[h,(2*h+b)%64]=1\n'
    'maxval=F(0); win=[];second=F(0)\n'
    'for d in allD:\n'
    ' codes=np.array([sum(((v%2)^((h>>j)&1))<<(v//2) for j,v in enumerate(d)) for h in range(64)])\n'
    ' i=np.argsort(codes);Qd=Q2[np.ix_(i,i)]; S0=sum(Qd[np.ix_(p,p)] for p in wordmaps)[np.ix_(codes,codes)]\n'
    ' factors=[];beta=[];tie=0\n'
    ' for x in range(32):\n'
    '  den=int(S0[x,2*x]+S0[x,2*x+1])*int(S0[x+32,2*x]+S0[x+32,2*x+1]);vals=[F(int(S0[x,2*x+b])*int(S0[x+32,2*x+1-b]),den) fo'
    'r b in (0,1)];factors.append(max(vals));beta.append(int(vals[1]>vals[0]));tie+=vals[0]==vals[1]\n'
    ' val=prod(factors)\n'
    ' if val>maxval:second=maxval;maxval=val;win=[(d,beta,tie)]\n'
    ' elif val==maxval:win.append((d,beta,tie))\n'
    ' elif val>second:second=val\n'
    'assert {d for d,_,_ in win}==set(DS) and all(b==[1]*32 and t==0 for _,b,t in win)\n'
    "print('Q64 direct exact enumeration matches lift-generated set of all eight classes, sigma1 unique')\n"
    "print('likelihood max',maxval,'runner-up ratio',maxval/second, float(maxval/second))\n"
    '# Rebuild either of the two A5-invariant icosahedron edge systems; Galois odd lifts exchange them.\n'
    'edge={(min(p[0],p[2]),max(p[0],p[2])) for p in Aleft};allpairs=set(it.combinations(range(12),2));antipodes={(2*i,2*i+1) '
    'for i in range(6)};edge2=allpairs-edge-antipodes\n'
    'assert len(edge)==len(edge2)==30\n'
    'for ed in (edge,edge2):\n'
    ' faces=[f for f in it.combinations(range(12),3) if set(it.combinations(f,2))<=ed];assert len(faces)==20\n'
    ' M=np.array([[int(set(f)<={2*i+((h>>i)&1) for i in range(6)}) for f in faces] for h in range(64)],dtype=np.int64)\n'
    ' # native hidden projection: im face source, split with Hbits=0,10,16,18. Need isolate hidden 4 via face null of vertex-'
    'face incidence.\n'
    ' B=np.array([[int(v in f) for f in faces] for v in range(12)],dtype=np.int64)\n'
    ' ker=s.Matrix(B.tolist()).nullspace();U=s.Matrix.hstack(*ker);Qh=U*(U.T*U).inv()*U.T\n'
    ' M0=s.Matrix(M.tolist());Ph=M0*Qh*M0.T/2;assert Ph*Ph==Ph and s.trace(Ph)==8\n'
    ' Hbits=s.Matrix([[15*int(a==b)-int((a^b).bit_count()==2) for b in range(64)] for a in range(64)])\n'
    ' Ph18=(Hbits-16*s.eye(64))*Ph/2;Ph16=Ph-Ph18\n'
    ' assert Ph18*Ph18==Ph18 and Ph16*Ph16==Ph16 and s.trace(Ph18)==s.trace(Ph16)==4\n'
    ' p=next(iter(Nlift[next(iter(cycles))]));pmap=np.array([sum((p[2*a+((h>>a)&1)]%2)<<(p[2*a]//2) for a in range(6)) for h '
    'in range(64)])\n'
    ' P=np.array(Ph.tolist(),dtype=object);P18=np.array(Ph18.tolist(),dtype=object);P16=np.array(Ph16.tolist(),dtype=object)\n'
    " print('hidden ranks 8,4,4; odd lift preserves?',*[np.array_equal(x[np.ix_(pmap,pmap)],x) for x in (P,P18,P16)])\n"
    " print('cross traces',*[s.trace(s.Matrix(x[np.ix_(pmap,pmap)].tolist())*s.Matrix(x.tolist())) for x in (P,P18,P16)])\n"
    " print('face count pairs',dict(Counter(zip(M.sum(axis=1),M.sum(axis=1)[pmap]))))\n"
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == '640b78e2a15aebcccdf30f5a388b87cb3db6135509ed3e6eb664940f2269e856'
p.write_bytes(data)

p = Path('symmetry_check.out')
data = (
    'normalizer C5 in S5 20 odd normalizer order 4\n'
    'axis cycles 20 vertex lifts 40 all order12; directed order3 square roots 20\n'
    'signed dictionaries 480 proper classes 8 representatives [(0, 2, 4, 7, 9, 10), (0, 2, 7, 4, 11, 8), (0, 2, 9, 10, 7, 4),'
    ' (0, 2, 11, 8, 4, 7), (0, 3, 4, 6, 9, 11), (0, 3, 7, 5, 11, 9), (0, 3, 9, 11, 7, 5), (0, 3, 11, 9, 4, 6)]\n'
    '240 explicit regular-space lifts commute with Wsym and map axis projectors; N lower bound\n'
    'axis centralizer of A5 is trivial\n'
    'H64 cycle sizes [4, 12, 12, 12, 12, 12]\n'
    '24 golden cycles mod 1 = 0.1671842700025236\n'
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == '1743ba88d374b154bdffcf2683ccce27572cfb24f49a99ad8874009418397a31'
p.write_bytes(data)

p = Path('symmetry_check.py')
data = (
    "exec(open('lifts.py').read().split('# exact Walsh spectra')[0])\n"
    '# The full S5 action on 60 quotient group elements lifts via right normalizer.\n'
    '# Exact lower bound on Galois-symmetric kinetic normalizer, including projectors.\n'
    'for g in P:\n'
    ' for j in range(4):\n'
    '  if j%2==int(even(g)):continue\n'
    '  a=ident\n'
    '  for _ in range(j):a=mul(a,inv(n))\n'
    '  perm=[idx[mul(mul(g,x),a)] for x in G]\n'
    '  assert np.array_equal(R[np.ix_(perm,perm)],R)\n'
    '  assert np.array_equal(B[np.ix_(perm,perm)],B)\n'
    "print('240 explicit regular-space lifts commute with Wsym and map axis projectors; N lower bound')\n"
    '# A5 symmetry of time-independent central Hamiltonian: any axis permutation must commute with all A5 axis permutations.\n'
    'Aaxes={tuple(p[2*i]//2 for i in range(6)) for p in Aleft}\n'
    'comm=[p for p in it.permutations(range(6)) if all(mul(p,g)==mul(g,p) for g in Aaxes)]\n'
    "assert comm==[tuple(range(6))];print('axis centralizer of A5 is trivial')\n"
    '# One representative exact cycle census of H64 and phase closure.\n'
    'p=next(iter(Nlift[next(iter(cycles))]));w=tuple(sum((p[2*a+((h>>a)&1)]%2)<<(p[2*a]//2) for a in range(6)) for h in range'
    '(64))\n'
    'rem=set(range(64));lens=[]\n'
    'while rem:\n'
    ' h=min(rem);o=[h];x=w[h]\n'
    ' while x!=h:o.append(x);x=w[x]\n'
    ' lens.append(len(o));rem-=set(o)\n'
    "assert sorted(lens)==[4]+[12]*5;print('H64 cycle sizes',sorted(lens))\n"
    '# The golden phase per 24 exact clock ticks is irrational in units of 2pi.\n'
    "print('24 golden cycles mod 1 =',s.N(24/((1+s.sqrt(5))/2)**2-s.floor(24/((1+s.sqrt(5))/2)**2),16))\n"
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == '8bb4b36c177d6bb70452544dc50719838876fccf82eb5d4085cba3a52c7d632e'
p.write_bytes(data)

p = Path('transfer.out')
data = (
    'ranks [12, 20, 16]\n'
    'b= 0 trace coefficient matrix [[Fraction(1, 16), Fraction(5, 48), Fraction(1, 12)], [Fraction(5, 48), Fraction(25, 144),'
    ' Fraction(5, 36)], [Fraction(1, 12), Fraction(5, 36), Fraction(1, 9)]]\n'
    'p(z) (96*z**5 - 80*z**3 + 15*z**2 + 5)/36 derivative 5*z*(16*z**3 - 8*z + 1)/6\n'
    'critical isolation [-1, 1, ((-882417/1156747, -1447427/1897410), 1), ((0, 0), 1), ((202247/1563854, 182677/1412531), 1),'
    ' ((845993/1335390, 477218/753283), 1)]\n'
    'extrema [(0.6335175491806829, 0.013217210533004509), (-1, 0.1111111111111111), (0.0, 0.1388888888888889), (0.12932601125'
    '207638, 0.14114752151789245), (-0.7628435604327592, 0.6789686012824365), (1, 1.0)]\n'
    'b= 1 trace coefficient matrix [[Fraction(3, 80), Fraction(-1, 48), Fraction(-1, 60)], [Fraction(-1, 48), Fraction(7, 144'
    '), Fraction(-1, 36)], [Fraction(-1, 60), Fraction(-1, 36), Fraction(2, 45)]]\n'
    'p(z) -(z - 1)*(96*z**4 + 96*z**3 + 16*z**2 + 31*z + 31)/180 derivative -z*(16*z**3 - 8*z + 1)/6\n'
    'critical isolation [-1, 1, ((-882417/1156747, -1447427/1897410), 1), ((0, 0), 1), ((202247/1563854, 182677/1412531), 1),'
    ' ((845993/1335390, 477218/753283), 1)]\n'
    'extrema [(1, 0.0), (-0.7628435604327592, 0.0642062797435127), (0.12932601125207638, 0.17177049569642153), (0.0, 0.172222'
    '22222222222), (-1, 0.17777777777777778), (0.6335175491806829, 0.19735655789339906)]\n'
    't 0 singulars2 [0. 0. 0. 0. 0. 0. 0. 0.]\n'
    't 0.1 singulars2 [0.04676454 0.04676454 0.04676454 0.04676454 0.00986738 0.00986738\n'
    ' 0.00986738 0.00986738]\n'
    't 0.5 singulars2 [0.20986001 0.20986001 0.20986001 0.20986001 0.17701835 0.17701835\n'
    ' 0.17701835 0.17701835]\n'
    't 1 singulars2 [0.20670545 0.20670545 0.20670545 0.20670545 0.05812847 0.05812847\n'
    ' 0.05812847 0.05812847]\n'
    't 1.5707963267948966 singulars2 [0.35555556 0.35555556 0.35555556 0.35555556 0.         0.\n'
    ' 0.         0.        ]\n'
    't 3.141592653589793 singulars2 [0. 0. 0. 0. 0. 0. 0. 0.]\n'
    'max pure diagnostic 1.5707963267948306 0.35555555555555574\n'
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == 'a07d6c3ee30ab10e5406954fc07d1a8d07add4b0b7500e6211a7a971ee5b5273'
p.write_bytes(data)

p = Path('transfer.py')
data = (
    "exec(open('hopf.py').read().split('print(\\'scaled projector')[0])\n"
    'import sympy as s\n'
    'from fractions import Fraction as F\n'
    '# normalized P_i on the 48-space embedded in 60-d ambient. Q computed from 5W and 5P\n'
    'D=[1000,-600,1500]\n'
    'for i in range(3):assert np.array_equal(Q[i]@Q[i],D[i]*Q[i])\n'
    'assert np.array_equal(sum(Q[i]*(3000//D[i]) for i in range(3)),600*R)\n'
    '# D has negative sign for Q24 but P is positive\n'
    "energies=[20,24,30]; print('ranks',[int(np.trace(Q[i]))//D[i] for i in range(3)])\n"
    'for b in (0,1):\n'
    ' coeff=[[F(int(np.trace(Q[i][np.ix_(E[0],E[b])]@Q[j][np.ix_(E[b],E[0])])),8*D[i]*D[j]) for j in range(3)] for i in range'
    '(3)]\n'
    " print('b=',b,'trace coefficient matrix',coeff)\n"
    " z=s.symbols('z');p=sum(s.Rational(coeff[i][i]) for i in range(3))+2*sum(s.Rational(coeff[i][j])*s.chebyshevt((energies["
    "j]-energies[i])//2,z) for i in range(3) for j in range(i+1,3));print('p(z)',s.factor(p),'derivative',s.factor(s.diff(p,z"
    ')))\n'
    ' pts=[-1,1]+[r for r in s.polys.polytools.intervals(s.diff(p,z),eps=s.Rational(1,10**12)) if -1<float(r[0][0])<1];print('
    "'critical isolation',pts)\n"
    ' roots=s.nroots(s.diff(p,z));cand=[(-1,float(p.subs(z,-1))),(1,float(p.subs(z,1)))]+[(float(r),float(p.subs(z,r))) for r'
    " in roots if abs(s.im(r))<1e-12 and -1<float(s.re(r))<1];print('extrema',sorted(cand,key=lambda q:q[1]))\n"
    '# scan pure state strongest transfer with projected U\n'
    'Ps=[Q[i]/D[i] for i in range(3)]\n'
    '# choose initial states in projected axis: eigenvectors of R local block\n'
    '_,V=np.linalg.eigh(R[np.ix_(E[0],E[0])]);V=V[:,-8:]\n'
    '_,Vb=np.linalg.eigh(R[np.ix_(E[1],E[1])]);Vb=Vb[:,-8:]\n'
    'blocks=[Vb.T@p[np.ix_(E[1],E[0])]@V for p in Ps]\n'
    'for t in [0,.1,.5,1,np.pi/2,np.pi]:\n'
    " U=sum(np.exp(-1j*t*en)*b for en,b in zip(energies,blocks)); print('t',t,'singulars2',np.round(np.linalg.svd(U,compute_u"
    'v=False)**2,10))\n'
    'from scipy.optimize import minimize_scalar\n'
    'f=lambda t: np.linalg.svd(sum(np.exp(-1j*t*en)*b for en,b in zip(energies,blocks)),compute_uv=False)[0]**2\n'
    'T=np.linspace(0,np.pi,4001);v=np.array([f(t) for t in T]);peaks=[i for i in range(1,len(T)-1) if v[i]>v[i-1] and v[i]>v['
    "i+1]];m=max((minimize_scalar(lambda t:-f(t),bounds=(T[i-1],T[i+1]),method='bounded') for i in peaks),key=lambda r:-r.fun"
    ");print('max pure diagnostic',m.x,-m.fun)\n"
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == 'c16902f148e22099ce12a818fb3fb1d7ec9b4517d2d8f3e2403adcdbbe85938e'
p.write_bytes(data)

p = Path('weighted.out')
data = (
    'cubic signatures [((-1750, 0, 2250, 0), 60), ((0, 2250, 0, -1750), 60)]\n'
    'difference factored -250*(x - y)*(7*x**2 + 16*x*y + 7*y**2)\n'
    'polys unscaled [-2*x*(7*x**2 - 9*y**2), 2*y*(9*x**2 - 7*y**2)]\n'
    'generic stabilizer 60\n'
    'squared distances 3/2 - sqrt(5)/2 sqrt(5)/2 + 3/2 ratio 3*sqrt(5)/2 + 7/2\n'
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == 'a0d3b3f90bc196806a891ebd8966f1a2943bc02e758f689e0b541211e83da966'
p.write_bytes(data)

p = Path('weighted.py')
data = (
    "exec(open('hopf.py').read().split('# integer-scaled projectors')[0])\n"
    'import sympy as s\n'
    'classes=[{mul(mul(g,C[0]),inv(g)) for g in G}];classes.append(set(C)-classes[0]);assert list(map(len,classes))==[12,12]\n'
    'Bs=[]\n'
    'for cls in classes:\n'
    ' a=np.zeros((60,60),dtype=np.int64)\n'
    ' for i,g in enumerate(G):\n'
    '  for k in cls:a[i,idx[mul(g,k)]]=1\n'
    ' Bs.append(-a@R)\n'
    '# offdiagonal blocks only, diagonal term immaterial\n'
    'from collections import defaultdict\n'
    "x,y=s.symbols('x y')\n"
    'vals=defaultdict(list)\n'
    'for w in it.permutations(range(6),3):\n'
    ' coeff=[0]*4\n'
    ' for op in it.product(range(2),repeat=3):\n'
    '  M=Bs[op[0]][np.ix_(E[w[0]],E[w[1]])]\n'
    '  for j in range(1,3):M=M@Bs[op[j]][np.ix_(E[w[j]],E[w[(j+1)%3]])]\n'
    '  coeff[sum(op)]+=int(np.trace(M))\n'
    ' vals[tuple(coeff)].append(w)\n'
    "print('cubic signatures',[(c,len(ws)) for c,ws in vals.items()]);assert len(vals)==2\n"
    "polys=[sum(s.Integer(c)*x**(3-j)*y**j for j,c in enumerate(cs)) for cs in vals];print('difference factored',s.factor(pol"
    "ys[0]-polys[1]));print('polys unscaled',[s.factor(p/125) for p in polys]);\n"
    'Aperms={tuple(ai[frozenset(mul(mul(g,k),inv(g)) for k in sub)] for sub in axes) for g in G}\n'
    'classes3=list(vals.values());pres=[p for p in it.permutations(range(6)) if {tuple(p[i] for i in w) for w in classes3[0]}'
    "==set(classes3[0])];assert set(pres)==Aperms;print('generic stabilizer',len(pres))\n"
    'assert s.factor((polys[0]-polys[1])**2-(-250*(x-y)*(7*x*x+16*x*y+7*y*y))**2)==0\n'
    '# Geometric principle: intrinsic squared chord lengths in unit quaternion reps of order 10\n'
    "phi=(1+s.sqrt(5))/2;d_short=s.simplify(2-phi);d_long=s.simplify(2+1/phi);print('squared distances',d_short,d_long,'ratio"
    "',s.simplify(d_long/d_short))\n"
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == '26391bd2f7bc083f010978673620e7575e8943c7c7e2a138ee2d5bebfd7eb08c'
p.write_bytes(data)

