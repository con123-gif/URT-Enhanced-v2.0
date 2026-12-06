# PCT120 — matched conserved quantities, opposite wave-packet propagation
2026-12-06 | critical threshold lane | scoped simulation, CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. P1/G1 OPEN. Manager handoff; no notification.

Preflight: AGENTS a45bff80; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; CI run 47683651225 PASS predates this test; PCT119 commit 5196e1b13f1be7570f77f149a5d9a53048c81d27 exact file read; board P-M120 assigns moving-contact work. Prior PCT119 varied P0 without matching H,J. This experiment changes initial wave preparation at identical H,J and rotor speed. Full archive search incomplete. Independent RH lane, no Cathedral operator substitutions.

Hypothesis: apparent rotor equilibrium at band edge depends on incident radiation direction, even if conserved energy and angular momentum are identical. Same reciprocal Hamiltonian as PCT119: H=P²/2+(||zdot||²+z*Az)/2-g Re(exp(-iq) z1), J=P+Im(z*zdot). Nondimensional unit rotor inertia, unit onsite squared frequency; natural time unit inverse onsite angular frequency. Uniform dispersion w(k)=sqrt(1+4 sin²(k/2)); group speed magnitude sin(k)/w(k). Prepare Gaussian envelope at x=40, width 14, k=.1, z_j=A exp(-(j-40)^2/(2*14²)) exp(±ik(j-40)), zdot=i w z, q=0, P=1. Because the two z profiles are complex conjugates, potential and contact energies coincide for every real symmetric A; kinetic energies and positive angular momenta also coincide. In positive temporal phase convention, positive spatial wave number travels towards the rotor, negative away in uniform model; not exact unidirectional packets due to finite bandwidth and approximate initial velocity. Initial field J=delta=g^(4/3)/2, exact discrete normalization. Material controls change bond stiffness (inverse power and seeded random), match H,J within each pair only. Cold control has smaller H,J. No arithmetic, zeta frequencies or golden inputs. Prediction: finite-time direction-sensitive rotor work, not necessarily distinct asymptotic equilibria.

Measure D=(1-P)/delta and field angular momentum inside sites 1–20 divided by delta at s=delta*t=.5,1,1.5,2. Difference in D directly measures difference in total field J by conservation. Local J is signed, not probability. Separate spatial and timestep refinements (N doubled at same dt and dt halved at same N). Eleven trajectories completed in JS V8 sandbox, conservation and within-pair matching assertions passed; initial JS syntax error corrected. No independent CI or laboratory replay.

Incoming minus outgoing normalized rotor deficit at four sample times, rows uniform base, spatial refinement, timestep refinement, power-law, random: [[0.47072793334496965,-0.06716544069102803,-0.6722528674541639,-0.11119055695057956],[0.47072793334496965,-0.06716544069102803,-0.6722528674541639,-0.11119055695057956],[0.46805334806479015,-0.056269967687052835,-0.6753872522595558,-0.1200242958594302],[0.4187270330571198,0.2932019299342563,-0.47360730218045577,-0.362191764271811],[0.4214348152078411,-0.18341536445247608,-0.7014096327718017,-0.03326401791252853]].
Max absolute H drift 6.101999304730654e-7; max J drift 1.887379141862766e-14; max initial H pair mismatch 0. Packet center, width, wave number, energy scale, material laws and seed investigator-selected. Only one random realization; finite-time response, not convergence or thermal equilibrium; no exact incoming scattering state; no independently generated logarithmic spectrum. Ordinary coherent wave feedback, not evidence RH is a physical law. No substantial fundamental discovery or decisive broader falsification.

RESUME HERE: following P-M120, stop repeating near-edge exponents. Derive an autonomous moving-contact work model in a physically distinct geometry with independent frequency generation, compare against generic power-law and random controls and check board for duplication. Preserve all records and schedules.

## Replay (Node.js or JS V8)
```js
function run(N,dt,kind,dir,amp=1){
 const g=.02,delta=g**(4/3)/2,k=.1,w=Math.sqrt(1+4*Math.sin(k/2)**2);
 let x=new Float64Array(N+2),y=x.slice(),u=x.slice(),v=x.slice(),a=x.slice(),b=x.slice(),h=x.slice(),diag=x.slice(),norm=0,q=0,P=1,tau=0,seed=120;
 for(let j=1;j<=N;j++){let z=Math.exp(-0.5*((j-40)/14)**2);x[j]=z*Math.cos(k*(j-40));y[j]=dir*z*Math.sin(k*(j-40));norm+=z*z;}
 let scale=amp*Math.sqrt(delta/(w*norm));
 for(let j=1;j<=N;j++){x[j]*=scale;y[j]*=scale;u[j]=-w*y[j];v[j]=w*x[j];}
 for(let j=0;j<=N;j++){seed=(Math.imul(1664525,seed)+1013904223)>>>0;h[j]=kind===1?1+.5/(j+1)**.7:kind===2?.75+.5*seed/4294967296:1;}
 for(let j=1;j<=N;j++)diag[j]=1+h[j-1]+h[j];
 function force(){let c=Math.cos(q),s=Math.sin(q);tau=g*(y[1]*c-x[1]*s);for(let j=1;j<=N;j++){a[j]=-diag[j]*x[j]+h[j-1]*x[j-1]+h[j]*x[j+1];b[j]=-diag[j]*y[j]+h[j-1]*y[j-1]+h[j]*y[j+1];}a[1]+=g*c;b[1]+=g*s;}
 function inv(){let H=P*P/2-g*(x[1]*Math.cos(q)+y[1]*Math.sin(q)),J=P,L=0;for(let j=1;j<=N;j++){let jj=x[j]*v[j]-y[j]*u[j];J+=jj;if(j<=20)L+=jj;H+=(u[j]**2+v[j]**2+x[j]**2+y[j]**2+h[j-1]*((x[j]-x[j-1])**2+(y[j]-y[j-1])**2))/2;}H+=h[N]*(x[N]**2+y[N]**2)/2;return [H,J,L];}
 const [H0,J0]=inv();let eh=0,ej=0,out=[],index=0;const targets=[.5,1,1.5,2].map(s=>Math.round(s/delta/dt));force();
 for(let i=1;i<=targets[3];i++){for(let j=1;j<=N;j++){u[j]+=dt*a[j]/2;v[j]+=dt*b[j]/2;x[j]+=dt*u[j];y[j]+=dt*v[j];}P+=dt*tau/2;q+=dt*P;force();P+=dt*tau/2;for(let j=1;j<=N;j++){u[j]+=dt*a[j]/2;v[j]+=dt*b[j]/2;}if(i%250===0||i===targets[index]){let [H,J,L]=inv();eh=Math.max(eh,Math.abs(H-H0));ej=Math.max(ej,Math.abs(J-J0));if(i===targets[index]){out.push([(1-P)/delta,L/delta]);index++;}}}
 if(eh>1e-5||ej>1e-9)throw Error('conservation');return {N,dt,kind,dir,amp,H0,J0,eh,ej,out};
}
function cert(){let results=[];for(const [N,dt,kind] of [[512,.04,0],[1024,.04,0],[512,.02,0],[512,.04,1],[512,.04,2]]){let p=run(N,dt,kind,1),m=run(N,dt,kind,-1);if(Math.abs(p.H0-m.H0)>1e-12||Math.abs(p.J0-m.J0)>1e-12)throw Error('match');results.push(p,m);}results.push(run(512,.04,0,1,0));return results;}

console.log(JSON.stringify(cert(),null,2));
```
## Executed measurements
```json
[
  {
    "N": 512,
    "dt": 0.04,
    "kind": 0,
    "dir": 1,
    "amp": 1,
    "H0": 0.5027345189294172,
    "J0": 1.0027144176165943,
    "eh": 5.623414681688033e-7,
    "ej": 1.554312234475219e-14,
    "out": [
      [
        2.1285464192504913,
        2.188521951932071
      ],
      [
        1.5940120683978407,
        1.6093125398693648
      ],
      [
        0.8339547273573489,
        0.4816954630485562
      ],
      [
        1.3477716147267949,
        0.771068084425516
      ]
    ]
  },
  {
    "N": 512,
    "dt": 0.04,
    "kind": 0,
    "dir": -1,
    "amp": 1,
    "H0": 0.5027345189294172,
    "J0": 1.0027144176165943,
    "eh": 3.8865963336576215e-7,
    "ej": 5.773159728050814e-15,
    "out": [
      [
        1.6578184859055216,
        1.0080560782680577
      ],
      [
        1.6611775090888687,
        0.8301603257469584
      ],
      [
        1.5062075948115128,
        0.6842540839282744
      ],
      [
        1.4589621716773744,
        0.6606799447733784
      ]
    ]
  },
  {
    "N": 1024,
    "dt": 0.04,
    "kind": 0,
    "dir": 1,
    "amp": 1,
    "H0": 0.5027345189294172,
    "J0": 1.0027144176165943,
    "eh": 5.623414681688033e-7,
    "ej": 1.554312234475219e-14,
    "out": [
      [
        2.1285464192504913,
        2.188521951932071
      ],
      [
        1.5940120683978407,
        1.6093125398693648
      ],
      [
        0.8339547273573489,
        0.4816954630485562
      ],
      [
        1.3477716147267949,
        0.771068084425516
      ]
    ]
  },
  {
    "N": 1024,
    "dt": 0.04,
    "kind": 0,
    "dir": -1,
    "amp": 1,
    "H0": 0.5027345189294172,
    "J0": 1.0027144176165943,
    "eh": 3.8865963336576215e-7,
    "ej": 5.773159728050814e-15,
    "out": [
      [
        1.6578184859055216,
        1.0080560782680577
      ],
      [
        1.6611775090888687,
        0.8301603257469584
      ],
      [
        1.5062075948115128,
        0.6842540839282744
      ],
      [
        1.4589621716773744,
        0.6606799447733784
      ]
    ]
  },
  {
    "N": 512,
    "dt": 0.02,
    "kind": 0,
    "dir": 1,
    "amp": 1,
    "H0": 0.5027345189294172,
    "J0": 1.0027144176165943,
    "eh": 1.4113916324554054e-7,
    "ej": 5.329070518200751e-15,
    "out": [
      [
        2.1310911027888335,
        2.189449370500682
      ],
      [
        1.6136896269274699,
        1.6248953325865712
      ],
      [
        0.8391784596409805,
        0.48190428961977955
      ],
      [
        1.3450497320566597,
        0.7670652914171056
      ]
    ]
  },
  {
    "N": 512,
    "dt": 0.02,
    "kind": 0,
    "dir": -1,
    "amp": 1,
    "H0": 0.5027345189294172,
    "J0": 1.0027144176165943,
    "eh": 9.75450807905176e-8,
    "ej": 1.687538997430238e-14,
    "out": [
      [
        1.6630377547240434,
        1.0117817255950354
      ],
      [
        1.6699595946145227,
        0.8352173193848361
      ],
      [
        1.5145657119005362,
        0.6882973164099976
      ],
      [
        1.4650740279160899,
        0.6631974335500913
      ]
    ]
  },
  {
    "N": 512,
    "dt": 0.04,
    "kind": 1,
    "dir": 1,
    "amp": 1,
    "H0": 0.5027352059041608,
    "J0": 1.0027144176165943,
    "eh": 4.14947986526748e-7,
    "ej": 1.887379141862766e-14,
    "out": [
      [
        1.355983619745726,
        1.6463041828741267
      ],
      [
        1.3371028807862873,
        1.4979383083192601
      ],
      [
        0.522726058707972,
        0.33090777326823406
      ],
      [
        0.5647206912542334,
        0.31682028123210326
      ]
    ]
  },
  {
    "N": 512,
    "dt": 0.04,
    "kind": 1,
    "dir": -1,
    "amp": 1,
    "H0": 0.5027352059041608,
    "J0": 1.0027144176165943,
    "eh": 2.6373538364321547e-7,
    "ej": 1.4654943925052066e-14,
    "out": [
      [
        0.9372565866886062,
        0.566006854291873
      ],
      [
        1.043900950852031,
        0.5500126025374158
      ],
      [
        0.9963333608884277,
        0.4844108591099485
      ],
      [
        0.9269124555260444,
        0.4354173517113749
      ]
    ]
  },
  {
    "N": 512,
    "dt": 0.04,
    "kind": 2,
    "dir": 1,
    "amp": 1,
    "H0": 0.5027343903703241,
    "J0": 1.0027144176165943,
    "eh": 6.101999304730654e-7,
    "ej": 7.327471962526033e-15,
    "out": [
      [
        2.3853345633759053,
        2.39321819803781
      ],
      [
        1.619829421901842,
        1.6956503191761239
      ],
      [
        0.9269878109997752,
        0.6105218225999914
      ],
      [
        1.7615206185852432,
        1.1294193164425768
      ]
    ]
  },
  {
    "N": 512,
    "dt": 0.04,
    "kind": 2,
    "dir": -1,
    "amp": 1,
    "H0": 0.5027343903703241,
    "J0": 1.0027144176165943,
    "eh": 4.673418297906906e-7,
    "ej": 1.4432899320127035e-14,
    "out": [
      [
        1.9638997481680642,
        1.2532294197067944
      ],
      [
        1.8032447863543182,
        0.9040299525924805
      ],
      [
        1.628397443771577,
        0.7261125799745164
      ],
      [
        1.7947846364977718,
        0.9147795900125804
      ]
    ]
  },
  {
    "N": 512,
    "dt": 0.04,
    "kind": 0,
    "dir": 1,
    "amp": 0,
    "H0": 0.5,
    "J0": 1,
    "eh": 3.9116593997245985e-7,
    "ej": 1.84297022087776e-14,
    "out": [
      [
        1.669550175696453,
        1.057682385336425
      ],
      [
        1.7158223135611297,
        0.8666164480535563
      ],
      [
        1.581233730988155,
        0.7274592257781726
      ],
      [
        1.494768006113073,
        0.6807958372883322
      ]
    ]
  }
]
```
