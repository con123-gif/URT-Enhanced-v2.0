# Uses independently reconstructed numeric operators from dark_audit, no target values.
import pathlib,sys
exec(compile(pathlib.Path(__file__).with_name('dark_audit.py').read_text(), 'dark_audit.py','exec'))
d=np.array([1,1j,1],complex)/np.sqrt(3); M=np.einsum('aij,i->aj',T[:,:3,3:],d); _,_,vt=np.linalg.svd(M); q=vt[-1].conj(); cross=d.conj()@Lcrit[:3,3:]@q
q*= -np.conj(cross)/abs(cross); cross=d.conj()@Lcrit[:3,3:]@q
H=np.linalg.norm(np.einsum('aij,i,j->a',T[:,3:,3:],q,q))**2
c=(-2*cross.real/H)**(1/3); kappa=-2*cross.real*c-H*c**4/4
print('critical scaling witness mixed residual',np.linalg.norm(M@q),'cross',cross,'H',H,'c',c,'kappa',kappa,'ring kappa',24*kappa)
# Finite Gaussian variance A^-1 over all ordinary/history coords. The classical potential expression below uses exact cancellation of critical dd and mixed quartic terms.
# The expectation correction from contact is at most O(A), and kinetic cost O(A), with finite number of coordinates. No quantum energy is computed in this diagnostic.
for amp in [1e3,1e6,1e9,1e12]:
  energy=24*(-kappa*amp**(4/3)+c*c*amp**(2/3)*(q.conj()@Lcrit[3:,3:]@q).real)
  print('A',amp,'V/A^(4/3)',energy/amp**(4/3))
# approach critical from stable side: amp=(kappa/(2*Sdd*eps))^(3/2). Ground inf upper diverges <=-const/eps² asymptotically.
for eps in [1e-2,1e-3,1e-4,1e-5]:
  amp=(kappa/(2*S[0,0]*eps))**1.5
  lq=Lcrit[3:,3:]+eps*S[3:,3:]
  energy=24*(eps*S[0,0]*amp**2+(-kappa+2*c*eps*(d.conj()@S[:3,3:]@q).real)*amp**(4/3)+c*c*amp**(2/3)*(q.conj()@lq@q).real)
  print('eps',eps,'A',amp,'eps² V',eps*eps*energy)
print('limit eps² V',-24*kappa**3/(8*S[0,0]**2),'gain-critical for t=1',np.sqrt(crit))
