#!/usr/bin/env python3
# Conditional neutral pair, static Gauss ladder; not full interacting Q161.
# python -u pair.py NOV7 V61 base_certificate.py 4 6 8
import pathlib,sys,hashlib
from scipy.sparse.linalg import LinearOperator,eigsh
raw=pathlib.Path(sys.argv[3]).read_bytes();assert hashlib.sha256(raw).hexdigest()=='2bf5a5c98d201438841a62d2fe309017a7203188a4374786c68103e256baf9f9'
exec(compile(raw.decode().split('saved=x.astype(complex)')[0],sys.argv[3],'exec'))
saved=x.astype(complex)
for L in map(int,sys.argv[4:]):
 shape=(L,)*3; V=L**3; ids=np.arange(V).reshape(shape); P=np.array(list(product(2*np.pi*np.arange(L)/L,repeat=3)))+np.pi/L; e=e2(P)
 def obj(t):
  E,g=pair_obj(t[:d]+1j*t[d:],e);return E,np.r_[g.real,g.imag]
 sols=[]
 for j in range(16 if L==int(sys.argv[4]) else 2):
  st=saved if j==0 else saved+.1*(rng.normal(size=d)+1j*rng.normal(size=d));sols.append(minimize(obj,np.r_[st.real,st.imag],jac=True,method='BFGS',options={'gtol':1e-8,'maxiter':1200}))
 res=min(sols,key=lambda v:v.fun);zz=res.x[:d]+1j*res.x[d:];saved=zz;tt=np.r_[zz.real,zz.imag,zz.real,-zz.imag];val,gg=fullpair(tt,e);assert np.linalg.norm(gg)<3e-6
 y=Y(zz[:n]);mass=np.sort(np.linalg.svd(y,compute_uv=False));assert mass.min()>1
 print('L',L,'source',mass,'gradient',np.linalg.norm(gg),flush=True)
 d4=np.column_stack([np.sin(P),r*np.sum(1-np.cos(P),axis=1)]); E=np.sqrt(e[:,None]+mass[None,:]**2)
 W=np.zeros(shape); W0=np.zeros(shape); verify=0.; mix=0.; mindiel=1e9; maxdiel=0.
 sx=np.array([[0.,1.],[1.,0.]]);sz=np.diag([1.,-1.]);G=np.array([np.kron(ai,np.eye(2)) for ai in alpha]+[np.kron(beta,sz),np.kron(beta,sx)])
 assert max(np.linalg.norm(G[i]@G[j]+G[j]@G[i]-2*(i==j)*np.eye(8)) for i in range(5) for j in range(5))<1e-12
 h5=np.column_stack([d4,np.full(V,mass[0])]);h8=np.einsum('pi,iab->pab',h5,G);ev,U8=np.linalg.eigh(h8);up=U8[:,:,4:];dn=U8[:,:,:4]
 for q in product(range(L),repeat=3):
  if q==(0,0,0):continue
  iq=np.roll(ids,tuple(-np.array(q)),axis=(0,1,2)).ravel();qp=2*np.pi*np.array(q)/L;Q2=np.sum(4*np.sin(qp/2)**2)
  dot=np.sum(d4[iq]*d4,axis=1)[:,None]+mass[None,:]**2
  chi=4*np.mean(np.sum((1-dot/(E[iq]*E))/(E[iq]+E),axis=1));assert chi>=-1e-12
  W[q]=1/(Q2+chi);W0[q]=1/Q2;mindiel=min(mindiel,Q2*W[q]);maxdiel=max(maxdiel,Q2*W[q])
  if q in [(1,0,0),(1,1,0),(1,1,1),(L//2,0,0)]:
   rho=np.einsum('pji,pjk->pik',up[iq].conj(),dn);den=E[iq,0]+E[:,0];num=2*np.mean(np.sum(abs(rho)**2,axis=(1,2))/den);ref=4*np.mean((1-dot[:,0]/(E[iq,0]*E[:,0]))/den);verify=max(verify,abs(num-ref))
   rho2=np.einsum('pji,pjk->pik',dn[iq].conj(),up)
   for j in range(3):
    J=np.cos(P[:,j]+qp[j]/2)[:,None,None]*G[j]+r*np.sin(P[:,j]+qp[j]/2)[:,None,None]*G[3]
    j1=np.einsum('pji,pjk,pkl->pil',up[iq].conj(),J,dn,optimize=True);j2=np.einsum('pji,pjk,pkl->pil',dn[iq].conj(),J,up,optimize=True)
    mix=max(mix,abs(np.mean(np.sum(rho.conj()*j1+rho2.conj()*j2,axis=(1,2))/den)))
 assert verify<1e-12 and mix<1e-12
 neg=np.ix_(*[(-np.arange(L))%L]*3);assert np.max(abs(W-W[neg]))<1e-12
 print('screen Q2W range',mindiel,maxdiel,'density trace err',verify,'static mixed err',mix,flush=True)
 out={}
 for label,wq in [('screened',W),('bare',W0)]:
  wr=np.fft.ifftn(wq).real;selfE=wr.flat[0];assert np.max(wr-selfE)<1e-13
  for K in [(0,0,0),(1,0,0),(2,0,0)]:
   ik=np.roll(ids,tuple(-np.array(K)),axis=(0,1,2)).ravel();A=up[ik];VB=dn;kin=E[ik,0]+E[:,0];threshold=kin.min()+selfE
   def embed(c):return np.einsum('pia,pab,pjb->pij',A,c.reshape(V,4,4),VB.conj(),optimize=True)
   def proj(t):return np.einsum('pia,pij,pjb->pab',A.conj(),t,VB,optimize=True)
   def mv(c):
    f=embed(c);fr=np.fft.ifftn(f.reshape(*shape,8,8),axes=(0,1,2));pot=np.fft.fftn(fr*wr[...,None,None],axes=(0,1,2)).reshape(V,8,8)
    return ((kin+selfE)[:,None,None]*c.reshape(V,4,4)-proj(pot)).ravel()
   op=LinearOperator((16*V,16*V),matvec=mv,dtype=np.complex128)
   c=rng.normal(size=16*V)+1j*rng.normal(size=16*V);c/=np.linalg.norm(c);b0=rng.normal(size=16*V)+1j*rng.normal(size=16*V);b0/=np.linalg.norm(b0)
   assert abs(np.vdot(c,mv(b0))-np.vdot(mv(c),b0))<1e-11
   trial=np.zeros((V,4,4),complex);trial[kin.argmin(),0,0]=1;assert abs(np.vdot(trial.ravel(),mv(trial.ravel())).real-threshold)<1e-11
   lam,vec=eigsh(op,k=1,which='SA',v0=c,tol=2e-9,maxiter=400);v0=vec[:,0];gap=lam[0];err=np.linalg.norm(mv(v0)-gap*v0);assert err<2e-7 and kin.min()-1e-8<=gap<=threshold+1e-8
   fr=np.fft.ifftn(embed(v0).reshape(*shape,8,8),axes=(0,1,2));prob=V*np.sum(abs(fr)**2,axis=(-1,-2));assert abs(prob.sum()-1)<1e-10
   rr2=sum(np.minimum(z,L-z)**2 for z in np.indices(shape));rms=np.sqrt(np.sum(rr2*prob));out[label,K]=gap
   print('pair',label,K,'kin',kin.min(),'self',selfE,'pole',gap,'binding diagnostic',threshold-gap,'onsite',prob.flat[0],'rms',rms,'Ritz residual',err,flush=True)
  print('pair squared slope',label,(out[label,(1,0,0)]**2-out[label,(0,0,0)]**2)/(2*np.pi/L)**2,flush=True)
  print('even-mode squared slope',label,(out[label,(2,0,0)]**2-out[label,(0,0,0)]**2)/(4*np.pi/L)**2,flush=True)
print('ALL ASSERTIONS PASSED')

"""
# Conditional neutral-pair continuum repair — 20261209T083223Z
Manager independent reproduction requested; not a native physical gate closure. No RH work.

Provenance: read leading docs/RESEARCH_STATE.md blob 3e308e61b16e9b270f3ad036d564d14143ebaafd, claude_team/STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00, AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d; source_interactions 20261208T231455Z bundle fd2497cca9794ea6776d26a7a81f3daffb0666b3. Sibling compact history-loop response is a different conditional Hamiltonian, not used to normalize this one. Retrieved all seven named December 8 packages and inspected principal reports. Prior private checkpoint 20261209T072934Z retrieved and read; same-H canonical screened bath, public predecessor d119a69afb75f31edd4668f07fd74f0d582dc2ab. Original NOV7 and v61 Git blobs checked by base code. No full historical recovery or external CI.

Reproduction: recover base_certificate.py from claude_team/cathedral_bots/continuum_metric/runs/20261209T072934Z/CHECKPOINT.txt (authoritative predecessor README commit d119a69afb75f31edd4668f07fd74f0d582dc2ab specifies bundle at 4365e8882a1b191a1b191b720ad1b499a7a37b2d). Decode as specified by that README. Expected base SHA256 2bf5a5c98d201438841a62d2fe309017a7203188a4374786c68103e256baf9f9. From original repo use NOV7 source research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py and v61 research_archive/2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py, or the same original bytes. Set OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1; python -u pair.py NOV7.py V61.py base_certificate.py 4 6 8 12. Requires numpy/scipy. Final expanded run timed out during bare L12 K=1; 22 completed Ritz checks, not a full PASS. Earlier two-momentum sweep L4/6/8 passed. An initial shadowed B was fixed. No new fit, target insertion or Delta.

Construction: retain preceding conditional real Ybar, AP spatial holonomies, canonical time and unit gradients/couplings, opposite prepared source charges and 24-band half-filled Clifford sea. Re-minimize classical + free-sea functional at each L, no Gaussian vacuum shift yet. In singular mass basis each band is an 8x8 Clifford Hamiltonian h=d·Gamma with d=(sin p_i, r sum(1-cos p_i),m). P±=(I±h/E)/2, rank four. For density vertex I, Tr(P+(p+q)P-(p))=2(1-d'·d/(E'E)). For current J=v·Gamma, traces of odd products of <=3 distinct Clifford generators vanish (conjugate by unused generator); expanding Tr(P+ J P-) and Tr(P- J P+) gives opposite values. Thus static density/current mixing vanishes for paired interband directions, even with finite Wilson term and all three masses. Static W(q)=[Q²+chi(q)]^-1, chi=4/V sum_{p,m}(1-d'·d/(E'E))/(E'+E), Q²=4 sum sin²(q_i/2). Omit q=0 by total neutrality. Numerically reproduces preceding RPA axial static response, without compression. This is zero-frequency reduction, not dynamical photon propagation.

For one neutral electron-hole pair at fixed total K, keep four-by-four light-band amplitudes c(p), embed X(p)=U+(p+K)c(p)U-(p)^*. Define wr=IFFT(W). Positive projected direct Gauss ladder H_K = diag(E(p+K)+E(p)) + P[wr(0)-wr(r)]P. This potential follows from rho(q)=e^(iqx)-e^(iqy) in 1/(2V) sum W(q)|rho(q)|²; no separate divisor. Projection is exact for this defined direct ladder. All W≥0 imply wr(0)-wr(r)≥0, and a single momentum trial has energy min kinetic+wr(0) since W(q=0)=0. Both bounds tested; FFT operator is Hermitian, numerical residual checked. Bare W=1/Q² is control; zero potential/free pair kinetic is independent analytic control. Physical scope: neutral sector in reduced Coulomb gauge, not a full gauge-invariant Wilson-line spectral calculation; no annihilation, transverse retardation, scalar exchange, self-consistent sea, or extra pair sectors. Direct ladder includes electrostatic self terms, not full pole self energy. Ritz estimates not certified lowest level; numerical binding diagnostic relative to plane-wave reference is not proof of finite-volume binding. At K=one Fourier step, AP degeneracy leaves minimum kinetic unchanged; use even step (two) for slope, still finite cutoff. No physical parameters fitted or frozen targets inserted.

Constructive infinite-volume statement conditional on fixed positive gapped Ybar and exact direct ladder: at K=0 E(p)≥m with unique minimum p=0, E=m+O(|p|²). Gap makes chi(q) smooth, even, chi=O(q²); W bounded between positive multiples of 1/|q|² near zero, W in L¹(BZ), wr(r)→0 by Riemann-Lebesgue. Choose smooth local unit spin frames near p=0 and smooth nonnegative normalized scalar bump in momentum radius eps, multiplied by one rank-one interband matrix in those frames. Kinetic excess O(eps²). Real overlap of embedded matrices ≥1/2 for sufficiently small eps; Coulomb attraction double integral ≥C eps for some C>0 (rescale p=eps u). Thus for small eps Rayleigh quotient strictly below 2m+wr(0). Since multiplication by wr(r) on l²(Z³) is compact, compression by bounded band projector compact, essential spectrum threshold unchanged, so an actual bound state exists for this conditional infinite-volume static model. This does not quantify binding or prove common speed, and is not a full Q161 prediction. Alternative controls show screening only moderately changes finite-volume binding; changing total momentum by even step avoids a spurious zero kinetic cost.

Next: use continuum momentum or volume-adaptive variational bump to resolve weak bound-state size, then include neutral scalar and frequency-dependent transverse exchange in same Fock-projected model, re-minimize including subtracted Gaussian vacuum energy. Manager reproduction outstanding. Original files and RH archives unchanged.

Exact final partial stdout:
native dims/winding 57 9 bright E, omega, gradient 1.4151476382857344 1.4151604103700757 2.010540189682614e-16
neutral oriented source singulars [0.00074101 0.00041043 0.00033561]
graded spectrum max error 5.329070518200751e-15 minimum nonzero corner Wilson mass 0.711016069847038
L 4 source [1.71509757 3.4301788  3.43021148] gradient 1.588614187386103e-07
screen Q2W range 0.9417655869680127 0.9430979730648008 density trace err 5.551115123125783e-17 static mixed err 1.679450260298907e-17
pair screened (0, 0, 0) kin 4.261051273637065 self 0.18610297701372785 pole 4.407617489403655 binding diagnostic 0.03953676124713823 onsite 0.20924309147572281 rms 1.2061453436195608 Ritz residual 1.3974887006681628e-10
pair screened (1, 0, 0) kin 4.261051273637065 self 0.18610297701372785 pole 4.422072869854841 binding diagnostic 0.025081380795952235 onsite 0.15063275414893568 rms 1.4227506525246367 Ritz residual 3.91438541477965e-09
pair screened (2, 0, 0) kin 4.390175188071996 self 0.18610297701372785 pole 4.51122558563698 binding diagnostic 0.06505257944874376 onsite 0.33633879392330646 rms 0.9985952939781886 Ritz residual 2.8955798142130416e-09
pair squared slope screened 0.05172913856412071
even-mode squared slope screened 0.0936272938666871
pair bare (0, 0, 0) kin 4.261051273637065 self 0.19752604166666665 pole 4.415837027061087 binding diagnostic 0.0427402882426442 onsite 0.21791512200142882 rms 1.1948500961306994 Ritz residual 1.696976200219302e-10
pair bare (1, 0, 0) kin 4.261051273637065 self 0.19752604166666665 pole 4.431130551632234 binding diagnostic 0.027446763671497898 onsite 0.16011650274436834 rms 1.4039904158738916 Ritz residual 5.1694822609155115e-09
pair bare (2, 0, 0) kin 4.390175188071996 self 0.19752604166666665 pole 4.517870274831745 binding diagnostic 0.0698309549069176 onsite 0.3451430699553278 rms 0.9898103244237593 Ritz residual 1.0399444053812094e-11
pair squared slope bare 0.0548355579601335
even-mode squared slope bare 0.09235782242132776
L 6 source [1.71803296 3.43604959 3.43608224] gradient 1.2817129008577364e-07
screen Q2W range 0.9411882029475788 0.944687994098821 density trace err 2.7755575615628914e-17 static mixed err 8.383211050511192e-18
pair screened (0, 0, 0) kin 3.8585250956457475 self 0.20303986538734858 pole 4.039849437991989 binding diagnostic 0.021715523041107687 onsite 0.05699848982704136 rms 1.911337130947195 Ritz residual 4.989380471324348e-10
pair screened (1, 0, 0) kin 3.8585250956457475 self 0.20303986538734858 pole 4.0494552081631925 binding diagnostic 0.0121097528699039 onsite 0.03240535744934111 rms 2.305988734822073 Ritz residual 1.3039927004736434e-09
pair screened (2, 0, 0) kin 3.997396889602618 self 0.20303986538734858 pole 4.181875967192587 binding diagnostic 0.01856078779737924 onsite 0.07609198574669757 rms 2.108307584103279 Ritz residual 3.143485136443035e-09
pair squared slope screened 0.07085755244710557
even-mode squared slope screened 0.2662043908489581
pair bare (0, 0, 0) kin 3.8585250956457475 self 0.21536512612901498 pole 4.050608641147625 binding diagnostic 0.023281580627137366 onsite 0.059061620971270656 rms 1.9064520270882257 Ritz residual 9.702311953213557e-10
pair bare (1, 0, 0) kin 3.8585250956457475 self 0.21536512612901498 pole 4.06085491457589 binding diagnostic 0.013035307198872914 onsite 0.03381840766769119 rms 2.2987278370032223 Ritz residual 3.0246098212733494e-09
pair bare (2, 0, 0) kin 3.997396889602618 self 0.21536512612901498 pole 4.192597534733265 binding diagnostic 0.02016448099836765 onsite 0.08012357435026918 rms 2.092578755578849 Ritz residual 2.8738437014254936e-09
pair squared slope bare 0.0757893053317868
even-mode squared slope bare 0.26682917299709835
L 8 source [1.71812714 3.43623796 3.43627061] gradient 4.984313606452443e-07
screen Q2W range 0.9408103619730053 0.9447676724724013 density trace err 5.551115123125783e-17 static mixed err 3.964040517973602e-18
pair screened (0, 0, 0) kin 3.6866741631364346 self 0.2117365940921479 pole 3.8827531017680443 binding diagnostic 0.015657655460538322 onsite 0.024150025512581712 rms 2.515364973475278 Ritz residual 2.0065170796763458e-09
pair screened (1, 0, 0) kin 3.686674163136435 self 0.2117365940921479 pole 3.889798168331815 binding diagnostic 0.00861258889676808 onsite 0.013439022539843415 rms 3.052467208883231 Ritz residual 2.240095831697268e-09
pair screened (2, 0, 0) kin 3.886191854101793 self 0.2117365940921479 pole 4.07998902801686 binding diagnostic 0.017939420177080834 onsite 0.035519272078536224 rms 2.3498588217318357 Ritz residual 1.7545817427258642e-09
pair squared slope screened 0.08877055467330629
even-mode squared slope screened 0.6365154085710867
pair bare (0, 0, 0) kin 3.6866741631364346 self 0.22460562539027706 pole 3.894527735383727 binding diagnostic 0.016752053142985 onsite 0.02497809803938697 rms 2.5101473013278857 Ritz residual 1.0219840524933046e-09
pair bare (1, 0, 0) kin 3.686674163136435 self 0.22460562539027706 pole 3.902033709259956 binding diagnostic 0.009246079266755913 onsite 0.013983628632497722 rms 3.0449150996586676 Ritz residual 2.2810600653531393e-09
pair bare (2, 0, 0) kin 3.886191854101793 self 0.22460562539027706 pole 4.091456653068341 binding diagnostic 0.01934082642372914 onsite 0.037513421129582995 rms 2.3355480712602166 Ritz residual 4.400445968883974e-09
pair squared slope bare 0.09487032573901616
even-mode squared slope bare 0.6373796550915478
L 12 source [1.71813132 3.43624633 3.43627896] gradient 1.7251753060176468e-07
screen Q2W range 0.9404807890560513 0.9447720442867286 density trace err 2.7755575615628914e-17 static mixed err 2.0307554985352438e-18
pair screened (0, 0, 0) kin 3.5520460576734827 self 0.22051515306287267 pole 3.762191348385604 binding diagnostic 0.010369862350751546 onsite 0.0077217534422045625 rms 3.7024939297281434 Ritz residual 6.1024927426722275e-09
pair screened (1, 0, 0) kin 3.5520460576734827 self 0.22051515306287267 pole 3.7668579321736693 binding diagnostic 0.005703278562686265 onsite 0.0043157091012538205 rms 4.509560003143762 Ritz residual 5.8586278304547216e-09
pair screened (2, 0, 0) kin 3.6740283966021594 self 0.22051515306287267 pole 3.8838703835198762 binding diagnostic 0.01067316614515601 onsite 0.008653655531301223 rms 3.6534278271960656 Ritz residual 2.7857257090439374e-09
pair squared slope screened 0.12815689097930613
even-mode squared slope screened 0.8483915248025429
pair bare (0, 0, 0) kin 3.5520460576734827 self 0.23394212427744143 pole 3.7748977207984216 binding diagnostic 0.011090461152502673 onsite 0.0080097544356387 rms 3.6943860172780125 Ritz residual 1.2993579463320993e-09
[timeout: bare K=1 and K=2 not completed, no final PASS]
"""
