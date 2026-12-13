# Independent reconstruction: execute each bundle in a fresh directory.
from pathlib import Path
import hashlib

p = Path('lifts.py')
data = (
    "exec(open('hopf.py').read().split('# integer-scaled projectors')[0])\n"
    'import sympy as s\n'
    'def inv(p):return tuple(p.index(i) for i in range(len(p)))\n'
    'def powers(p):\n'
    ' e=tuple(range(len(p)));r=[e]\n'
    ' while (q:=mul(r[-1],p))!=e:r.append(q)\n'
    ' return frozenset(r)\n'
    '# vertices = twelve left cosets gK, paired by the normalizer coset. Fix labels per axis only for computation.\n'
    'cosets=sorted({tuple(sorted(mul(g,k) for k in K)) for g in G}); rep=[co[0] for co in cosets]\n'
    '# reorder axis-by-axis, so vertex labels 2a,2a+1\n'
    'cosets=sorted(cosets,key=lambda co:(ax[idx[co[0]]],co));rep=[co[0] for co in cosets]; vi={g:i for i,co in enumerate(cose'
    'ts) for g in co}\n'
    'assert [ax[idx[x]] for x in rep]==[i//2 for i in range(12)]\n'
    '# n normalizes K in S5; n odd multiplier order 4, n^2 even not in K\n'
    'NN=[g for g in P if frozenset(mul(mul(g,k),inv(g)) for k in K)==K];n=next(g for g in NN if not even(g) and len(powers(g)'
    ')==4)\n'
    'n2=mul(n,n);assert n2 not in K and even(n2)\n'
    "print('normalizer C5 in S5',len(NN),'odd normalizer order',len(powers(n)))\n"
    '# all lifts via xK -> g x n^{-j}K, j chosen same parity as g\n'
    'Nlift={};Aleft=[]\n'
    'for g in P:\n'
    ' for j in range(4):\n'
    '  if j%2==int(even(g)):continue\n'
    '  a=ident\n'
    '  for _ in range(j):a=mul(a,inv(n))\n'
    '  p=tuple(vi[mul(mul(g,x),a)] for x in rep)\n'
    '  assert sorted(p)==list(range(12))\n'
    '  axis=tuple(p[2*i]//2 for i in range(6));assert all(p[2*i+1]//2==axis[i] for i in range(6))\n'
    '  Nlift.setdefault(axis,set()).add(p)\n'
    '  if j==0:Aleft.append(p)\n'
    'assert len(Nlift)==120 and all(len(l)==2 for l in Nlift.values()) and len(Aleft)==60\n'
    '# all vertex lifts conjugate Aleft to itself, and are complete: centralizer size =2 by transitive A5/C5 action; Aut(A5)='
    'S5\n'
    'Sleft=set(Aleft);assert all(all(mul(mul(p,h),inv(p)) in Sleft for h in Aleft) for l in Nlift.values() for p in l)\n'
    'I=tuple(i^1 for i in range(12))\n'
    'cycles={c for c in Nlift if len(powers(c))==6 and not any(c[i]==i for i in range(6))}\n'
    'assert len(cycles)==20\n'
    'for c in cycles:\n'
    ' for p in Nlift[c]:assert len(powers(p))==12 and tuple(mul(mul(mul(p,p),mul(p,p)),mul(p,p)))==I\n'
    '# Order-3 rotations r: unique c order6 c^2=r, unique involution c^3, orienting source determines c.\n'
    'R3={a for a in Nlift if len(powers(a))==3};assert len(R3)==20\n'
    'for r in R3:\n'
    ' cs=[c for c in cycles if mul(c,c)==r];assert len(cs)==1\n'
    "print('axis cycles',len(cycles),'vertex lifts',sum(len(Nlift[c]) for c in cycles),'all order12; directed order3 square r"
    "oots',len(R3))\n"
    '# all ordered signed dictionaries from consecutive first six steps of lift, then quotient by A5\n'
    'D=set()\n'
    'for c in cycles:\n'
    ' for p in Nlift[c]:\n'
    '  for v in range(12):\n'
    '   d=[v]\n'
    '   for _ in range(5):d.append(p[d[-1]])\n'
    '   assert len({i//2 for i in d})==6 and p[d[-1]]==d[0]^1\n'
    '   D.add(tuple(d))\n'
    'canon=lambda d:min(tuple(p[i] for i in d) for p in Aleft)\n'
    "DS=sorted({canon(d) for d in D});print('signed dictionaries',len(D),'proper classes',len(DS),'representatives',DS)\n"
    'assert len(D)==480 and len(DS)==8\n'
    '# exact Walsh spectra for independently constructed Q chronological form\n'
    '# vertex p maps physical spin code of 64 histories\n'
    'wordmaps=[]\n'
    'for p in Aleft:\n'
    ' wordmaps.append(np.array([sum((p[2*a+((h>>a)&1)]%2)<<(p[2*a]//2) for a in range(6)) for h in range(64)]))\n'
    'W=np.array([[(-1)**((x&k).bit_count()%2) for k in range(64)] for x in range(64)],dtype=np.int64)\n'
    "lam=s.symbols('lambda')\n"
    'for d in DS:\n'
    ' codes=[sum(((v%2)^((h>>j)&1))<<(v//2) for j,v in enumerate(d)) for h in range(64)]\n'
    ' Q2=np.zeros((64,64),dtype=np.int64)\n'
    ' for h in range(64):\n'
    '  for b in (0,1):Q2[codes[h],codes[(2*h+b)%64]]=1\n'
    ' M=2*np.eye(64,dtype=np.int64)-Q2;M=M.T@M\n'
    ' tw=sum(M[np.ix_(p,p)] for p in wordmaps)\n'
    ' Abar=W.T@tw@W\n'
    ' polys=[]\n'
    ' for k in range(7):\n'
    '  inds=[i for i in range(64) if i.bit_count()==k];mat=s.Matrix(Abar[np.ix_(inds,inds)].tolist())/(240*64)\n'
    '  polys.append(s.factor(mat.charpoly(lam).as_expr()))\n'
    " if d==DS[0]: first=polys;print('Walsh spectra',*polys,sep='\\n')\n"
    ' else:assert polys==first\n'
    "print('eight equal spectral fingerprints; compare published orbit 1 table')\n"
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == '7c3340df72669a6037d5b7696870bc139a5b1c4daff3dc90ee1dc37529f6ca8b'
p.write_bytes(data)

p = Path('nonlinear.out')
data = (
    'normalizer C5 in S5 20 odd normalizer order 4\n'
    'axis cycles 20 vertex lifts 40 all order12; directed order3 square roots 20\n'
    'signed dictionaries 480 proper classes 8 representatives [(0, 2, 4, 7, 9, 10), (0, 2, 7, 4, 11, 8), (0, 2, 9, 10, 7, 4),'
    ' (0, 2, 11, 8, 4, 7), (0, 3, 4, 6, 9, 11), (0, 3, 7, 5, 11, 9), (0, 3, 9, 11, 7, 5), (0, 3, 11, 9, 4, 6)]\n'
    'history orbit sizes [20, 20, 12, 12]\n'
    'centralizer order 64\n'
    'full permutation normalizer order 7680\n'
    'coordinate-bit counts over full normalizer {0: 7440, 6: 240}\n'
    'compatible dictionary/lift pairs 480 unique maps 40 vertex-linear? True\n'
    'dictionary proper classes 8\n'
    'all compatible are sigma1: arbitrary nonlinear lift alternatives excluded under exact normalizer premise\n'
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == 'e30979f7b9e040da36b5d9ccd6b15c8f53c5a7668dae5fd838d7796ca96423e5'
p.write_bytes(data)

p = Path('nonlinear.py')
data = (
    "exec(open('lifts.py').read().split('# exact Walsh spectra')[0])\n"
    '# Full permutation normalizer on 64 histories (not assumed signed-linear).\n'
    '# Every normalizer induces Aut(A5)=S5; a vertex lift realizes each automorphism.\n'
    '# For centralizer, enumerate all A5-equivariant orbit maps via possible images of each orbit representative.\n'
    'def code_map(p):return tuple(sum((p[2*a+((h>>a)&1)]%2)<<(p[2*a]//2) for a in range(6)) for h in range(64))\n'
    'Aword=[code_map(p) for p in Aleft];remain=set(range(64));orb=[]\n'
    'while remain:\n'
    ' x=min(remain);o=sorted({p[x] for p in Aword});orb.append(o);remain-=set(o)\n'
    "print('history orbit sizes',list(map(len,orb)))\n"
    'choices=[]\n'
    'for o in orb:\n'
    ' x=o[0];maps=[]\n'
    ' for y in range(64):\n'
    '  m={};ok=True\n'
    '  for p in Aword:\n'
    '   a,b=p[x],p[y]\n'
    '   if a in m and m[a]!=b:ok=False;break\n'
    '   m[a]=b\n'
    '  if ok and len(set(m.values()))==len(o):maps.append(m)\n'
    ' choices.append(maps)\n'
    'central=[]\n'
    'for ms in it.product(*choices):\n'
    ' if len(set().union(*(set(m.values()) for m in ms)))!=64:continue\n'
    ' a={k:v for m in ms for k,v in m.items()};central.append(tuple(a[i] for i in range(64)))\n'
    'assert all(all(mul(p,g)==mul(g,p) for g in Aword) for p in central)\n'
    "print('centralizer order',len(central))\n"
    '# One lift for each automorphism, since axis action determines automorphism.\n'
    'normal={mul(code_map(next(iter(l))),c) for l in Nlift.values() for c in central}\n'
    "assert len(normal)==120*len(central);print('full permutation normalizer order',len(normal))\n"
    '# Candidate normalizer must carry 5 of the 6 output bits to 5 distinct input bits, signed.\n'
    '# Derive matching of output bit to input bit, independently from dictionary/signs.\n'
    'B=[sum(((h>>a)&1)<<h for h in range(64)) for a in range(6)]; mask=(1<<64)-1\n'
    'lookup={m:(a,b) for a,v in enumerate(B) for b,m in enumerate((v,v^mask))}\n'
    'from collections import Counter\n'
    'compatible=[];hist=Counter();all_lifts=set(code_map(p) for l in Nlift.values() for p in l)\n'
    'for f in normal:\n'
    ' m=[lookup.get(sum(((f[h]>>a)&1)<<h for h in range(64))) for a in range(6)]\n'
    ' hist[sum(x is not None for x in m)]+=1\n'
    ' if sum(x is not None for x in m)<5:continue\n'
    ' # along 5 constrained digits j=1..5, output axis must depend on previous input axis\n'
    ' # 720*64 candidates only for functions that have a Hamiltonian path of the induced dependency graph.\n'
    ' for order in it.permutations(range(6)):\n'
    '  if not all(m[order[j]] is not None and m[order[j]][0]==order[j-1] for j in range(1,6)):continue\n'
    '  # signs fixed by recurrence relation b_j = b_{j-1} xor m[order[j]][1]\n'
    '  for b0 in (0,1):\n'
    '   signs=[b0]\n'
    '   for j in range(1,6):signs.append(signs[-1]^m[order[j]][1])\n'
    '   d=tuple(2*a+b for a,b in zip(order,signs));compatible.append((d,f))\n'
    "print('coordinate-bit counts over full normalizer',dict(sorted(hist.items())))\n"
    "print('compatible dictionary/lift pairs',len(compatible),'unique maps',len({f for _,f in compatible}),'vertex-linear?',a"
    'll(f in all_lifts for _,f in compatible))\n'
    "print('dictionary proper classes',len({canon(d) for d,_ in compatible}))\n"
    'assert len(compatible)==480 and {d for d,_ in compatible}==D and all(f in all_lifts for _,f in compatible)\n'
    '# independently check all 64 successors for each compatible pair, extract wrap sign\n'
    'for d,f in compatible:\n'
    ' codes=[sum(((v%2)^((h>>j)&1))<<(v//2) for j,v in enumerate(d)) for h in range(64)]\n'
    ' assert all(f[codes[h]]==codes[(2*h+(1-((h>>5)&1)))%64] for h in range(64))\n'
    "print('all compatible are sigma1: arbitrary nonlinear lift alternatives excluded under exact normalizer premise')\n"
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == 'ff28727cf559cce3db1dbcc7bd2ba7be14a07c5064d80784d344d6973084a5d9'
p.write_bytes(data)

p = Path('preservation.out')
data = (
    'normalizer C5 in S5 20 odd normalizer order 4\n'
    'axis cycles 20 vertex lifts 40 all order12; directed order3 square roots 20\n'
    'signed dictionaries 480 proper classes 8 representatives [(0, 2, 4, 7, 9, 10), (0, 2, 7, 4, 11, 8), (0, 2, 9, 10, 7, 4),'
    ' (0, 2, 11, 8, 4, 7), (0, 3, 4, 6, 9, 11), (0, 3, 7, 5, 11, 9), (0, 3, 9, 11, 7, 5), (0, 3, 11, 9, 4, 6)]\n'
    'sigma 0 rank-projector preservation counts Counter({(False, False): 768}) both [] hidden support preservation 0\n'
    'overlap histogram {(0, 4/9): 48, (0, 52/75): 40, (0, 36/25): 80, (24/25, 196/225): 480, (32/25, 148/75): 120}\n'
    'sigma 1 rank-projector preservation counts Counter({(False, False): 760, (False, True): 8}) both [] hidden support prese'
    'rvation 8\n'
    'overlap histogram {(0, 196/225): 120, (0, 4): 8, (16/25, 28/45): 240, (24/25, 36/25): 160, (32/25, 284/225): 240}\n'
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == '7c9f2fd8a2ef6400ce5545ebe74d0d6b54eef744b2018c2ddee2e406f99f7e5c'
p.write_bytes(data)

p = Path('preservation.py')
data = (
    "exec(open('lifts.py').read().split('# exact Walsh spectra')[0])\n"
    '# Native hidden projectors, all 768 classes, both Hbits-preserving lifts\n'
    'edge={(min(p[0],p[2]),max(p[0],p[2])) for p in Aleft};faces=[f for f in it.combinations(range(12),3) if set(it.combinati'
    'ons(f,2))<=edge]\n'
    'B=s.Matrix([[int(v in f) for f in faces] for v in range(12)]);U=s.Matrix.hstack(*B.nullspace());M=s.Matrix([[int(set(f)<'
    '={2*i+((h>>i)&1) for i in range(6)}) for f in faces] for h in range(64)]);P=M*U*(U.T*U).inv()*U.T*M.T/2\n'
    'H=s.Matrix([[15*int(i==j)-int((i^j).bit_count()==2) for j in range(64)] for i in range(64)]);P3=(H-16*s.eye(64))*P/2;P5='
    'P-P3\n'
    'from math import lcm\n'
    'D3=lcm(*[int(x.q) for x in P3]);D5=lcm(*[int(x.q) for x in P5]);Q3=np.array((D3*P3).tolist(),dtype=np.int64);Q5=np.array'
    '((D5*P5).tolist(),dtype=np.int64)\n'
    'remaining={tuple(2*a+b for a,b in zip(order,signs)) for order in it.permutations(range(6)) for signs in it.product(range'
    '(2),repeat=6)};ds=[]\n'
    'while remaining:\n'
    ' d=min(remaining);remaining-={tuple(p[i] for i in d) for p in Aleft};ds.append(d)\n'
    'assert len(ds)==768\n'
    'for b in (0,1):\n'
    ' counts=Counter();both=[];support=0;overlaps=Counter()\n'
    ' for d in ds:\n'
    '  codes=np.array([sum(((v%2)^((h>>j)&1))<<(v//2) for j,v in enumerate(d)) for h in range(64)])\n'
    '  w=codes[[(2*h+(((h>>5)&1)^b))%64 for h in np.argsort(codes)]]\n'
    '  q3=Q3[np.ix_(w,w)];q5=Q5[np.ix_(w,w)];ok3=np.array_equal(q3,Q3);ok5=np.array_equal(q5,Q5)\n'
    '  counts[ok3,ok5]+=1\n'
    '  if ok3 and ok5:both.append(d)\n'
    '  if np.array_equal(np.diag(Q3+Q5)!=0,np.diag(q3+q5)!=0):support+=1\n'
    '  overlaps[(s.Rational(int(np.sum(q3*Q3)),D3**2),s.Rational(int(np.sum(q5*Q5)),D5**2))]+=1\n'
    " print('sigma',b,'rank-projector preservation counts',counts,'both',both,'hidden support preservation',support)\n"
    " print('overlap histogram',dict(sorted(overlaps.items())))\n"
    ' assert counts==({(False,False):768} if b==0 else {(False,False):760,(False,True):8}) and support==8*b\n'
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == 'b0aa4ded6d3924de609e3c75ff632d535c481c2198570532f17eca4fdb31192f'
p.write_bytes(data)

p = Path('pure.out')
data = (
    'cross symmetric True commute A C True commute A X True commute C X True\n'
    'A lambda**2*(lambda - 562500)**4*(lambda - 112500)**4\n'
    'C lambda**6*(lambda - 800000)**4\n'
    'X lambda**6*(lambda + 300000)**4\n'
    'sym lambda**6*(lambda + 600000)**4\n'
    'check B sum 0\n'
    '{562500: 4, 112500: 4, 0: 2}\n'
    '{800000: 4, 0: 6}\n'
    '{-300000: 4, 0: 6}\n'
    'C A ratio 112500\n'
    'eigenvalue polynomials -(z - 1)*(192*z**4 + 192*z**3 + 32*z**2 + 17*z + 17)/180 -(z - 1)*(z + 1)/4\n'
    'bound diff (z + 1)*(192*z**4 - 192*z**3 + 32*z**2 - 47*z + 47)/180 (45*z**2 + 19)/180\n'
    'derivative p -z*(32*z**3 - 16*z - 1)/6\n'
    'quartic roots in [-1,1] 0 at zero 47\n'
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == '442563b179cc98563b925778ce1fd1216128f856100f42e97221bbac48801037'
p.write_bytes(data)

p = Path('pure.py')
data = (
    "exec(open('hopf.py').read().split('print(\\'scaled projector')[0])\n"
    'import sympy as s\n'
    'D=[1000,-600,1500]; B=[Q[i][np.ix_(E[1],E[0])]*(3000//D[i]) for i in range(3)]\n'
    "A=B[0].T@B[0]; C=B[2].T@B[2]; X=B[0].T@B[2]; print('cross symmetric',np.array_equal(X,X.T),'commute A C',np.array_equal("
    "A@C,C@A),'commute A X',np.array_equal(A@X,X@A),'commute C X',np.array_equal(C@X,X@C))\n"
    "for name,M in [('A',A),('C',C),('X',X),('sym',X+X.T)]:\n"
    ' print(name,s.factor(s.Matrix(M.tolist()).charpoly().as_expr()))\n'
    "print('check B sum',np.max(abs(sum(B))))\n"
    '# if commute, eigen projectors by rational eigenvalues and polynomial relations\n'
    'for x in [A,C,X]: print(s.Matrix(x.tolist()).eigenvals())\n'
    "print('C A ratio',int(np.trace(A@C))//int(np.trace(C)))\n"
    '# P20 branch with C nonzero: A/9e6=1/80 or 1/16; X=-1/30, C=4/45\n'
    "z=s.symbols('z');aa=int(np.trace(A@C))//int(np.trace(C));r1=s.Rational(aa,9000000);r2=s.Rational(675000-aa,9000000);c=s."
    'Rational(4,45);x=-s.Rational(1,30)\n'
    '# |u|^2 =2-2cos4t; |v|^2=2-2cos6t; Re(conj u v)=cos10t - cos4t - cos6t+1\n'
    'p=s.factor(r1*(2-2*s.chebyshevt(2,z))+c*(2-2*s.chebyshevt(3,z))+2*x*(s.chebyshevt(5,z)-s.chebyshevt(2,z)-s.chebyshevt(3,'
    "z)+1));q=s.factor(r2*(2-2*s.chebyshevt(2,z)));print('eigenvalue polynomials',p,q);print('bound diff',s.factor(s.Rational"
    "(16,45)-p),s.factor(s.Rational(16,45)-q));print('derivative p',s.factor(s.diff(p,z)))\n"
    'quartic=192*z**4-192*z**3+32*z**2-47*z+47\n'
    "print('quartic roots in [-1,1]',s.Poly(quartic,z).count_roots(-1,1),'at zero',quartic.subs(z,0));assert s.Poly(quartic,z"
    ').count_roots(-1,1)==0\n'
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == '6e8f5295347d05c90c5f23669c9074208d76b806b6fb61b5d652410b75a2d649'
p.write_bytes(data)

p = Path('replay.sh')
data = (
    '#!/bin/sh\n'
    'set -eu\n'
    'export OPENBLAS_NUM_THREADS=1\n'
    'for s in hopf weighted transfer pure general_exact lifts selection dynamics nonlinear chronology preservation symmetry_c'
    'heck return_amplitude; do\n'
    '  python -u "$s.py" > "$s.out"\n'
    'done\n'
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == 'dc91b867d3c68a76174d4fc404cade33f0e12833dfdae74be2593a07de1cd3fe'
p.write_bytes(data)

p = Path('return_amplitude.out')
data = (
    'normalizer C5 in S5 20 odd normalizer order 4\n'
    'axis cycles 20 vertex lifts 40 all order12; directed order3 square roots 20\n'
    'signed dictionaries 480 proper classes 8 representatives [(0, 2, 4, 7, 9, 10), (0, 2, 7, 4, 11, 8), (0, 2, 9, 10, 7, 4),'
    ' (0, 2, 11, 8, 4, 7), (0, 3, 4, 6, 9, 11), (0, 3, 7, 5, 11, 9), (0, 3, 9, 11, 7, 5), (0, 3, 11, 9, 4, 6)]\n'
    'all 40: Hbits conserved, history parity flips, hidden P3 and Galois P3 exchange, P5 fixed; rank12 invariant envelope\n'
    'P3 Counter({(1, 0, -1/4, 0, 1/4, 0, -1, 0, 1/4, 0, -1/4, 0, 1): 40})\n'
    'P3g Counter({(1, 0, -1/4, 0, 1/4, 0, -1, 0, 1/4, 0, -1/4, 0, 1): 40})\n'
    'P5 Counter({(1, 1/4, 1/4, -1/2, 1/4, 1/4, 1, 1/4, 1/4, -1/2, 1/4, 1/4, 1): 40})\n'
    'P3 two-step restricted charpoly (lambda + 1)**2*(lambda**2 - lambda + 1)\n'
    'P5 two-step restricted charpoly (lambda - 1)**2*(lambda**2 + lambda + 1)\n'
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == '9db3c905b3f406401f58b58737422284f9d1d7a1b8a9e0ef27d8f09edfc8d11a'
p.write_bytes(data)

p = Path('return_amplitude.py')
data = (
    "exec(open('dynamics.py').read().split('# exact deterministic')[0])\n"
    'from collections import Counter\n'
    "for name,P in [('P3',P3),('P3g',P3g),('P5',P5)]:\n"
    ' vals=[]\n'
    ' for w in ws:\n'
    '  z=np.arange(64);seq=[]\n'
    '  for k in range(13):\n'
    '   seq.append(sum(P[i,int(z[i])] for i in range(64))/4);z=w[z]\n'
    '  vals.append(tuple(seq))\n'
    ' print(name,Counter(vals))\n'
    'assert all(sum(P3[i,int(w[i])] for i in range(64))==0 for w in ws)\n'
    '# Two-step conditional return on the hidden quartet: exact unitary trace and characteristic polynomial.\n'
    'w=ws[0];U=s.eye(64).extract(w.tolist(),list(range(64)));Z=U**2\n'
    "for name,P in [('P3',P3),('P5',P5)]:\n"
    ' V=s.Matrix.hstack(*P.columnspace());ix=V.T.rref()[1];C=V.extract(list(ix),list(range(4))).inv()*(Z*V).extract(list(ix),'
    'list(range(4)))\n'
    ' assert V*C==Z*V\n'
    " print(name,'two-step restricted charpoly',s.factor(C.charpoly().as_expr()))\n"
).encode("utf-8")
assert hashlib.sha256(data).hexdigest() == 'c1f7a4988564ba40637886948358d2e23435a84cce4904fa193c6edcc461a8af'
p.write_bytes(data)

