# E1 — polarization-protected dark sectors and constructive singlet recoil
9 December 2026, 17:48 UTC. Conditional candidate for Independent Audit and manager replay. No physical gate closure, RH paused, no measured inputs, fitted parameters or target insertion.

## Provenance
NOV7 original geometry research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348. Materialized from Dec9 excitation replay; hash checked in code. Only geometry prefix excluding Delta and eta executed. Read AGENTS, STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd, PROGRAMME, registry relevant openings, assignment 133500Z and latest manager 161309Z REPORT d53266dcbd3494468cad08a10cbb6e0580038002, sibling Entropy Dynamics 173821Z REPORT 0e22a36b3ec5b9bece8f82c10500426791ee678a. Own prior 165212Z CHECKPOINT blob 4bcb0ee6cc0f6de89ebf31889ca3f363e0a350d1 and 155207Z blob 3cdc9b7f2f37150ba448e50a8ad12a4bc8c56350 read. Library title search did not find previous worker bundles, verified branch records used. Dec9 excitation replay collision README and Dec8 hidden exchange/charge report inspected. Earlier seven archives inspected in preceding runs according to prior checkpoints, not all reread here. Historical/CI reconciliation incomplete. E2 and current T2 finite-step stress are distinct from this canonical model.

## Exact symmetry within scalar-kinetic extension
Prior 155207Z native rank result: lambda=6 eigenspace has 8 coordinates, 5 bright and 3 F-null dark, F=C Plinear. Portal h_a=(Fz)^T diag(P_a)(Fz) and dependent history/entropy potentials do not see dark coordinates. K_D=6I. Canonical complex unit kinetic norm, scalar covariant hopping and shared compact U(1) link rotor imply global U(3) on these three dark coordinates at every clock site. This holds for all 24 clock sites, windings and other bands if no additional non-scalar derivative or source is introduced: norms invariant, Fz unchanged, rotor neutral under U(3). Gauss projection commutes. In a symmetry-preserving quantization all U(3) isotypic projections conserved.

Neutral dark particle-antiparticle pair transforms as 3 tensor conjugate(3)=1+8. Coefficient matrix A with Frobenius norm 1 has singlet projection tr(A) I/3 and singlet weight |tr(A)|²/3. Dark-free final states are trivial representations. Thus their probability at any time is bounded above by the initial singlet weight when other initial degrees are U(3)-trivial. Off-diagonal and diagonal traceless adjoints cannot disappear entirely. Product polarization singlet weight <=1/3; fully mixed 3x3 pair weight 1/9. This does NOT exclude bright/hidden creation with dark spectators. Neutral adjoint needs at least two dark excitations in a free Fock readout. No physical clock, inertia or reservoir selected. Exact conditional symmetry argument, inherited rank proof and independently checked numerical rank.

## Full lambda=6 pair recoil
All 5 bright, 3 dark vertex polarizations and 8 hidden modes, one open bond retaining two-neighbor diagonal stiffness, gauge away open phase, e=Q0, total charge zero and electric kappa e²/2. kappa=1 nominal, .5 and 2 controls, not derived. r=pi/e, omega=sqrt(6+2r²), Omega=sqrt(mu+2r²), mu=18x4,16x4. X=a+b†, Y=c+d†. H0=sum free energies plus electric term. Hop=-sum J_i(X1†X0+h.c.), J_i=r²/(2 frequency_i); V3=-sum(Y†_a B_a+h.c.)/(2 omega sqrt(Omega_a)), V4=sum B_a†B_a/(4 omega²), B_a=X^T T_a X, T_a=F^T diag(P_a)F. Perturb epsilon Hop+epsilon g V3+epsilon²g² V4, g=1 equal stripped gains and g=0 control; physical gain choice not derived.

128 oriented +/- vertex link pairs at E0=2omega+kappa/2, isolated in reduced free model for controls (same-site pairs lower, hidden neutral pairs, charge-neutral mixed triples and 4+ vertex excitations higher). P V1 P=0. H2=P Hop Q(E0-H0)^(-1)Q Hop P+g² P[V4+V3 Q(E0-H0)^(-1) Q V3]P. Cross terms vanish by hidden parity. Enumerate all one-hop intermediates (4105), no cutoff required for coefficient. Portal preserves site charge; shift is sum of local one-particle shifts modulo common vacuum:
L=sum_a T_a²/omega² [1-(1/Omega_a)(1/Omega_a+1/(Omega_a+2omega))].
Because B=aTa+2 b†Ta+b†Tb†, relative one-particle B†B expectation gives 4 T²; cubic mixed path costs Omega and stimulated pair path costs Omega+2omega, both give 4 T² after vacuum subtraction. Independent literal Fock computation (1448 intermediates) confirms L to 1.04e-17. Bright shifts .00754372 (3), .01772198 (2); dark zero. Native P3/P5 tensor norms squared .00377803/.54134040, not decay rates.

Cross dark-dark to bright-bright hopping block has rank two for these controls. Only trace singlets in each orientation connect; normalized block sqrt(15)*[[c,d],[d,c]], c=J²[(2omega+kappa/2)^(-1)-(2omega+3kappa/2)^(-1)], d=J²[(2omega+kappa/2)^(-1)-(2omega-kappa/2)^(-1)]. Shared intermediate vacuum 0 and double pair energy 4omega+2kappa same orientation, 4omega opposite orientation. Local pair hops cannot change polarization. All 3x5 equal entries give sqrt(15); code checks both singular values and entries against virtual matrix. kappa=1 singular values .01000439,.00156577. kappa=0 requires degenerate onsite pairs, so not extrapolated. Finite adequate symmetry-preserving Fock truncation permits standard weak perturbation expansion; infinite interacting operator spectral expansion not certified. Two effective coherent channels, not independent polarization-remixing rates.

## Executed results
30 unitary H2 trajectories, 5 starts, g=0/1, kappa=.5/1/2, tau=epsilon²t in [0,3000], 3001 points. At kappa=1,g=1 dark singlet sampled max bright pair probability .24186494 and diagonal-ensemble average .12760517; both adjoints <1.8e-27. Portal-off max .93671624 and average .46875. With kappa=.5/2 at g=1 singlet maxima .11029333/.48897860. Native portal shifts detune but do not eliminate singlet recoil. Bright singlet inverse conversion at kappa=1,g=1 max dark .19998617. Norm/energy residual <4.3e-14/<1.3e-14 (H2 offset). Sampled maxima not proven suprema. Three additional preparations matched mean H2 .0283565411443983 by midpoint of overlap of 2x2 orientation-compression energy intervals, not a measured target: singlet max .24186494, both adjoints <1.8e-27. Different energy variances .0405589/.0423208, hence not same sharp microcanonical shell. No bath flux or temperature imposed; no attractor, physical residence fraction or full collision integral demonstrated.

## Manager register
E1-POLAR owner Energy Exchange, checker Independent Audit: independently reproduce U(3) selection and rank-two recoil. Include dark spectator final states and other bands; resolve conserved U(3) sectors in collision kernel instead of uniform remixing. Need B1/J1/T1 common charge/current, physical clock and inertia, actual rates and occupation/event fraction with residence times from same-sector preparations. Full 24-link Gauss model and independent replay outstanding. E2 ready for next rotation, coordinate common-scale kinetic action with T2 173821Z finite-step positive link work and L2; derive normalized absolute stress without arbitrary vacuum subtraction. No physical gate closure, no fresh CI, no independent lab validation. No original files, workflows, schedules or RH archives changed. No qualifying notification.

## Reproduction
Extract payload between markers to code.tgz (base64 decode). Expected SHA256 8f31cb1770f28c2a6cf08bf8d3b48dd156c9807d19f0033f4e75106eccec52ef. tar xzf code.tgz; git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py; OPENBLAS_NUM_THREADS=1 python polarized.py nov7.py > replay.txt. Python 3 NumPy SciPy. results.txt is exact local executed stdout; last digits platform dependent. All final assertions passed. No original source republished.

BEGIN_PAYLOAD
H4sIAAAAAAAAA+xaa3ejSJLtz/yKPNMfADmFeYPspo/L9Tg9MzVdVdPVNX2OVuODUErGRqAGpLJndv773sgECcuuR+/u9H5Z1UNA
Rj4i4saNyESbqkjr/B9iYW3uv/k3fWx8Qt+X3/jQtxMFTnfvOkHgfeMEnh16juu73je247lB8A2z/10LGn62TZvWjH1TV1X7Obkq
za+a67QWi99jVb/b5w9/+MOPaZvvBCvS9XyRJiHbKEjgaVWOa9FUxU4sWPuxGhd5eTvepHnNxHIpMtltcV+m6zxrLO2v2/KMvXn7
8sfL189+uvrx579cvf/hry+fvfgpcdjmvr2uyn5oiTZ2uknb69O2Oi2rXYQH2vOqXOQ0a1qwLC2rMs9wtS3zlt3mpWjzjK3TpuGs
KgWrNqJkddVWNaNlcbYRdbut50qZVZqXWBK00/L1pqpb1tw3vNnON3WVCYyRtxCvqqLha6xCW9bVmtF6inzOuh5vqaG7LrdrrDht
WLlRsk2Wb+4tzJwWq76DyFfXw9Zmk9aN6FuzqrrCXHV+p20SGtvAkqy0Xu2mzsw8x+CNoHXu12hl1yK7vaq27WbbGlN9lbc616/T
5npczW9gfp03bW1szBlvxV2bvK+3wrTwKN8YZpLo0dJ15vNA2IvM99O5PU/DNJrHvmOHwvP9ZZzZE9fzY10rm+Sf/zpn4k5khv4f
pW7dVHlp3LEljHvHcvjNqkW6uKJpDEyxKfLW0L9lr9CelvcssMdZBS1LUZKe600h7tgO2uCrgQ/TWjen9kx1hM1EY5gsX7Kyatmd
RQHYNh9zWMTQX4iiTRPoKejLNE1eNqbW2Ua16rIfVlU22p+TspnqL/TZRfd9Qt/P53W+WAl9ds7yRZNMb6QmK9UHhhTVWp9Zu7TY
ypVQ4w011mm5EsZqqlfLZSNafcYH1ye4/qDPTAz6Ss76vJv1LWkEFdHwkf+cEAqMP0/LjZXfXRmYn+OfSR7+Ofl5esbTeWN8HIfm
d44YxzPtijc7/uE6gbxCk9XsFsari5/5clsUCjFAQ/IqLRqhBrn4cG29p1VAqjfNzxbIaSMApSSJ4ZQFgLQ2mt33mMWxAYdAe0tz
ZFWxXZdXsHl2a0zlWqUO+glhidaJIbDKsX82k4ZpyDCGxwM0ae9pCIHQwtj6MuXLnC9vxt+n+Y3O3/JX/NUBxwd9yqpeG+8xZnDG
z2ZSb8fVamlDabVqLVYpjdz8WrdGeOKO6lGNkd6s9w9LQuBGpIgDJ7a4E1oz7pt7yWUtfm1IuL6aHkTluDw2+Zs1ZvlTAtlTwx1J
YVP7y1AXaMDTm1tS5Vbn7/l7U3v9oJ1DYvw96Wk4Y8M5fbM2R/LrxDk18L87krMBsKfyYjRy+V9M7Vv2/JpAxYDI1XXL5mmTN6yt
WHstiMbG82pxz4gfwHTwhiilhMXeX0NuUYlGgr0RBeKdpWwD1dJaUrOlgbH5B4W319OzgJ8FhLJ3ct33wojppnuefDhn748Vzm/5
TQGVbwtS+R1/hw6vk3fW+4vXF++0TZ2XiPImL1dbRDBT4cJegXV2EOyalY3Zdb5YgI/JtFtRZrlodK6aYKiD8JHCzXW+bJmhbGPq
HAodhDuZt97p24C9qqu5KPMtmaMGv/66pUysc8LHVqLLn8Hk5uEB8EsPDoDE4NYatGZ+b8MtP7VpC2puWINpKL1tQVqsWrIqy7ab
HE/W1UI0IMU0u5bXiIMF+KxI56JomNEgg/BmI0hX3uSr0rS0hViCcO4MhLx6dMZqgaSEAGpGTniSmyP3hBq0DJXESpBD2rwQA3jv
MVwRSwK77uhwM+OuOer7TB0+dmYIBciYGln+ieEk1tFOIrS6amM0LVaXgc9bYZ5pDJ8yaVoQwxZWz2GvXVLkTQs5U7aCp5X0GdtZ
6QZpdyHFOs2k4QxlRWMHvqZ82gXtibMfokwS+6zr8iPU4bYlm3ZY6braCRrywYi7ByOp1WP24p4UqDZNt/YscdRAxFW9XkRZEFES
9EGXu+RI93OWjZK7vUiXjrKnFtk9Qu8M0PklSU/mf1+kq5Woz9kv3VWSdhcnc4s9o4UyCetxi7pJLFuFjl8kNiBo9vNMjR4xtikb
+P6BAzhjSfRwJnuLUtQraYDbTv190bA2FKSmuaLtnGwAF8LsUlAkn5Qh1fPvPPfgUxIl5BwPdnI7EiNx6mqSpJLpA99PB3rQpTNu
+A10mJnmIZGoDOuah2HVk/hRFo4p0ZZJIUpDzjYIZDxCRu4eQ0PHjeGWZ0XBdjlqQCIWiu4G6iB4EcoEB5SM19VmAzbDLY0DCsUE
FYqY7JZl2xZ5npVCLFCcapBMpjPtaJEINVj9kS7kCXqY8jk93leWFuq4xTZrDeV0lcD5L9IwOZfVmvIiZusDyzAwisnHf4LpTUof
b0oiGqxvjuoXvCjqNKOlyxS/yGtKC0SGVByLO9BRK5MDk38FinVqKcTpP0RddWaxNIwG9c5Vx17RY52kSkN/9Hrm/OZpPZVgYHJF
PokyDcGLap730xRq33QFQHCWVWWbl1uhdcELmMtSQ9pJmedsH9lbvuPXn7OujBy6vDlcxifpPoC6sciQB1vLUWHtfmlUHajs3dcd
b9bTFI4wO/6Rpqf4wyrWPQWhQEf5vF8qiIdnFWUCUBmJHWiopegDiSQPiGxIQdkZRpsquVmCawsXRtfPNk+yEQ09JKV/3p7t5Ly3
fCeBjj4w0rorscnyO1NWgf6/pBJdjBgKDEoTfstfdtrU1Ue5GahrgkiW0f+7HYGkV/CGN7L8FtgUAY6t6IbqTSyF7tVqji3WL21v
ky6m7/uaXg2lHSyyb8HCzvBvej+TpIDLveXquvepEjCx7v7JjYnl9zc71eVvyWEzZhi7HTfqmmcZkpcsohOjn4BLrlHamabVVllT
G2Ai1DqUbNO6Tu+N6cvxkJgVQfRLHuzsyBXoaHZVCFwSDR1p/A2F19+s9bZoc0IHqkuSRt1MqWgmp1cTqmXJ9T0cE3zxRxQppCrt
xBSzEdUtsZNuZXnTVVWvOdtSZQfOgIvYMi+JZYgxJN1I4kznqIh6yviWvetYBjXTZZfq2OWp4avy/e+UPvIyK7aolKhGS4txVS9E
TZNQqHe81bD5vcrj1HBpaZcSGD0JPSKctlHQ++8QT88cn+INe8jKNphD3ezB2TYPqMLkewojGKmF9xIt4hjmS1Q6twdpkEdIgk8k
vBn7FsxU37JGsTZRB/CPhTpqpAfZ9a4b4q5LZjN45Ij+FZ4R32REAJJ1mjbk98v/lJ78/lzNMJg0S8uMKlqMu8iXS1GjfkcEvvMJ
4ZQ2GsOIsYsypYNaKXg5ILZFMh1EeTPEv1znoTj7rPfioffe+VOy84ksWnajxfRmJonwDlZVZlBeXSBN9pRiAoujfu9lakWVpYVM
dAYx8s7ck7PsiRZJj0VhUO3Tl49d5Yh66zkvM05x3vMl1YP9oNzhXaY4sQJTw8KL9F4sknf+yXOqotTt+LATG/XPpmNZtmuHXfI6
vTMojPe9Xpv9HrnbCRVkMwStnF1FtRKGy+/gtCajXWGZ3XNVIazFIpfczsAK+Xq7Jr6qcE3+lnump+bs9CUSebk/3etLpg5bVHTQ
2RDtSBHUCxXiD7dztSjUGRx2uVm1XgPUuzTbbtdEIrcIl/R7GyRSFbJEgwNYVeegK9RpdJDH6HwRG2ApmdiMdpTAOTbDYkU0K3lM
FUVSEtNUqrZu2p3IZDFw04Xw7gDhEmlg2oxC/yQfxSc3s8Tptxs77QUxoYSaGoKiN38UsQHFwGlfGHimdvl13QadAJUX6eIm6eUD
HuIJnLVKjMOzwBz3NyEEDt2B6svNthb7/vhD7nI7C6aKYMlJZNbhOW5D2+qKDg1hL/KVrAcl/ciNH0wKd6mN+Fh9Wdoc/JUMjPbl
Mj54VMYHtHX57ePwxxsCejbTXpPTya23NRiniy+175dPXvN9zJknR2KgmNcdjd3SuFMr4I7FXWum4PIDLwFtvljvY15uMTiCAAVS
H/C3p66qIr7tkyey3bZI5XozYK0ZDy3PCCWFaPtQOpfnCF2KxiaRjkvTWqCaQoR1lU+W/Glq0/EFHTEZw4nHg3tvRE+oGvka8bEU
Hm4aiQCGSLr44eIBCDNFQ97TfZwn+yyGfUAkO1Hfd0aZF0RcpOY91RALQUyVlwh7VAR0HNZ+rPbGonKBCEzVfoeSBlUJUhuSh7IT
DZz80J+1El45gY22jrujE1Upy8na21ZcbXf7A9XBFlqdlrrYUrpDpQeEuZueubMxBWSlTiVlYDqBPJYhgWl2suDZeIEaYXp2Bqbf
kzkN2BG65DYdmNIfblh1BUB9TaltSNmLNdelAuzoOE7nckWc6SBvneM/c59w1XbKtoBx8wzOoHciIFRF1mNsdzlbJQ4Dv8oF1Dkq
mQX7KNLbjtapgyqFniU/nKxGq5GMvvMn7PJs/Mx6/0BVJj7yl93p5DOYuc3XonNJs4FzgRjPtuV/Dh36XaeNkEe42MUaY+dmJD72
pe+I+nbFPjAla22qKbGIHSUnekOUAlUocwhHh3dTtFdC6UvciAWk20Rsmryoyr+7rFUIkoaSR3ocqVKSgqGrqkwhUecyO5i8ewyz
jYmw6SUV2sDm+6b+sQJvIRp4R5I7SXTnv/tRL/tRuwZ59iuPGcnEaCeiN2f7UrROb5KXHy4MZaeR8fIDdgtY8mF/cC7L7qQ7ACWn
UCeTDqLTu7xJbEi8HDbLIXqZgbl7ce3BDq33NE0ydjpX2zLZ9E0vxy/BQ31T130zP17SlOJ09nBhm8UjqcWxVDdgT7uNynfkeMLH
OAXXpHTSfs9WdbWVZUtfM9Ah7WN4dLseVdt0eFB9JRDVay65zZMJqJRZ5uM1KmR6SsWyIT6a3RsWaH5CQCaHpztVFxy9A4HF6f3P
7KK/6FxoHixyOHVR6+iVRqmqH2BF7RK0SPxMfwDJfdNZ57fNXAapdIq7d4rioZXOV1yhX9+XbWovq3PyJe/hiSFOwUane4x31tZ5
P768oE0o7yzAVVTgGYQWXZtOhjhVU6C0a/LFluLoGFz8GFJU5jxb7N8Ow2V0sDdei7TsNt/DVyO8qx4dyXBUdz5jFE+KZmnHw66h
AGvSNdyPMTql2Xzb7jdBrdojUeENkQbdz2U6SqESuPjwgloSaN7eW9oP/IpfPVE8PNgtnEs2lUyq/fT4lZykGwJaXWFvou5Cn16+
vXlCGPxzkKUbJfriCVFyy0FW3inhorrOE/Uq8BKIfHZxSWCWSLyUKeQn/oa/QO1VVAn55a5vlXtR6g2dMAR5+A77m8eN/cFt9d11
rknfJUZRnaDtdL/J6Vz6wB1yN4NEByKlkZADr6tGlHDAYkO7EAIOepkayXCUIc3DfNN8MuFoB96/7Fh/T80/ES0Pg4rBsGq6N5Ls
Hz1+0RO12HGxTR6Y8pwtE0Mucyx2hOVTQ9Ab/+6OysE8ubwQ24u+mpg64yVfzh7VahDEiPh/rLQeJFuZHkj/C2OQQckqD3JoY44M
knqcOr6GpTsN0zo54rXBokY0Lvp8onz6THI65JT+lZHe2/drOO0IRfI3BXrPbYQpne/tx/UOX9Alp9MPnZNakMN2WhHegdfMHqC0
pVrm0u9N9/6gQbLG9UK+R6DX9V1KGa+ImF1f/mCGZUWar3VT+7/+qc+TH3Dwtmgbq7377K+f/kefL/7+K4oGv/8K6PdfTuj//++/
fo/Po9f7bOpY8EMU+xNXnNg2O7qNLS+K4D3bF2PbObrVjpsdK0RX3w7lOx/cOm7ghXEUdbcAggMBD7fhTPvkjwmYa018P3JD2/Oi
iT+xJx6b+lbgh0HsehP2FZeeizW5cTi41J5+PNM+/zsFNrUt244C34tc9slLJ4pcZxIPLmfaV/ykQY4CE8a2507CyPVc140DPA18
x/NtH1NAHy/ytf/VU0FyhW/HmCEOgji0lUsi5vh+PDCNE4cTO/A0WV7Roo7fuPqOHbCj7Svk3IA9uX1Vpgw81/YDqbnte57HZgwb
WXUfevbEjZ04xrr8OIjYWD6OsBo7iIIYq3bC2NNWJM6GOzd2VNHSMtwg9IlxvDCK8OWzL5S36ANjwH+TKPC8MJw4zLM8INiLHDgj
CB0nCMTYsyHoA9b+pP/EEevLX7Q53iR2Xdv1w9CDQo7LnqqDgXII+X5oI9gC23M8GSWR5U+wagAgJBjZFDvhUOEHtcpTWgMuQE0Y
247jBfaXtXasyIkxW+iHsBT+hMizPnAQe040CbwYtvB931GqB0C4DeaGjmEQxY58OFB+8uATxb9F98CKAbvIjiOgwAX2j3V/vOn+
ogVw8UUL+NYkjOlPHIWO60aeNIBr2fBsHGM5UDlErpK6YumInCAIIefHMNrnLQDuetICDuRiwBmW9dyAQC9N4JMzQH4xkRkQGAxM
8PBU4UnNEbAO+DbyiUAmXwH4o8U6j+Hr+RT6yAqBvf9MDvoCPREizEd8+q7jTGA7z/mUylEUegECmBCO8QKpcmjBulg6mnyATSaP
I5Ufnpc8qTmYGCD2JzFp4f5mzcMJRb8bTQB1gNKDJR1i9gmWdlDcDw+Ku1g2KGYSOPgXOW6ogPCk5j5ko9gNnIkDSNrRpEuIHggf
AedOgoD8JiEAzZ3fSm4osL5CYwcLnoBxycrASRgh4AIgBVYD2yBYwTUu2cEOAqRdDA1LQDHfHcI7jieRHYZApxPak/gT8PYtFzTu
gyM9EDcs1GnsR8gt0BZKg1dc/1jj38Zu/pfVdkHVmDKmKAuRSimK3RigC72J6wO0kY2/gSth61iuh6zng+5BBaA+Xwp/OrifVv6/
2jeTHLeRIIrufQptG3ALOUTkcJZG3/8afj8puShRKZJlG2igS96UWRSZQ8SP94OszmlJtTsNWQ3abjEHodX4RW9EFL+4xXn8w+pW
rg0dIbYdvWb9pW6VdeEoYheNfQez3Eb4ZgYpCU5UH++g+zh5vgCTVG+EiVAvEitUC0+7K7Avbi6n0NMAzmj7834ea+gjn4l3BJaw
JBGZGoeIhIIj8SQhhmhW2mYskYJYouWoxEiQyZ671R61K1I5lQUCPl3JEaRU6Y+ixHWGH9Y25JJsg324bGpQ5n5FD+uPxWWazNPZ
bRyYMVcdauYMuXjiVy2s0tyvSHpEsZw7GpEynziZXpRbJA2DLGG8fKRMQoqZfCYQ2K2sCLAbSmr2x1DyHUnGAZBDr0J0YKR+kGQk
zChHEA2RTDQvIEmsZ+IRjnTKGot5DCQDUsX1iQUT9oRej8Qewkz2W0JJAYUsISIBFWW9loDktBVKvq6t3Jqlbbk6pzORwhpNKqu0
PWUVbaoMg70XGMEAhYXwY/B+FiZVpBvKUdAOhNEPqA3TZL4km4CKuJDa+DCKqC1hgiwUpQFq21VLrLFBEc1pvqDDVGvahKMnWCFO
ozxBBEAlYSiB+wRNPi3BAZ6uklDqKepHxGBlxgrAe44iJmEzAyX4bnrLfyuFieNVyfk7eRpEwUQRDzgaqKPWMzAZMlZNJZBYNa6R
96FKeb2JWXR/4ccPu7QKceqNMMEDGOSM1tI7fpxEOYENzVTsEvI9NPYsPzJQyTYXiIQMYHG6ulRNs0FLTqRE5IzZtxtA2vqsdXUR
H9jgpArCtTlAEia4UEqQ7pBht3t5MTF6zdnxLqFskOKwqJGGB6aswUKLWX9JxjgETKrluASwAsOWtfgDISMZw15Udio04jKvY5qp
ypqigqg2ODOL6ZxRcIYZwWuSuL61C0cR8jGhS9ydtqPlCf2oZHUQ8owpZhk1FVSmKfmpI27TFWAG/VRzyLco/5Ye3NJDZQ51hk/F
paIOK0HK6d5Pg7rBd88CWbnPTxHkk6KBKkdaBNT3MhgaZih9UGFnMtAoeYeqkzrLErRrxSFQc/gKe6uE/m0IjYgGbqUuH9thi2M6
TJBBSkvQKDkjZeJIa+Rxu6KoqY0fUHLCD1UcSR6HJyLkkd7o/uASyZUoAiRBBwbNcpxkNqQiKCmrZ7NhjlgJSEL6qJCyoRLPU96X
N5MwyS50ahD7sr/lL1sDHVtAOBLaueQbUFPmoziMQw7mrqXdi8ou8kCGADY+l/ZJrjvVIVa0mSpEfVxSfWHIdJAhtUxvGBITmnO9
3BqTBNuKIQtl09hqnHCVS14gUmWxa6woHgkaD3Uj9U32FRtKCUD38KRHHLtav+oz8gVIwkY/slHOIXa5F7T3NUOW+giRVEuSHjRo
Ltt/BqN+kSE1cfiBS8RxARZsX3EhKAo5fimTqaCURLQQDGIIjAYIT/WpyW4NyYhDK/AjeoHJTe8JataweCmurgXPZDY7wDIQBL18
giK3ixCO2HYJAWXdkjrfrY9FkJ50xslg1Kcu6WdPkn/sUmohq5v/FiKnSdjU04VEjf23UPcDYEdzR9gDAD1E1i+N5s951Q1pG8S5
bamyrussxp07oqKC62pv2GqKlS8On+PKMf3GunX2Cr0kafezfjN7W8DSlZMQcoSry6YzGdclh/TgltT4kDp1XuEw9U6TuTv1wskI
7AsiF9JRsNwKXd7P9yATwIC9dxkYolANBMpJBXihXYPTFnMIglJji54rcjI/PJCFazLRVGoCZWRqI161XTmMuVO7BzSI3mq3U2D5
Quj2GzV2VeOpo+jBCnh/f8IgNyQ+V6OPkbaxgdRI9VTwzykGykBqO08eTvXmpml+Bi43i9D2QaNijNk1uWI2nkkPXnSIszZ1oNHf
23M3lT+gqxTCu/bRs9phy5MrMEn4A3CpiWdypXVtY9Ij4POEJZwCbfHPZXQO+HnJffwWFQNcL93qyk30a+xCO2aAvpiwfJboVJMS
KRvUSkABMbpN+bV1Ps6Wfy9YzZezioc6DQea8puiLAJD2qBpRwAU+IvGZQkIpM4hGLus4bLpvQBcCdnT6/L0ZfqgFd9m6psTUqqa
djPPXY1JDEHnMqjKmPzbN9Mu/9z+CJBpw6WYEc/fL6Mr34ucyr9/fb+sTmlB9fSynJL1xN380ClQ6OPLb1vHjhZ8e3gB6mdwjqFv
zmcZ7/O5vwk1nEFwRL4Tt72gh+3y8VrUxvADIk+3fPXi3OT+6NjL+6Nwoek9B+Ld6vr2fm1o0kAgx0aE8XjqaQAHb57t5L31UJyo
NnILp8kF5Hi//dpbYf/Nd8K+Pl+fr8//4/MDL5/AOQBQAAA=
END_PAYLOAD
