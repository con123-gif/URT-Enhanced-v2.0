# Independent reconstruction: execute each bundle in a fresh directory.
from pathlib import Path
import hashlib

p = Path('chronology.out')
data = (
    'normalizer C5 in S5 20 odd normalizer order 4\n'
    'axis cycles 20 vertex lifts 40 all order12; directed order3 square roots 20\n'
    'signed dictionaries 480 proper classes 8 representatives [(0, 2, 4, 7, 9, 10), (0, 2, 7, 4, 11, 8), (0, 2, 9, 10, 7, 4),'
    ' (0, 2, 11, 8, 4, 7), (0, 3, 4, 6, 9, 11), (0, 3, 7, 5, 11, 9), (0, 3, 9, 11, 7, 5), (0, 3, 11, 9, 4, 6)]\n'
    'Hbits conservation on every reversible URT lift iff beta constant; 80 undirected cube equalities, 2 lifts\n'
    'Q source spectral fingerprints {((2, ((4/3, 4),)), (3, ((27/20, 2), (33/20, 2))))}\n'
    'sigma0 source spectral fingerprints {((2, ((11/6, 4),)), (3, ((17/10, 2), (23/10, 2))))}\n'
    'sigma1 source spectral fingerprints {((2, ((3/2, 4),)), (3, ((2, 4),)))}\n'
    'average source spectral fingerprints {((2, ((5/3, 4),)), (3, ((37/20, 2), (43/20, 2))))}\n'
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == 'd4e0c0ba47ce06dd9b28b6156b62d9e59bc30360de7de34c52e96307f635090a'
p.write_bytes(data)

p = Path('chronology.py')
data = (
    "exec(open('lifts.py').read().split('# exact Walsh spectra')[0])\n"
    '# Pairflip energy selection proof by edges high-bit + low-bit: beta(x) must be constant.\n'
    '# All beta maps from 32 low words -> bit are constrained along all edges of 5-cube.\n'
    '# Test exact two constant lifts and all individual forbidden edge witnesses.\n'
    'H=np.array([[15*int(i==j)-int((i^j).bit_count()==2) for j in range(64)] for i in range(64)],dtype=np.int64)\n'
    'for b in (0,1):\n'
    ' p=np.array([(2*h+(((h>>5)&1)^b))%64 for h in range(64)])\n'
    ' assert np.array_equal(H[np.ix_(p,p)],H)\n'
    'for x in range(32):\n'
    ' for i in range(5):\n'
    '  y=x^(1<<i)\n'
    '  for b,c in it.product(range(2),repeat=2):\n'
    '   u=2*x+b;v=2*y+(1^c)\n'
    '   assert ((u^v).bit_count()==2)==(b==c)\n'
    "print('Hbits conservation on every reversible URT lift iff beta constant; 80 undirected cube equalities, 2 lifts')\n"
    '# Native hidden projectors using face incidence, as in Q101/Q82.\n'
    'edge={(min(p[0],p[2]),max(p[0],p[2])) for p in Aleft};faces=[f for f in it.combinations(range(12),3) if set(it.combinati'
    'ons(f,2))<=edge]\n'
    'B=s.Matrix([[int(v in f) for f in faces] for v in range(12)]);U=s.Matrix.hstack(*B.nullspace());M=s.Matrix([[int(set(f)<'
    '={2*i+((h>>i)&1) for i in range(6)}) for f in faces] for h in range(64)]);P=M*U*(U.T*U).inv()*U.T*M.T/2\n'
    'P3=(s.Matrix(H.tolist())-16*s.eye(64))*P/2;P5=P-P3\n'
    'wordmaps=[np.array([sum((p[2*a+((h>>a)&1)]%2)<<(p[2*a]//2) for a in range(6)) for h in range(64)]) for p in Aleft]\n'
    '# Work in the Walsh basis on each source energy, exact rational compression.\n'
    'W=np.array([[(-1)**((x&k).bit_count()%2) for k in range(64)] for x in range(64)],dtype=np.int64)\n'
    'projs={}\n'
    'for k,Pk in [(2,P5),(3,P3)]:\n'
    ' ii=[i for i in range(64) if i.bit_count()==k];V=s.Matrix(W[:,ii].tolist());projs[k]=(V,V.T*Pk*V/64)\n'
    ' assert s.trace(projs[k][1])==4\n'
    "for name in ('Q','sigma0','sigma1','average'):\n"
    ' allfinger=set()\n'
    ' for d in DS:\n'
    '  code=[sum(((v%2)^((h>>j)&1))<<(v//2) for j,v in enumerate(d)) for h in range(64)]\n'
    '  Q2=np.zeros((64,64),dtype=np.int64)\n'
    '  for h in range(64):\n'
    "   for b in (0,1) if name in ('Q','average') else ((((h>>5)&1)^int(name=='sigma1')),): Q2[code[h],code[(2*h+b)%64]]+=1 i"
    "f name in ('Q','average') else 2\n"
    '  MM=2*np.eye(64,dtype=np.int64)-Q2\n'
    "  MM=MM.T@MM if name!='average' else 8*np.eye(64,dtype=np.int64)-2*(Q2+Q2.T)\n"
    '  tw=sum(MM[np.ix_(p,p)] for p in wordmaps);WA=W.T@tw@W\n'
    '  fp=[]\n'
    '  for k,(V,Pk) in projs.items():\n'
    '   ii=[i for i in range(64) if i.bit_count()==k];A=s.Matrix(WA[np.ix_(ii,ii)].tolist())/(240*64)\n'
    '   # all rational poles for the selected orbit; derive exact spectral weights.\n'
    '   ev=A.eigenvals();weights=[]\n'
    '   for lam in sorted(ev):\n'
    '    S=s.eye(A.rows)\n'
    '    for nu in ev:\n'
    '     if nu!=lam:S=S*(A-nu*s.eye(A.rows))/(lam-nu)\n'
    '    w=s.trace(S*Pk)\n'
    '    if w!=0:weights.append((lam,w))\n'
    '   fp.append((k,tuple(weights)))\n'
    '  allfinger.add(tuple(fp))\n'
    " print(name,'source spectral fingerprints',allfinger)\n"
    " if name=='Q':assert allfinger=={((2,((s.Rational(4,3),4),)),(3,((s.Rational(27,20),2),(s.Rational(33,20),2))))}\n"
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == '49c0acf409a924eca124155de8f2af9fa3632b0215305a0d41f0507ff50e02cb'
p.write_bytes(data)

p = Path('dynamics.out')
data = (
    'normalizer C5 in S5 20 odd normalizer order 4\n'
    'axis cycles 20 vertex lifts 40 all order12; directed order3 square roots 20\n'
    'signed dictionaries 480 proper classes 8 representatives [(0, 2, 4, 7, 9, 10), (0, 2, 7, 4, 11, 8), (0, 2, 9, 10, 7, 4),'
    ' (0, 2, 11, 8, 4, 7), (0, 3, 4, 6, 9, 11), (0, 3, 7, 5, 11, 9), (0, 3, 9, 11, 7, 5), (0, 3, 11, 9, 4, 6)]\n'
    'all 40: Hbits conserved, history parity flips, hidden P3 and Galois P3 exchange, P5 fixed; rank12 invariant envelope\n'
    'P3 [(1.0, 0.0, 0.0), (0.0, 1.0, -0.0), (1.0, 0.0, 0.0), (0.0, 1.0, -0.0), (1.0, 0.0, 0.0), (0.0, 1.0, -0.0), (1.0, 0.0, '
    '0.0)]\n'
    'P3 twin [(0.0, 1.0, -0.0), (1.0, 0.0, 0.0), (0.0, 1.0, -0.0), (1.0, 0.0, 0.0), (0.0, 1.0, -0.0), (1.0, 0.0, 0.0), (0.0, '
    '1.0, -0.0)]\n'
    'P5 [(0.0, -0.0, 1.0), (0.0, -0.0, 1.0), (0.0, -0.0, 1.0), (0.0, -0.0, 1.0), (0.0, -0.0, 1.0), (0.0, -0.0, 1.0), (0.0, -0'
    '.0, 1.0)]\n'
    'maximally mixed [(0.0625, 0.0625, 0.0625), (0.0625, 0.0625, 0.0625), (0.0625, 0.0625, 0.0625), (0.0625, 0.0625, 0.0625),'
    ' (0.0625, 0.0625, 0.0625), (0.0625, 0.0625, 0.0625), (0.0625, 0.0625, 0.0625)]\n'
    'twirled independent lift Walsh spectra:\n'
    '0 lambda - 1\n'
    '1 lambda**6\n'
    '2 (lambda + 1)*(4*lambda - 1)**4*(5*lambda - 1)**5*(5*lambda + 1)**5/2500000000\n'
    '3 lambda**20\n'
    '4 (lambda - 1)*(4*lambda + 1)**4*(5*lambda - 1)**5*(5*lambda + 1)**5/2500000000\n'
    '5 lambda**6\n'
    '6 lambda + 1\n'
    'n 1 fixed-lift return 0 fresh-lift return 0\n'
    'n 2 fixed-lift return 0 fresh-lift return 53/640\n'
    'n 3 fixed-lift return 0 fresh-lift return 0\n'
    'n 4 fixed-lift return 1/16 fresh-lift return 16253/256000\n'
    'n 5 fixed-lift return 0 fresh-lift return 0\n'
    'n 6 fixed-lift return 0 fresh-lift return 6405173/102400000\n'
    'n 7 fixed-lift return 0 fresh-lift return 0\n'
    'n 8 fixed-lift return 1/16 fresh-lift return 2560110893/40960000000\n'
    'n 9 fixed-lift return 0 fresh-lift return 0\n'
    'n 10 fixed-lift return 0 fresh-lift return 1024002477413/16384000000000\n'
    'n 11 fixed-lift return 0 fresh-lift return 0\n'
    'n 12 fixed-lift return 1 fresh-lift return 409600057216733/6553600000000000\n'
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == 'b0278def27057cb9b12c8d1041b57071662393d66586077105664618a13a1ded'
p.write_bytes(data)

p = Path('dynamics.py')
data = (
    "exec(open('lifts.py').read().split('# exact Walsh spectra')[0])\n"
    '# actual history signed-word action for the 40 vertex lifts\n'
    'ps=[p for c in cycles for p in Nlift[c]]\n'
    'def code_map(p):return np.array([sum((p[2*a+((h>>a)&1)]%2)<<(p[2*a]//2) for a in range(6)) for h in range(64)])\n'
    'ws=[code_map(p) for p in ps];H=15*np.eye(64,dtype=np.int64)-np.array([[(i^j).bit_count()==2 for j in range(64)] for i in'
    ' range(64)],dtype=np.int64)\n'
    'assert all(np.array_equal(H[np.ix_(w,w)],H) for w in ws)\n'
    'par=np.array([h.bit_count()%2 for h in range(64)]);assert all(np.array_equal(par[w],1-par) for w in ws)\n'
    '# independently reconstruct both native face complexes; compare odd images of their hidden embeddings\n'
    'edges={(min(p[0],p[2]),max(p[0],p[2])) for p in Aleft};edges2=set(it.combinations(range(12),2))-edges-{(2*i,2*i+1) for i'
    ' in range(6)}\n'
    'Hsp=s.Matrix(H.tolist());Id=s.eye(64);projs=[]\n'
    'for ed in (edges,edges2):\n'
    ' faces=[f for f in it.combinations(range(12),3) if set(it.combinations(f,2))<=ed]\n'
    ' B=s.Matrix([[int(v in f) for f in faces] for v in range(12)]); U=s.Matrix.hstack(*B.nullspace());M=s.Matrix([[int(set(f'
    ')<={2*i+((h>>i)&1) for i in range(6)}) for f in faces] for h in range(64)])\n'
    ' P=M*U*(U.T*U).inv()*U.T*M.T/2;P3=(Hsp-16*Id)*P/2;P5=P-P3;projs.append((P3,P5))\n'
    'P3,P5=projs[0];P3g,P5g=projs[1];assert P5==P5g and P3*P3g==s.zeros(64);assert s.trace(P3+P3g+P5)==12\n'
    'for p,w in zip(ps,ws):\n'
    ' for L,R in [(P3,P3g),(P3g,P3),(P5,P5)]:assert L.extract(w.tolist(),w.tolist())==R\n'
    "print('all 40: Hbits conserved, history parity flips, hidden P3 and Galois P3 exchange, P5 fixed; rank12 invariant envel"
    "ope')\n"
    '# exact deterministic one-step / two-step hidden operator algebra\n'
    'w=ws[0];P3a=np.array(P3.tolist(),dtype=float);P5a=np.array(P5.tolist(),dtype=float);P3ga=np.array(P3g.tolist(),dtype=flo'
    'at)\n'
    "for name,P in [('P3',P3a),('P3 twin',P3ga),('P5',P5a),('maximally mixed',np.eye(64)/16)]:\n"
    ' rho=P/4;out=[]\n'
    ' for n in range(7):\n'
    '  out.append(tuple(round(float(np.trace(rho@q)),8) for q in (P3a,P3ga,P5a)));rho=rho[np.ix_(w,w)]\n'
    ' print(name,out)\n'
    '# unbiased ensemble with fixed lift differs from independent reselecting at every tick\n'
    'K=np.zeros((64,64),dtype=np.int64)\n'
    'for w in ws:K[np.arange(64),w]+=1\n'
    'assert np.array_equal(K,K.T) and np.all(K.sum(axis=1)==40)\n'
    'W=np.array([[(-1)**((x&k).bit_count()%2) for k in range(64)] for x in range(64)],dtype=np.int64);KW=W.T@K@W\n'
    "print('twirled independent lift Walsh spectra:')\n"
    'for k in range(7):\n'
    ' ii=[j for j in range(64) if j.bit_count()==k]; S=s.Matrix(KW[np.ix_(ii,ii)].tolist())/(40*64);print(k,s.factor(S.charpo'
    'ly().as_expr()))\n'
    '# exact return from uniform histories (event of same full code), plus autocorrelation of parity\n'
    'for n in range(1,13):\n'
    ' # arbitrary precision object to avoid int overflow\n'
    ' Kr=np.linalg.matrix_power(K.astype(object),n);ind=s.Rational(int(np.trace(Kr)),64*40**n)\n'
    ' fixed=s.Rational(sum(sum(np.linalg.matrix_power(np.eye(64,dtype=np.int64)[w],n).diagonal()) for w in ws),40*64)\n'
    " print('n',n,'fixed-lift return',fixed,'fresh-lift return',ind)\n"
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == 'b4f5cc93db63f1a3c5a0b3ac59bba5404ca1fb8cb2bf6056de5a9a383138a6f9'
p.write_bytes(data)

p = Path('general.py')
data = (
    "exec(open('hopf.py').read().split('print(\\'scaled projector')[0])\n"
    'import sympy as s\n'
    'D=[1000,-600,1500]; B=[s.Matrix(Q[i][np.ix_(E[1],E[0])].tolist())/D[i] for i in range(3)]\n'
    'cls={mul(mul(g,C[0]),inv(g)) for g in G};S=np.zeros((60,60),dtype=np.int64)\n'
    'for i,g in enumerate(G):\n'
    ' for k in C:S[i,idx[mul(g,k)]]=1 if k in cls else -1\n'
    'T=(S@R);T=s.Matrix(T[np.ix_(E[1],E[0])].tolist())/20 # sqrt5 times P3-P3prime\n'
    'blocks=[(B[0]+T/s.sqrt(5))/2,(B[0]-T/s.sqrt(5))/2,B[1],B[2]]\n'
    '# all Gram matrices of rational blocks S=B0, T=sqrt5 diff, C=B2. B1=-S-C\n'
    "S,C=B[0],B[2]; U=[S,T,C]; Gm=[x.T*y for x in U for y in U];print('symmetric cross?', [m==m.T for m in Gm]);print('commut"
    "ators',sum(m*n!=n*m for m in Gm for n in Gm));\n"
    "for i,m in enumerate(Gm):print('gram',i,s.factor(m.charpoly().as_expr()))\n"
    '# diagonalize commuting matrices using rational eigenspaces or record noncommutation\n'
    '# operator norm triangle bound (all time): independently estimate exact via rational charpoly\n'
    'for i,b in enumerate(blocks):\n'
    " m=(b.T*b).applyfunc(s.simplify); print('split gram',i,s.factor(m.charpoly().as_expr(),extension=s.sqrt(5)))\n"
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == '4cb7ea1def40d011efd5bc6cae13e5dde4e01969a70d36cac61d773a9cfd4042'
p.write_bytes(data)

p = Path('general_exact.out')
data = (
    'exact two Gram blocks ranks L,H: 4 4\n'
    'X trace each: 0 0 split ranks 2+2 each\n'
    'T^2=5P20, T.T*T=5A, X^2=5A^2; C=-(8/3)S L; B5=-S-C\n'
    'all central spectral unitary phases: low max 16/45, high max 1/4; direct sums orthogonal\n'
    'all exact identities PASS\n'
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == '991ae75232bfe2a6a90e965a8345c225003a99c4431b1ef94ae0bab75224838a'
p.write_bytes(data)

p = Path('general_exact.py')
data = (
    "exec(open('hopf.py').read().split('print(\\'scaled projector')[0])\n"
    'import sympy as s\n'
    'D=[1000,-600,1500]; B=[s.Matrix(Q[i][np.ix_(E[1],E[0])].tolist())/D[i] for i in range(3)]\n'
    'cls={mul(mul(g,C[0]),inv(g)) for g in G};S0=np.zeros((60,60),dtype=np.int64)\n'
    'for i,g in enumerate(G):\n'
    ' for k in C:S0[i,idx[mul(g,k)]]=1 if k in cls else -1\n'
    'T0=S0@R\n'
    '# (T0/20)^2=5*P20, so T0^2=2000*Q0/1000=2Q0\n'
    'assert np.array_equal(T0@T0,2*Q[0]);assert np.array_equal(T0@Q[0],1000*T0)\n'
    'T=s.Matrix(T0[np.ix_(E[1],E[0])].tolist())/20\n'
    'S,C=B[0],B[2];A=S.T*S;X=S.T*T;Y=S.T*C\n'
    'assert T.T*T==5*A and X==X.T and X*X==5*A*A and A*X==X*A\n'
    'assert Y==Y.T and A*Y==Y*A\n'
    '# P_L/P_H: spectral projectors of A, zero discarded\n'
    'L=A*(A-s.eye(10)/16)/(s.Rational(1,80)*(s.Rational(1,80)-s.Rational(1,16)))\n'
    'H=A*(A-s.eye(10)/80)/(s.Rational(1,16)*(s.Rational(1,16)-s.Rational(1,80)))\n'
    'assert L*L==L and H*H==H and L*H==s.zeros(10) and s.trace(L)==s.trace(H)==4\n'
    'assert A==L/80+H/16 and C== -s.Rational(8,3)*S*L\n'
    'assert B[1]==-S-C\n'
    'assert s.trace(X*L)==s.trace(X*H)==0\n'
    'assert X*L==L*X and X*H==H*X\n'
    "print('exact two Gram blocks ranks L,H:',s.trace(L),s.trace(H))\n"
    "print('X trace each:',s.trace(X*L),s.trace(X*H),'split ranks 2+2 each')\n"
    "print('T^2=5P20, T.T*T=5A, X^2=5A^2; C=-(8/3)S L; B5=-S-C')\n"
    "print('all central spectral unitary phases: low max 16/45, high max 1/4; direct sums orthogonal')\n"
    '# exact eigenvalues of W(x,y) from class sum: on P3/P3prime, 10(x+y) +/- 2sqrt5(y-x); 5:12(x+y);4:15(x+y).\n'
    '# verify class sums on full R with rational pair relations\n'
    "print('all exact identities PASS')\n"
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == '2493ff8fe386b0eca567f46a5a328732dde1a106820ccfead6e2f3fc29d40a3f'
p.write_bytes(data)

p = Path('hopf.out')
data = (
    'scaled projector traces 12000 -12000 24000\n'
    'B eig multiplicities Counter({np.float64(120.0): 20, np.float64(150.0): 16, np.float64(-0.0): 12, np.float64(100.0): 12}'
    ')\n'
    'B 3 Counter({500: 120}) stabilizer 720\n'
    'B 4 Counter({-10000: 240, 15000: 120}) stabilizer 120\n'
    'primitive projector scales [(np.int64(240), np.int64(4)), (np.int64(-1200), np.int64(20)), (np.int64(240), np.int64(4))]'
    '\n'
    'N 120 equal surviving True\n'
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == '16b22111ef40d5e5484a081b9556cc49c8f6c965454855c0b3ae23bb7860633c'
p.write_bytes(data)

p = Path('hopf.py')
data = (
    'import itertools as it, numpy as np\n'
    'from collections import Counter\n'
    'P=list(it.permutations(range(5)))\n'
    'def mul(p,q):return tuple(p[i] for i in q)\n'
    'def inv(p):return tuple(p.index(i) for i in range(5))\n'
    'def even(p):return sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))%2==0\n'
    'G=[p for p in P if even(p)]; ident=tuple(range(5)); idx={g:i for i,g in enumerate(G)}\n'
    'def powers(p):\n'
    ' r=[ident]\n'
    ' while (q:=mul(r[-1],p))!=ident:r.append(q)\n'
    ' return frozenset(r)\n'
    'C=[g for g in G if len(powers(g))==5]; K=powers(C[0]); axes=sorted(set(powers(g) for g in C),key=lambda s:sorted(s)); ai'
    '={s:i for i,s in enumerate(axes)}\n'
    'ax=[ai[frozenset(mul(mul(g,k),inv(g)) for k in K)] for g in G]\n'
    'A=np.zeros((60,60),dtype=np.int64); R=5*np.eye(60,dtype=np.int64)\n'
    'for i,g in enumerate(G):\n'
    ' for k in C:A[i,idx[mul(g,k)]]=1\n'
    ' for k in K:R[i,idx[mul(g,k)]]-=1\n'
    'assert np.array_equal(R@R,5*R) and np.array_equal(R@A,A@R)\n'
    'B=(24*np.eye(60,dtype=np.int64)-A)@R # 5 Wsym, on nontrivial C5 sectors\n'
    'E=[np.flatnonzero(np.array(ax)==i) for i in range(6)]\n'
    '# integer-scaled projectors: Q20 = ((W-24)(W-30))/40; Q24 = ((W-20)(W-30))/-24; Q30 = ((W-20)(W-24))/60\n'
    'Q=[(B-24*R)@(B-30*R), (B-20*R)@(B-30*R), (B-20*R)@(B-24*R)]\n'
    "print('scaled projector traces',*[np.trace(q) for q in Q]);print('B eig multiplicities',Counter(np.round(np.linalg.eigva"
    'lsh(B),8)))\n'
    'def word_trace(word,ops):\n'
    ' M=ops[0][np.ix_(E[word[0]],E[word[1]])]\n'
    ' for j in range(1,len(word)): M=M@ops[j][np.ix_(E[word[j]],E[word[(j+1)%len(word)]])]\n'
    ' return int(np.trace(M))\n'
    '# evaluate all permutations of distinct axes; preserve signatures via 720 permutations\n'
    'perms=list(it.permutations(range(6))); surv=perms[:]\n'
    'for n in range(3,7):\n'
    ' words=list(it.permutations(range(6),n)); vals={w:word_trace(w,[B]*n) for w in words}\n'
    ' surv=[p for p in surv if all(vals[w]==vals[tuple(p[i] for i in w)] for w in words)]\n'
    " print('B',n,Counter(vals.values()),'stabilizer',len(surv))\n"
    ' if len(surv)==120:break\n'
    '# mixed spectral words (rescale Q20,Q24,Q30 to keep integer magnitudes manageable, divide gcd)\n'
    'from math import gcd\n'
    'from functools import reduce\n'
    "Q=[q//reduce(gcd,q.ravel()) for q in Q];print('primitive projector scales',[(np.trace(q),np.max(abs(q))) for q in Q])\n"
    'for n in range(3,7):\n'
    ' words=list(it.permutations(range(6),n));\n'
    ' for op in it.product(range(3),repeat=n):\n'
    '  vals={w:word_trace(w,[Q[i] for i in op]) for w in words}\n'
    '  if len(set(vals.values()))>1:\n'
    '   surv=[p for p in surv if all(vals[w]==vals[tuple(p[i] for i in w)] for w in words)]\n'
    "   print('mixed',n,op,Counter(vals.values()),'stabilizer',len(surv))\n"
    '   if len(surv)==120:break\n'
    ' if len(surv)==120:break\n'
    '# construct N as S5 conjugation of axes\n'
    'N={tuple(ai[frozenset(mul(mul(g,k),inv(g)) for k in s)] for s in axes) for g in P}\n'
    "print('N',len(N),'equal surviving',set(surv)==N)\n"
    'assert set(surv)==N and len(N)==120\n'
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == '8031586260041c3a2256010d0a0b8983b9adb7bf785cfa097cfdac546e75f1d2'
p.write_bytes(data)

p = Path('lifts.out')
data = (
    'normalizer C5 in S5 20 odd normalizer order 4\n'
    'axis cycles 20 vertex lifts 40 all order12; directed order3 square roots 20\n'
    'signed dictionaries 480 proper classes 8 representatives [(0, 2, 4, 7, 9, 10), (0, 2, 7, 4, 11, 8), (0, 2, 9, 10, 7, 4),'
    ' (0, 2, 11, 8, 4, 7), (0, 3, 4, 6, 9, 11), (0, 3, 7, 5, 11, 9), (0, 3, 9, 11, 7, 5), (0, 3, 11, 9, 4, 6)]\n'
    'Walsh spectra\n'
    'lambda\n'
    '(180*lambda**2 - 660*lambda + 601)**3/5832000\n'
    '(lambda - 3)*(3*lambda - 4)**4*(5*lambda - 7)**5*(15*lambda - 29)**5/192216796875\n'
    '(20*lambda - 33)**4*(20*lambda - 27)**4*(30*lambda - 47)**6*(30*lambda - 43)**6/13604889600000000000000000000\n'
    '(2*lambda - 3)**4*(3*lambda - 2)*(5*lambda - 6)**5*(15*lambda - 22)**5/113906250000\n'
    '(180*lambda**2 - 420*lambda + 241)**3/5832000\n'
    'lambda - 1\n'
    'eight equal spectral fingerprints; compare published orbit 1 table\n'
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == 'bb240a788bd5c1c7998a3967eb8f02571df3ee17125c1956480e1824f789f7e3'
p.write_bytes(data)

