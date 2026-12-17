"""E1/E2 checkpoint. Run python threshold_replay.py nov7.py probe.py.
Source NOV7 SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd.
Pinned source https://github.com/con123-gif/URT-Enhanced-v2.0/blob/e24778c6d47ffa1b4eba7e1c884840313324c859/research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py
probe.py: December 9 collision replay, git blob 5585dd1ec21712ff45a69098f1acf56d5ce98a7a.
Full probe replay matched archived output byte-for-byte. 96 hidden,1536 ordinary channels, 147456 positive cross edges at E=9.903332390751846 and 11.318450197287852.
F_ji D_i=R_ij D_j; h'=Rv v-diag(F column sums)h, v'=F h-diag(Rv column sums)v. Energy E(sum h+sum v) conserved. Three preparations converge on each shell, conditional P5 .5285722584315281 and .5102515706323849; collision P5 .14426851936206092 and .1309653793512406. Correlation rate diagnostics only, not propagated density matrices.
New calculation: conditional P5>=1/2 by m3²-m5²=2 and D55>=D33. Unconditional P5 tends to zero near first threshold because ordinary channels already open. No shell selection; threshold connectivity untested. High E parent fraction 64/1025, unconditional P5 32/1025.
E2 external FLRW free carriers: rho=a^-3 sum epsilon, P=a^-5 sum q²/(3 epsilon), a rho'=-3(rho+P). Constant density requires Q=3H(rho+P) or negative interaction stress. No native metric variation. Reference https://arxiv.org/abs/1303.2899.
Manager register: E1 owner Energy Exchange checker Independent Audit: derive CP polarization collision dynamics and closed-channel connectivity; closure conserved energy and stationary occupation with correlations plus independent shell selection. E2 coordinate Entropy Dynamics on native metric variation.
Nine packages materialized but not all fully inspected; latest sibling and manager handoff not recovered. Active duration below ten minutes, independent review pending. No RH work.
Exact new outputs:
E, conditional P5, unconditional P5, parent fraction, scaled excess
8.003556772716543 1.0 1.58957089942954e-05 1.58957089942954e-05 32.02846050704842
8.487691965461012 0.7522446591608863 0.0036640198078498123 0.004870782082968794 18.171936024728012
9.903332390751846 0.5285722584315282 0.01812771155542563 0.034295616665954695 2.80225260197328
19.80666478150369 0.5015948140914217 0.02937045357321294 0.05855414120740854 0.6256518991048602
99.03332390751845 0.5000513932174167 0.031153769944088038 0.06230113617650243 0.5040440802910855
990.3332390751846 0.5000005098496639 0.03121885773692916 0.062437651806226735 0.5000401178622459
E2 a,rho,w
0.5 76.81221014440621 0.26666666666666666
1 6.0725384041953685 0.16666666666666666
2 0.6000953917531735 0.06666666666666667
10 0.004315349342586989 0.0033003300330032995
"""
import sys
from pathlib import Path
exec(Path(sys.argv[2]).read_text().split("print('native active bands'")[0])
def density(x,y,E):
 a=(E*E+x-y)/(2*E); b=E-a
 p=np.sqrt(np.maximum(0,(E*E-(np.sqrt(x)+np.sqrt(y))**2)*(E*E-(np.sqrt(x)-np.sqrt(y))**2)))/(2*E)
 return np.where(E>np.sqrt(x)+np.sqrt(y),p*a*b/E,0)
for E in [2*np.sqrt(M[1]).min()+.001,2*np.sqrt(M[0]).min(),W,2*W,10*W,100*W]:
 h=np.array([16*density(M[s],M[t],E) for s in range(2) for t in range(2)])
 v=np.array([d[i]*d[j]*density(A[i],A[j],E) for i in range(8) for j in range(8)])
 p=(h[3].sum()+.5*(h[1].sum()+h[2].sum()))/h.sum(); frac=h.sum()/(h.sum()+v.sum())
 assert p>=.5
 print(E,p,p*frac,frac,E*E*(p-.5))
for a in [.5,1,2,10]:
 m2=M[1,0]; p0=np.sqrt(m2); e=np.sqrt(m2+p0*p0/a**2); rho=e/a**3; pressure=p0*p0/(3*a**5*e)
 derivative=-3*rho/a-p0*p0/(a**6*e)
 assert abs(a*derivative+3*(rho+pressure))<1e-12
 print(a,rho,pressure/rho)
