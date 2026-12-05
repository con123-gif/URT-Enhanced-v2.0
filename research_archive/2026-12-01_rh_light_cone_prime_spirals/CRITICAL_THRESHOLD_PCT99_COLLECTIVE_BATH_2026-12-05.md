# PCT99 — collective defect modes: shared logarithmic bath has rank-one infrared response
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped linear model); P1/G1 OPEN. Manager handoff: no notification recommended. Preserve PCT97–98, especially 801e2d45959f9a740ef9e113131fa26a23c29168 (finite-pulse visibility); prior PCT93–96 rule out simple growth/escape/acoustic selectors, not this collective case. Read root AGENTS, openings of research state/log/protocol/continuity, BOARD and CRITICAL_THRESHOLD, previous PCT98. Cathedral CI PASS 2aa90d1 is unrelated. Auxiliary archive exhaustive search and peer latest notes not completed; no novelty claim. One additive note only, no protected files, other lanes, schedules or gates changed.

Physical hypothesis: two identical defects in a local shared medium might turn marginal logarithmic response into a collective stable hierarchy rather than invisible single-defect poles. Test independent geometry, no prime/zeta inputs. Unit masses, stiffness in k0, time sqrt(m/k0); bulk stiffness A+Laplacian (A=2, fixed longitudinal channel), bare defects A-delta, reciprocal positive contact springs k=1 from each defect to a separate bath site separated by R lattice steps. Periodic bath. Hamiltonian H=(|p|²+q^T K q)/2; K positive since A-delta>0 and spring increments positive; energy conserved in autonomous evolution. No damping, no instability threshold: the following is a sub-band localization threshold, not loss of positivity.

Derivation: reflection parity splits line and bath into even (+) and odd (-) channels. The normalized contact vector w=(e_0±e_R)/sqrt(2) has squared Fourier weights (1±cos(q_x R))/N. At eigenvalue A-b (b>0), bath equation (E+b+k ww^T)x=k w u gives x=k(E+b)^(-1)w u/(1+kG), where G=mean[(1±cos(q_x R))/(E+b)]. Defect equation is b-delta+k/(1+kG)=0. Its derivative is 1+k² mean[(1±cos)/(E+b)^2]/(1+kG)^2>0; it is positive at b=delta. Thus unique below-edge pole iff delta>delta_c=k/(1+kG(0)), interpreting divergent G as infinity. Its line participation Z is reciprocal of this derivative. Fixed longitudinal channel; finite periodic zero mode makes even threshold exactly zero in every finite dimension, which must not be extrapolated to 3D continuum. Odd zero mode cancels exactly, and its threshold is well defined on the finite torus.

In 2D nearest-neighbor square lattice E=4-2cos(qx)-2cos(qy), even numerator tends to 2 at q=0 and hence G+ diverges logarithmically as b→0 in continuum. Odd numerator is O(R² q²) and G- remains finite for each fixed separation; no automatic second shallow bound pole. For any fixed finite number m of distinct defects in the 2D bath the matrix G_ij=mean exp(iq·(r_i-r_j))/(E+b) has common divergent part g(b)11^T, with bounded remainder: subtract diagonal and pair ±q to replace numerator by cos(q·r)-1=O(q²). This is a rank-one divergence, not an m-dimensional logarithmic ladder. The effective contact stiffness is k(I+kG)^(-1); on the subspace orthogonal to the common vector the limiting stiffness is strictly positive for fixed distinct sites (finite positive Green quadratic form there). Consequently only one sub-band mode is forced for arbitrarily small common detuning in this model; the other modes require finite detuning. This is a conventional collective bath result, not a universal no-go for nonlinear or scale-evolving systems.

Discriminating prediction: for isotropic square lattice and 1≪R≪L, G_-(0)=(log R)/(2pi)+O(1) by the continuum radial integral of (1-J0(qR))/q with small-q dispersion E≈q²; therefore odd localization threshold falls approximately as 1/log R, not a universal number. At nearest-neighbor separation exact finite G_-=(1-L^-2)/4 by x/y symmetry and E=2[(1-cos qx)+(1-cos qy)]. In 1D exact G_-=R(1-R/L)/2 from the equivalent cycle resistance (two paths R and L-R in parallel, G half resistance). In 3D the continuum Green integral is finite even for R→∞; threshold does not have this marginal logarithm. Generic E^a controls intentionally alter low-wavevector dispersion (not local microscopic springs for noninteger a). Random anisotropic positive local stiffness controls change transverse coupling; randomness applies to geometry/material choices, not a disordered bath. A=2, k=1, delta values, geometry sizes, exponents and seed were investigator-selected. No 1/2 inserted as target.

Executed in V8 with 45 geometries and 270 parity/detuning tests, including chain/cubic, generic power-dispersion, randomized anisotropy, size controls, and independent real-space eigenvector reconstruction of two local square-lattice modes. All assertions passed. Max root residual 1.3877787807814457e-16; max exact threshold Green check discrepancy 8.881784197001252e-15; 256-square measured G slope 0.15775870402681938, continuum prediction 0.15915494309189535. Real-space residuals [{"s":1,"res":1.1379786002407855e-15,"zerr":1.1102230246251565e-16,"b":0.20408077221397364,"Z":0.771666568605196},{"s":-1,"res":8.81239525796218e-16,"zerr":2.220446049250313e-16,"b":0.16554243902520666,"Z":0.8769408893949953}]. No laboratory test or independent CI replay. Fixed geometry, linear dynamics, finite periodic cells, identical defect parameters and fixed longitudinal channel; no transient measurement, no prime statistics, no zeta mode emergence. Continuum rank-one argument applies for fixed finite cluster; does not cover separations or number of defects scaling with infrared cutoff. Do not infer RH. Retire fixed finite collective marginal-bath hierarchy as unique arithmetic selector. Next: test scale-evolving contact geometry or independent topology-changing wave networks, only after checking prior archive, with actual spectral-weight and conserved-energy controls.

## Reproduction (executed)
```javascript
function experiment(){
 const A=2,k=1,pi=Math.PI; let seed=991205;
 function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 function bath(L,dim,R,a=1,c=1){
  const e=Array.from({length:L},(_,j)=>4*Math.sin(pi*j/L)**2),q=Array.from({length:L},(_,j)=>Math.cos(2*pi*j*R/L));
  const E=[],W=[]; for(let x=0;x<L;x++)for(let y=0;y<(dim>=2?L:1);y++)for(let z=0;z<(dim>=3?L:1);z++){
   E.push((e[x]+(dim>=2?c*e[y]:0)+(dim>=3?e[z]:0))**a);W.push(q[x]);
  }return {E,W,L,dim,R,a,c};
 }
 function calc(B,b,s){let g=0,h=0;const n=B.E.length;for(let j=0;j<n;j++){
  const w=1+s*B.W[j],d=B.E[j]+b;if(d===0){if(w>1e-13)return [Infinity,Infinity];continue}g+=w/d;h+=w/d**2;
 }return [g/n,h/n]}
 function solve(B,delta,s){
  const G0=calc(B,0,s)[0],threshold=k/(1+k*G0);
  if(delta<=threshold)return {threshold,exists:false};
  let lo=0,hi=delta;for(let i=0;i<65;i++){let mid=(lo+hi)/2;if(mid-delta+k/(1+k*calc(B,mid,s)[0])>0)hi=mid;else lo=mid}
  const b=(hi+lo)/2,[g,h]=calc(B,b,s),t=k/(1+k*g),Z=1/(1+t*t*h),res=Math.abs(b-delta+t);
  if(!(b>0&&b<delta&&Z>0&&Z<=1&&res<1e-10))throw Error("root/residue");
  return {threshold,exists:true,b,Z,res};
 }
 let rows=[],maxResidual=0,maxExact=0;
 function test(B,kind,ds=[.3,.65,.9]){
  let gp=calc(B,0,-1)[0],threshold=1/(1+gp);
  const roots=ds.map(delta=>({delta,bright:solve(B,delta,1),odd:solve(B,delta,-1)}));
  for(const r of roots)for(const v of [r.bright,r.odd])if(v.exists)maxResidual=Math.max(maxResidual,v.res);
  if(kind==="chain"){const exact=B.R*(1-B.R/B.L)/2;maxExact=Math.max(maxExact,Math.abs(gp-exact));if(Math.abs(gp-exact)>1e-9)throw Error("chain exact")}
  if(kind==="square"&&B.R===1){const exact=(1-1/B.L**2)/4;maxExact=Math.max(maxExact,Math.abs(gp-exact));if(Math.abs(gp-exact)>1e-10)throw Error("square exact")}
  rows.push({kind,L:B.L,dim:B.dim,R:B.R,a:B.a,c:B.c,Godd:gp,threshold,roots});return rows.at(-1);
 }
 for(let R of [1,2,4,8,16,32])test(bath(256,1,R),"chain");
 for(let L of [32,64,128,256])for(let R of [1,2,4,8,16,32].filter(r=>r<=L/4))test(bath(L,2,R),"square");
 for(let R of [1,2,4,8])test(bath(32,3,R),"cubic");
 for(let a of [.75,1.25])for(let R of [1,4,16])test(bath(128,2,R,a),"power");
 for(let i=0;i<8;i++)test(bath(128,2,1+Math.floor(16*rng()),1,.35+2*rng()),"random-anisotropy");
 // Independent real-space reconstruction for local square lattice; unit line vector in parity channel.
 let check=[];let B=bath(16,2,3),L=B.L,N=L*L;
 for(let s of [1,-1]){
  let d=.9,root=solve(B,d,s),b=root.b; if(!root.exists)throw Error("missing test mode");
  let g=calc(B,b,s)[0],t=k/(1+k*g),v=[];
  for(let x=0;x<L;x++)for(let y=0;y<L;y++){
   let sum=0;for(let i=0;i<L;i++)for(let j=0;j<L;j++)sum+=(Math.cos(2*pi*(i*x+j*y)/L)+s*Math.cos(2*pi*(i*(x-B.R)+j*y)/L))/(B.E[i*L+j]+b);
   v.push(t*sum/(N*Math.sqrt(2)));
  }
  let u=[1/Math.sqrt(2),s/Math.sqrt(2)],loc=[0,B.R*L],res=0,norm=1+v.reduce((a,x)=>a+x*x,0);
  for(let x=0;x<L;x++)for(let y=0;y<L;y++){
   let i=x*L+y,z=(4+b)*v[i]-v[((x+1)%L)*L+y]-v[((x+L-1)%L)*L+y]-v[x*L+(y+1)%L]-v[x*L+(y+L-1)%L];
   for(let j=0;j<2;j++)if(i===loc[j])z+=k*(v[i]-u[j]);res=Math.max(res,Math.abs(z));
  }
  for(let j=0;j<2;j++)res=Math.max(res,Math.abs((b-d)*u[j]+k*(u[j]-v[loc[j]])));
  let zerr=Math.abs(1/norm-root.Z);if(res>1e-10||zerr>1e-10)throw Error("real space check");
  check.push({s,res,zerr,b,Z:root.Z});
 }
 let sq=rows.filter(r=>r.kind==="square"&&r.L===256);
 let slope=(sq.at(-1).Godd-sq[2].Godd)/Math.log(sq.at(-1).R/sq[2].R);
 if(Math.abs(slope-1/(2*pi))>.02)throw Error("log slope");
 return {rows,check,maxResidual,maxExact,slope,predictedSlope:1/(2*pi),n:rows.length,roots:rows.reduce((n,r)=>n+r.roots.length*2,0)};
}
console.log(JSON.stringify(experiment(),null,2));
```
## Complete numerical receipt
```json
{
  "rows": [
    {
      "kind": "chain",
      "L": 256,
      "dim": 1,
      "R": 1,
      "a": 1,
      "c": 1,
      "Godd": 0.49804687499999956,
      "threshold": 0.6675358539765321,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.06923076923076929,
            "Z": 0.40828402366863914,
            "res": 1.3877787807814457e-16
          },
          "odd": {
            "threshold": 0.6675358539765321,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.2560606060606062,
            "Z": 0.6326905417814512,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.6675358539765321,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.4263157894736842,
            "Z": 0.7229916897506926,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.6675358539765321,
            "exists": true,
            "b": 0.183324059434624,
            "Z": 0.8770377151252192,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "chain",
      "L": 256,
      "dim": 1,
      "R": 2,
      "a": 1,
      "c": 1,
      "Godd": 0.9921874999999999,
      "threshold": 0.5019607843137255,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.062073269233350895,
            "Z": 0.3628460261826973,
            "res": 2.7755575615628914e-17
          },
          "odd": {
            "threshold": 0.5019607843137255,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.23256973523264074,
            "Z": 0.5925139408204882,
            "res": 0
          },
          "odd": {
            "threshold": 0.5019607843137255,
            "exists": true,
            "b": 0.07999020014502684,
            "Z": 0.6997728241939917,
            "res": 1.1102230246251565e-16
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.3948259643725536,
            "Z": 0.6991115729339049,
            "res": 0
          },
          "odd": {
            "threshold": 0.5019607843137255,
            "exists": true,
            "b": 0.27350807154152856,
            "Z": 0.8220707563253059,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "chain",
      "L": 256,
      "dim": 1,
      "R": 4,
      "a": 1,
      "c": 1,
      "Godd": 1.96875,
      "threshold": 0.3368421052631579,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.05243096374233491,
            "Z": 0.30655707060945575,
            "res": 0
          },
          "odd": {
            "threshold": 0.3368421052631579,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.20595573896215075,
            "Z": 0.5620612917170985,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.3368421052631579,
            "exists": true,
            "b": 0.14928081425184642,
            "Z": 0.6583343691002463,
            "res": 0
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.3642648796564726,
            "Z": 0.6959885617203369,
            "res": 0
          },
          "odd": {
            "threshold": 0.3368421052631579,
            "exists": true,
            "b": 0.328882078634007,
            "Z": 0.7660530147833836,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "chain",
      "L": 256,
      "dim": 1,
      "R": 8,
      "a": 1,
      "c": 1,
      "Godd": 3.875,
      "threshold": 0.20512820512820512,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.042399114250564446,
            "Z": 0.25792383319033335,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.20512820512820512,
            "exists": true,
            "b": 0.01575701365919638,
            "Z": 0.2676160849041465,
            "res": 1.1102230246251565e-16
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.18782315266784516,
            "Z": 0.5678541977990187,
            "res": 0
          },
          "odd": {
            "threshold": 0.20512820512820512,
            "exists": true,
            "b": 0.17803961328378998,
            "Z": 0.6076272371359603,
            "res": 5.551115123125783e-17
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.34997443360693636,
            "Z": 0.715821015783374,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.20512820512820512,
            "exists": true,
            "b": 0.3465729560690457,
            "Z": 0.7302774919373829,
            "res": 0
          }
        }
      ]
    },
    {
      "kind": "chain",
      "L": 256,
      "dim": 1,
      "R": 16,
      "a": 1,
      "c": 1,
      "Godd": 7.499999999999995,
      "threshold": 0.11764705882352948,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.03535696154938299,
            "Z": 0.2400641252052008,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.11764705882352948,
            "exists": true,
            "b": 0.029836063912714483,
            "Z": 0.2692366905005976,
            "res": 0
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.1833700472551994,
            "Z": 0.5836178984584384,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.11764705882352948,
            "exists": true,
            "b": 0.18304472389783938,
            "Z": 0.5866622307534763,
            "res": 0
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.3483152420585722,
            "Z": 0.7226655223247366,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.11764705882352948,
            "exists": true,
            "b": 0.3482829042777831,
            "Z": 0.7229547896441694,
            "res": 0
          }
        }
      ]
    },
    {
      "kind": "chain",
      "L": 256,
      "dim": 1,
      "R": 32,
      "a": 1,
      "c": 1,
      "Godd": 13.999999999999991,
      "threshold": 0.06666666666666671,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.03307169166728159,
            "Z": 0.24790457029216323,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.06666666666666671,
            "exists": true,
            "b": 0.03277463478963359,
            "Z": 0.2526227771569318,
            "res": 5.551115123125783e-17
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.18320811496677825,
            "Z": 0.5851253648556637,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.06666666666666671,
            "exists": true,
            "b": 0.18320775162654546,
            "Z": 0.5851326504069901,
            "res": 0
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.3482990786242842,
            "Z": 0.7228100536886943,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.06666666666666671,
            "exists": true,
            "b": 0.3482990756994949,
            "Z": 0.7228101073369141,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 32,
      "dim": 2,
      "R": 1,
      "a": 1,
      "c": 1,
      "Godd": 0.24975585937499997,
      "threshold": 0.8001562805235397,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.0013865792102616768,
            "Z": 0.010839659488023366,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.8001562805235397,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.07042216316690003,
            "Z": 0.569829631022185,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.8001562805235397,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.24623543911739726,
            "Z": 0.788891312660815,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.8001562805235397,
            "exists": true,
            "b": 0.09308487514669456,
            "Z": 0.9421496351559472,
            "res": 0
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 32,
      "dim": 2,
      "R": 2,
      "a": 1,
      "c": 1,
      "Godd": 0.3624022201232253,
      "threshold": 0.7339976295029473,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.001285799026495376,
            "Z": 0.00934053373638501,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.7339976295029473,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.051858278241866604,
            "Z": 0.48881612029124766,
            "res": 0
          },
          "odd": {
            "threshold": 0.7339976295029473,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.2174572224235945,
            "Z": 0.7738006078159687,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.7339976295029473,
            "exists": true,
            "b": 0.14530877376125234,
            "Z": 0.9030800880720963,
            "res": 0
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 32,
      "dim": 2,
      "R": 4,
      "a": 1,
      "c": 1,
      "Godd": 0.4730584956151454,
      "threshold": 0.6788596671325008,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.001200306345266351,
            "Z": 0.008155388426949654,
            "res": 0
          },
          "odd": {
            "threshold": 0.6788596671325008,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.03718168368811628,
            "Z": 0.41005176304582514,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.6788596671325008,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.19668541876365203,
            "Z": 0.7801798774435156,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.6788596671325008,
            "exists": true,
            "b": 0.17515689669648332,
            "Z": 0.8564230513511727,
            "res": 0
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 32,
      "dim": 2,
      "R": 8,
      "a": 1,
      "c": 1,
      "Godd": 0.5719703114346728,
      "threshold": 0.6361443296517102,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.001133509151710242,
            "Z": 0.007287329565649847,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.6361443296517102,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.027668879322639436,
            "Z": 0.35216391761760807,
            "res": 0
          },
          "odd": {
            "threshold": 0.6361443296517102,
            "exists": true,
            "b": 0.006764979145035099,
            "Z": 0.5100216514217635,
            "res": 1.1102230246251565e-16
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.18802594035776415,
            "Z": 0.8021051559320703,
            "res": 0
          },
          "odd": {
            "threshold": 0.6361443296517102,
            "exists": true,
            "b": 0.18525915335197585,
            "Z": 0.8220495733710234,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 64,
      "dim": 2,
      "R": 1,
      "a": 1,
      "c": 1,
      "Godd": 0.24993896484375006,
      "threshold": 0.8000390644074418,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00041406296724350077,
            "Z": 0.003856899312713593,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.8000390644074418,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.07039974714182656,
            "Z": 0.5705465413926084,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.8000390644074418,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.24623541881662642,
            "Z": 0.7888918045437299,
            "res": 0
          },
          "odd": {
            "threshold": 0.8000390644074418,
            "exists": true,
            "b": 0.09308509228532375,
            "Z": 0.9421406726849574,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 64,
      "dim": 2,
      "R": 2,
      "a": 1,
      "c": 1,
      "Godd": 0.3631359971695229,
      "threshold": 0.7336025180733581,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00037826595651431645,
            "Z": 0.0032257982001298517,
            "res": 0
          },
          "odd": {
            "threshold": 0.7336025180733581,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.051782518773766106,
            "Z": 0.4911577015299762,
            "res": 0
          },
          "odd": {
            "threshold": 0.7336025180733581,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.21745716089023842,
            "Z": 0.7738021469413585,
            "res": 0
          },
          "odd": {
            "threshold": 0.7336025180733581,
            "exists": true,
            "b": 0.14530886918833535,
            "Z": 0.9030770363414321,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 64,
      "dim": 2,
      "R": 4,
      "a": 1,
      "c": 1,
      "Godd": 0.4760152881301715,
      "threshold": 0.6774997576527871,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00034824307502230524,
            "Z": 0.0027390377800120347,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.6774997576527871,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.03694177759343359,
            "Z": 0.4169354092804947,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.6774997576527871,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.19668523112444386,
            "Z": 0.7801846377324642,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.6774997576527871,
            "exists": true,
            "b": 0.1751570425370203,
            "Z": 0.856419166395716,
            "res": 0
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 64,
      "dim": 2,
      "R": 8,
      "a": 1,
      "c": 1,
      "Godd": 0.5841454489995355,
      "threshold": 0.6312551670249398,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00032372049447678525,
            "Z": 0.0023710072548267544,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.6312551670249398,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.027000318015679856,
            "Z": 0.36860512820876007,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.6312551670249398,
            "exists": true,
            "b": 0.007797107032590142,
            "Z": 0.4689371589428789,
            "res": 0
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.18802501478311157,
            "Z": 0.8021259066294394,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.6312551670249398,
            "exists": true,
            "b": 0.18525998568637686,
            "Z": 0.8220313328749089,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 64,
      "dim": 2,
      "R": 16,
      "a": 1,
      "c": 1,
      "Godd": 0.6824474228316048,
      "threshold": 0.5943722142098045,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.0003044200855712179,
            "Z": 0.0021008112830643317,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.5943722142098045,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.021634423098674894,
            "Z": 0.35923415662218683,
            "res": 0
          },
          "odd": {
            "threshold": 0.5943722142098045,
            "exists": true,
            "b": 0.017454079665935637,
            "Z": 0.42130788923541596,
            "res": 0
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.18669555169668423,
            "Z": 0.8112677738779355,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.5943722142098045,
            "exists": true,
            "b": 0.18663149412205532,
            "Z": 0.8122012746802244,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 128,
      "dim": 2,
      "R": 1,
      "a": 1,
      "c": 1,
      "Godd": 0.24998474121093706,
      "threshold": 0.800009765744211,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.0001273863182682142,
            "Z": 0.0014535313006925064,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.800009765744211,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.07039974385729814,
            "Z": 0.5705467576370703,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.800009765744211,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.24623541881662303,
            "Z": 0.7888918045438346,
            "res": 0
          },
          "odd": {
            "threshold": 0.800009765744211,
            "exists": true,
            "b": 0.09308509229441614,
            "Z": 0.9421406718679015,
            "res": 0
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 128,
      "dim": 2,
      "R": 2,
      "a": 1,
      "c": 1,
      "Godd": 0.3633191868686716,
      "threshold": 0.7335039436339496,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00011410106416146241,
            "Z": 0.0011698693494171311,
            "res": 0
          },
          "odd": {
            "threshold": 0.7335039436339496,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.05178248228429799,
            "Z": 0.49116007083515856,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.7335039436339496,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.2174571608902211,
            "Z": 0.7738021469421922,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.7335039436339496,
            "exists": true,
            "b": 0.14530886918869917,
            "Z": 0.9030770363162721,
            "res": 0
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 128,
      "dim": 2,
      "R": 4,
      "a": 1,
      "c": 1,
      "Godd": 0.4767493946192006,
      "threshold": 0.6771629659329322,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00010329747015626025,
            "Z": 0.0009611485226070156,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.6771629659329322,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.03694142377266657,
            "Z": 0.41695777162982783,
            "res": 0
          },
          "odd": {
            "threshold": 0.6771629659329322,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.19668523112434205,
            "Z": 0.7801846377378285,
            "res": 0
          },
          "odd": {
            "threshold": 0.6771629659329322,
            "exists": true,
            "b": 0.17515704253719028,
            "Z": 0.8564191663857545,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 128,
      "dim": 2,
      "R": 8,
      "a": 1,
      "c": 1,
      "Godd": 0.5871034419267699,
      "threshold": 0.6300786537177334,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00009458612875689283,
            "Z": 0.000807475183424004,
            "res": 0
          },
          "odd": {
            "threshold": 0.6300786537177334,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.02699789672887251,
            "Z": 0.3687537144368227,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.6300786537177334,
            "exists": true,
            "b": 0.007828987916591423,
            "Z": 0.4653125010306784,
            "res": 1.1102230246251565e-16
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.1880250147824637,
            "Z": 0.8021259066628276,
            "res": 0
          },
          "odd": {
            "threshold": 0.6300786537177334,
            "exists": true,
            "b": 0.1852599856870129,
            "Z": 0.8220313328419526,
            "res": 0
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 128,
      "dim": 2,
      "R": 16,
      "a": 1,
      "c": 1,
      "Godd": 0.6946256144008212,
      "threshold": 0.5901008408595169,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00008743094061432633,
            "Z": 0.0006912712896701716,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.5901008408595169,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.021621008169207034,
            "Z": 0.3599906266141954,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.5901008408595169,
            "exists": true,
            "b": 0.01747172354063825,
            "Z": 0.42015860651571346,
            "res": 0
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.1866955516761119,
            "Z": 0.8112677747832747,
            "res": 0
          },
          "odd": {
            "threshold": 0.5901008408595169,
            "exists": true,
            "b": 0.1866314941425789,
            "Z": 0.812201273777537,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 128,
      "dim": 2,
      "R": 32,
      "a": 1,
      "c": 1,
      "Godd": 0.7928036558844509,
      "threshold": 0.5577855649266099,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00008183667605570058,
            "Z": 0.0006069634346128657,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.5577855649266099,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.01992966118627587,
            "Z": 0.3765035063841012,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.5577855649266099,
            "exists": true,
            "b": 0.01961977873169711,
            "Z": 0.3874869458138907,
            "res": 0
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.18666356744938534,
            "Z": 0.8117331791128198,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.5577855649266099,
            "exists": true,
            "b": 0.18666351961309446,
            "Z": 0.8117345799327698,
            "res": 0
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 256,
      "dim": 2,
      "R": 1,
      "a": 1,
      "c": 1,
      "Godd": 0.2499961853027337,
      "threshold": 0.800002441413701,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00004118389532418343,
            "Z": 0.0006020127206437929,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.800002441413701,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.07039974385729647,
            "Z": 0.5705467576370741,
            "res": 0
          },
          "odd": {
            "threshold": 0.800002441413701,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.24623541881662508,
            "Z": 0.7888918045438368,
            "res": 0
          },
          "odd": {
            "threshold": 0.800002441413701,
            "exists": true,
            "b": 0.09308509229441814,
            "Z": 0.9421406718679023,
            "res": 0
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 256,
      "dim": 2,
      "R": 2,
      "a": 1,
      "c": 1,
      "Godd": 0.3633649684929975,
      "threshold": 0.733479312663692,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.000035825944443242196,
            "Z": 0.00045827582652133966,
            "res": 0
          },
          "odd": {
            "threshold": 0.733479312663692,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.05178248228428167,
            "Z": 0.4911600708368233,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.733479312663692,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.2174571608902242,
            "Z": 0.7738021469421977,
            "res": 0
          },
          "odd": {
            "threshold": 0.733479312663692,
            "exists": true,
            "b": 0.14530886918869784,
            "Z": 0.9030770363162733,
            "res": 0
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 256,
      "dim": 2,
      "R": 4,
      "a": 1,
      "c": 1,
      "Godd": 0.47693260523085024,
      "threshold": 0.677078965186564,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00003167810831255465,
            "Z": 0.000359793993804742,
            "res": 0
          },
          "odd": {
            "threshold": 0.677078965186564,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.03694142377150794,
            "Z": 0.41695777178299,
            "res": 0
          },
          "odd": {
            "threshold": 0.677078965186564,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.19668523112434116,
            "Z": 0.7801846377378269,
            "res": 0
          },
          "odd": {
            "threshold": 0.677078965186564,
            "exists": true,
            "b": 0.1751570425371891,
            "Z": 0.8564191663857545,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 256,
      "dim": 2,
      "R": 8,
      "a": 1,
      "c": 1,
      "Godd": 0.5878376302177359,
      "threshold": 0.6297873163913319,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.000028452826110613627,
            "Z": 0.00029113610409750774,
            "res": 0
          },
          "odd": {
            "threshold": 0.6297873163913319,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.026997896682315017,
            "Z": 0.36875372061803396,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.6297873163913319,
            "exists": true,
            "b": 0.007829060208870697,
            "Z": 0.4652924895452713,
            "res": 1.1102230246251565e-16
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.1880250147824613,
            "Z": 0.8021259066628217,
            "res": 0
          },
          "odd": {
            "threshold": 0.6297873163913319,
            "exists": true,
            "b": 0.18525998568701268,
            "Z": 0.8220313328419543,
            "res": 0
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 256,
      "dim": 2,
      "R": 16,
      "a": 1,
      "c": 1,
      "Godd": 0.6975839055281421,
      "threshold": 0.5890725028338945,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00002584838155885968,
            "Z": 0.00024086724622558386,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.5890725028338945,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.021621007417064984,
            "Z": 0.3599907279249486,
            "res": 0
          },
          "odd": {
            "threshold": 0.5890725028338945,
            "exists": true,
            "b": 0.01747172600328223,
            "Z": 0.42015819798809895,
            "res": 1.1102230246251565e-16
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.18669555167611224,
            "Z": 0.811267774783273,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.5890725028338945,
            "exists": true,
            "b": 0.1866314941425818,
            "Z": 0.8122012737775399,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "square",
      "L": 256,
      "dim": 2,
      "R": 32,
      "a": 1,
      "c": 1,
      "Godd": 0.8049826079457925,
      "threshold": 0.5540219587700493,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00002373133879952822,
            "Z": 0.0002035041214392563,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.5540219587700493,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.01992965012157738,
            "Z": 0.3765048484708531,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.5540219587700493,
            "exists": true,
            "b": 0.01961979051424341,
            "Z": 0.38748548206636585,
            "res": 0
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.18666356744938573,
            "Z": 0.8117331791128214,
            "res": 0
          },
          "odd": {
            "threshold": 0.5540219587700493,
            "exists": true,
            "b": 0.18666351961309297,
            "Z": 0.8117345799327659,
            "res": 0
          }
        }
      ]
    },
    {
      "kind": "cubic",
      "L": 32,
      "dim": 3,
      "R": 1,
      "a": 1,
      "c": 1,
      "Godd": 0.16666158040364826,
      "threshold": 0.8571465940054479,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.000030380871899922037,
            "Z": 0.00016803066360750237,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.8571465940054479,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00028437289073494606,
            "Z": 0.0031261690832281403,
            "res": 0
          },
          "odd": {
            "threshold": 0.8571465940054479,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.12216190823328338,
            "Z": 0.8888766858663327,
            "res": 0
          },
          "odd": {
            "threshold": 0.8571465940054479,
            "exists": true,
            "b": 0.041651333733298934,
            "Z": 0.9728221152864686,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "cubic",
      "L": 32,
      "dim": 3,
      "R": 2,
      "a": 1,
      "c": 1,
      "Godd": 0.2098212608682506,
      "threshold": 0.8265683802600159,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.0000297420475394103,
            "Z": 0.00016103913323838146,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.8265683802600159,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00023690349414754456,
            "Z": 0.0021720121858864443,
            "res": 0
          },
          "odd": {
            "threshold": 0.8265683802600159,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.10032330784900684,
            "Z": 0.8854443063495089,
            "res": 0
          },
          "odd": {
            "threshold": 0.8265683802600159,
            "exists": true,
            "b": 0.0699398979550046,
            "Z": 0.9558487512956484,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "cubic",
      "L": 32,
      "dim": 3,
      "R": 4,
      "a": 1,
      "c": 1,
      "Godd": 0.232358970373108,
      "threshold": 0.8114518772864053,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00002941903664689647,
            "Z": 0.00015756061722477477,
            "res": 0
          },
          "odd": {
            "threshold": 0.8114518772864053,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.0002179023101223216,
            "Z": 0.0018383307048084646,
            "res": 0
          },
          "odd": {
            "threshold": 0.8114518772864053,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.08986388446875676,
            "Z": 0.8937744033132045,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.8114518772864053,
            "exists": true,
            "b": 0.0820307242511707,
            "Z": 0.9361478033407112,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "cubic",
      "L": 32,
      "dim": 3,
      "R": 8,
      "a": 1,
      "c": 1,
      "Godd": 0.2423869710014442,
      "threshold": 0.8049021950012365,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.000029277589040289568,
            "Z": 0.00015604947389313796,
            "res": 0
          },
          "odd": {
            "threshold": 0.8049021950012365,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00021040239318419115,
            "Z": 0.0017143129194904059,
            "res": 0
          },
          "odd": {
            "threshold": 0.8049021950012365,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.08664809370752341,
            "Z": 0.9064350253082973,
            "res": 0
          },
          "odd": {
            "threshold": 0.8049021950012365,
            "exists": true,
            "b": 0.08546574173201776,
            "Z": 0.920298378612318,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "power",
      "L": 128,
      "dim": 2,
      "R": 1,
      "a": 0.75,
      "c": 1,
      "Godd": 0.3410687000811503,
      "threshold": 0.7456739538693941,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00008531711995268796,
            "Z": 0.000662129878167136,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.7456739538693941,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.06642439634746261,
            "Z": 0.6699509944536661,
            "res": 0
          },
          "odd": {
            "threshold": 0.7456739538693941,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.25801403715314897,
            "Z": 0.8241475675419864,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.7456739538693941,
            "exists": true,
            "b": 0.14315700598416342,
            "Z": 0.9333053323115851,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "power",
      "L": 128,
      "dim": 2,
      "R": 4,
      "a": 0.75,
      "c": 1,
      "Godd": 0.5121155539929768,
      "threshold": 0.6613251198688778,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00007621725197354498,
            "Z": 0.0005285259375048238,
            "res": 0
          },
          "odd": {
            "threshold": 0.6613251198688778,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.032053719904718,
            "Z": 0.5558187644822153,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.6613251198688778,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.2168430048696181,
            "Z": 0.8314852888733784,
            "res": 0
          },
          "odd": {
            "threshold": 0.6613251198688778,
            "exists": true,
            "b": 0.2022750957539154,
            "Z": 0.878384647285922,
            "res": 0
          }
        }
      ]
    },
    {
      "kind": "power",
      "L": 128,
      "dim": 2,
      "R": 16,
      "a": 0.75,
      "c": 1,
      "Godd": 0.595529717862457,
      "threshold": 0.6267510963943106,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00007245249296622936,
            "Z": 0.0004776666140773936,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.6267510963943106,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.019734275603797452,
            "Z": 0.5210954014570343,
            "res": 0
          },
          "odd": {
            "threshold": 0.6267510963943106,
            "exists": true,
            "b": 0.013689887612262364,
            "Z": 0.6333210952378788,
            "res": 0
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.21000469307233333,
            "Z": 0.8514118461294613,
            "res": 0
          },
          "odd": {
            "threshold": 0.6267510963943106,
            "exists": true,
            "b": 0.2097126234318593,
            "Z": 0.8536445066243232,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "power",
      "L": 128,
      "dim": 2,
      "R": 1,
      "a": 1.25,
      "c": 1,
      "Godd": 0.19175914712928827,
      "threshold": 0.8390957203129524,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.0009429758991846885,
            "Z": 0.019097590042674365,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.8390957203129524,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.0765950834252701,
            "Z": 0.5061552098099714,
            "res": 0
          },
          "odd": {
            "threshold": 0.8390957203129524,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.23902858052518522,
            "Z": 0.7520684613760498,
            "res": 0
          },
          "odd": {
            "threshold": 0.8390957203129524,
            "exists": true,
            "b": 0.05438065853900992,
            "Z": 0.9312578178775601,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "power",
      "L": 128,
      "dim": 2,
      "R": 4,
      "a": 1.25,
      "c": 1,
      "Godd": 0.5035046371426888,
      "threshold": 0.6651126809295607,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.0005561115056754377,
            "Z": 0.01027624319536319,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.6651126809295607,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.04357745792693102,
            "Z": 0.35343036138897826,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.6651126809295607,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.1842868015944203,
            "Z": 0.7245117589231628,
            "res": 0
          },
          "odd": {
            "threshold": 0.6651126809295607,
            "exists": true,
            "b": 0.15735139818904637,
            "Z": 0.8196948608924755,
            "res": 0
          }
        }
      ]
    },
    {
      "kind": "power",
      "L": 128,
      "dim": 2,
      "R": 16,
      "a": 1.25,
      "c": 1,
      "Godd": 1.0819537295423483,
      "threshold": 0.4803180713434099,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.0002511785313664101,
            "Z": 0.0037686026746759924,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.4803180713434099,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.026477896181371634,
            "Z": 0.30721292472992384,
            "res": 0
          },
          "odd": {
            "threshold": 0.4803180713434099,
            "exists": true,
            "b": 0.025347212594947467,
            "Z": 0.33039657505934733,
            "res": 0
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.1720311688740807,
            "Z": 0.7613148072621286,
            "res": 0
          },
          "odd": {
            "threshold": 0.4803180713434099,
            "exists": true,
            "b": 0.17212748460254906,
            "Z": 0.760724366350049,
            "res": 0
          }
        }
      ]
    },
    {
      "kind": "random-anisotropy",
      "L": 128,
      "dim": 2,
      "R": 7,
      "a": 1,
      "c": 0.9582309926860034,
      "Godd": 0.5764395145937663,
      "threshold": 0.6343408616331788,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00009800517269647989,
            "Z": 0.0008659492500292578,
            "res": 0
          },
          "odd": {
            "threshold": 0.6343408616331788,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.0302011823154838,
            "Z": 0.3865855197295638,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.6343408616331788,
            "exists": true,
            "b": 0.00657565003936697,
            "Z": 0.4843614353579503,
            "res": 1.1102230246251565e-16
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.19163996394139976,
            "Z": 0.7984975351915307,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.6343408616331788,
            "exists": true,
            "b": 0.1871655943788228,
            "Z": 0.8263366628955903,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "random-anisotropy",
      "L": 128,
      "dim": 2,
      "R": 2,
      "a": 1,
      "c": 1.2996773374266923,
      "Godd": 0.32835764733120465,
      "threshold": 0.7528093070485151,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00009910752905993984,
            "Z": 0.0008871530573286698,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.7528093070485151,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.038627999433946,
            "Z": 0.4377283597121331,
            "res": 0
          },
          "odd": {
            "threshold": 0.7528093070485151,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.19922016176699947,
            "Z": 0.7717268529233762,
            "res": 0
          },
          "odd": {
            "threshold": 0.7528093070485151,
            "exists": true,
            "b": 0.12935731791633054,
            "Z": 0.9074343312558387,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "random-anisotropy",
      "L": 128,
      "dim": 2,
      "R": 2,
      "a": 1,
      "c": 1.0936357750557364,
      "Godd": 0.3511871308664492,
      "threshold": 0.7400899380670904,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00010824817487606586,
            "Z": 0.0010552303434304426,
            "res": 0
          },
          "odd": {
            "threshold": 0.7400899380670904,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.04714192413886893,
            "Z": 0.474261916996762,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.7400899380670904,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.2112305183106435,
            "Z": 0.7732483458023127,
            "res": 0
          },
          "odd": {
            "threshold": 0.7400899380670904,
            "exists": true,
            "b": 0.1399031997687074,
            "Z": 0.9046169893701999,
            "res": 0
          }
        }
      ]
    },
    {
      "kind": "random-anisotropy",
      "L": 128,
      "dim": 2,
      "R": 7,
      "a": 1,
      "c": 0.4230433673597872,
      "Godd": 0.8056131465240876,
      "threshold": 0.5538284886355969,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00018285273412814944,
            "Z": 0.00281410544771078,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.5538284886355969,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.06772872191261167,
            "Z": 0.5432889485913579,
            "res": 0
          },
          "odd": {
            "threshold": 0.5538284886355969,
            "exists": true,
            "b": 0.05127370036372263,
            "Z": 0.64349127568098,
            "res": 0
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.24227041601992277,
            "Z": 0.7948854749157277,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.5538284886355969,
            "exists": true,
            "b": 0.23847565336421667,
            "Z": 0.81485906971874,
            "res": 0
          }
        }
      ]
    },
    {
      "kind": "random-anisotropy",
      "L": 128,
      "dim": 2,
      "R": 8,
      "a": 1,
      "c": 1.9816927555017174,
      "Godd": 0.4334326966059377,
      "threshold": 0.6976260569246023,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00007610206666413795,
            "Z": 0.0005254917177512752,
            "res": 0
          },
          "odd": {
            "threshold": 0.6976260569246023,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.007994675320521765,
            "Z": 0.16489993560714977,
            "res": 0
          },
          "odd": {
            "threshold": 0.6976260569246023,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.14361937878731862,
            "Z": 0.7923459478112258,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.6976260569246023,
            "exists": true,
            "b": 0.13999234189586834,
            "Z": 0.8225811450130963,
            "res": 0
          }
        }
      ]
    },
    {
      "kind": "random-anisotropy",
      "L": 128,
      "dim": 2,
      "R": 15,
      "a": 1,
      "c": 2.318574963975698,
      "Godd": 0.4680793454943878,
      "threshold": 0.6811620932268084,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00007079666825429321,
            "Z": 0.00045521590391568283,
            "res": 0
          },
          "odd": {
            "threshold": 0.6811620932268084,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.003526260684496776,
            "Z": 0.08475879938778107,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.6811620932268084,
            "exists": false
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.13188369685076462,
            "Z": 0.8020780838831362,
            "res": 0
          },
          "odd": {
            "threshold": 0.6811620932268084,
            "exists": true,
            "b": 0.13165356198641998,
            "Z": 0.8058255335661982,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "random-anisotropy",
      "L": 128,
      "dim": 2,
      "R": 6,
      "a": 1,
      "c": 0.8935320190154016,
      "Godd": 0.5679658104535865,
      "threshold": 0.6377690083119328,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00010352376005595346,
            "Z": 0.000964309981776721,
            "res": 5.551115123125783e-17
          },
          "odd": {
            "threshold": 0.6377690083119328,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.03511973038952246,
            "Z": 0.4121800020177985,
            "res": 0
          },
          "odd": {
            "threshold": 0.6377690083119328,
            "exists": true,
            "b": 0.005566187240264676,
            "Z": 0.5119485614508258,
            "res": 0
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.19755325926577666,
            "Z": 0.7938495047458096,
            "res": 0
          },
          "odd": {
            "threshold": 0.6377690083119328,
            "exists": true,
            "b": 0.1902266426555977,
            "Z": 0.8321707812973329,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    },
    {
      "kind": "random-anisotropy",
      "L": 128,
      "dim": 2,
      "R": 9,
      "a": 1,
      "c": 1.2130182095803321,
      "Godd": 0.5566138257891161,
      "threshold": 0.642420093816818,
      "roots": [
        {
          "delta": 0.3,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.00008668467308988817,
            "Z": 0.0006799627966963691,
            "res": 0
          },
          "odd": {
            "threshold": 0.642420093816818,
            "exists": false
          }
        },
        {
          "delta": 0.65,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.019147005028742614,
            "Z": 0.30512486681228834,
            "res": 1.1102230246251565e-16
          },
          "odd": {
            "threshold": 0.642420093816818,
            "exists": true,
            "b": 0.0023374889474704775,
            "Z": 0.35046744065661023,
            "res": 1.1102230246251565e-16
          }
        },
        {
          "delta": 0.9,
          "bright": {
            "threshold": 0,
            "exists": true,
            "b": 0.17490101970288213,
            "Z": 0.803727604443946,
            "res": 0
          },
          "odd": {
            "threshold": 0.642420093816818,
            "exists": true,
            "b": 0.17304705985295699,
            "Z": 0.8193917246947833,
            "res": 1.1102230246251565e-16
          }
        }
      ]
    }
  ],
  "check": [
    {
      "s": 1,
      "res": 1.1379786002407855e-15,
      "zerr": 1.1102230246251565e-16,
      "b": 0.20408077221397364,
      "Z": 0.771666568605196
    },
    {
      "s": -1,
      "res": 8.81239525796218e-16,
      "zerr": 2.220446049250313e-16,
      "b": 0.16554243902520666,
      "Z": 0.8769408893949953
    }
  ],
  "maxResidual": 1.3877787807814457e-16,
  "maxExact": 8.881784197001252e-15,
  "slope": 0.15775870402681938,
  "predictedSlope": 0.15915494309189535,
  "n": 45,
  "roots": 270
}
```
