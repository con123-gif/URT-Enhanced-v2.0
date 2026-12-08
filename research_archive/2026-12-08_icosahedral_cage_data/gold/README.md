# Gold diffusion into an icosahedral silver core

A gold dopant moved inward through a silver nanocluster with a twelve-vertex icosahedral shell and a central site. Zheng and colleagues identified the center-doped cluster as the stable product. The Cathedral-current and stored-sign walks both put at most **one dopant in thirteen at the center** on average after entry through the shell. The published evidence for inward localization tests a shared radial assumption. The experiment supplies no estimate of successive-exit curvature. [Paper](https://doi.org/10.1021/jacs.9b05776) · [Authors’ full text](https://www.fung-group.org/assets/pdf/zheng2019real.pdf)

## What was observed

Zheng et al. added gold(I) complexes to an aqueous solution of ligand-protected Ag₂₅ clusters. The Ag₁₃ kernel was initially all silver. The proposed sequence took gold through a protective surface motif, then a vertex of the Ag₁₃ kernel, and finally the central site. The first entry into the kernel is an inferred rim entry. Spectra sampled many clusters at elapsed times after mixing. Individual cluster entry times and vertex identities were unresolved. [Methods and Figures 2–4](https://www.fung-group.org/assets/pdf/zheng2019real.pdf)

| Time after mixing | Experimental signal | Authors’ site assignment |
| --- | --- | --- |
| 2 and 5 min | Au-bearing fragments appeared at both 2 and 6 eV collision energy | Outer protecting motif |
| 10 min | An Au-bearing fragment appeared at 6 eV, with no Au-bearing fragment at 2 eV | Surface layer of the Ag₁₃ kernel |
| From 20 min | Neither fragmentation energy produced a detectable Au-bearing fragment. The solution showed the absorption signature of the center-doped product, including the shift from 660 to 600 nm | Center of the kernel |

The reported relative abundance in Figure 2c measures chemical composition. All three site assignments for a singly doped cluster have the same AuAg₂₄ composition. The paper reports no calibration converting the optical and fragmentation spectra into a center-site occupancy fraction with uncertainty. A numerical occupancy, confidence interval, or rejection probability cannot be recovered from those abundances. [Figures 2 and 3, pp. 18979–18980](https://www.fung-group.org/assets/pdf/zheng2019real.pdf#page=3)

## Why the bound holds at every time

Use a common rate unit $\lambda>0$. At any of the twelve rim sites, the jump rate to the center is $\lambda$. At the center, the total outgoing rate is $12\lambda$. The two scattering laws can redistribute the latter rate among spokes. The radial probability $c(t)$ therefore obeys

$$
\dot c(t)=\lambda[1-c(t)]-12\lambda c(t).
$$

Starting when gold first enters a rim site gives $c(0)=0$. Consequently

$$
c(t)=\frac{1-e^{-13\lambda t}}{13}\leq\frac{1}{13}\approx 7.69\%.
$$

This ceiling holds for each entry age and any common clock scale. A mixture over unknown entry times also satisfies it. Material awaiting entry into the core contributes zero to central occupancy. The calculation follows the complete cohort after entry and assumes the stated rates continue to operate in the kernel. Selecting only center-trapped products, removing particles according to their site, or introducing chemical trapping changes the population or the dynamical law. Comparing spectra collected after mixing requires attention to this distinction.

The paper's assignment of a stable central product is inconsistent with a literal application of the equal-rate walk to the complete alloying process. A model restricted to a transient stage before chemical trapping could still describe that stage. Neither successive departures nor their directions were observed, so these data cannot distinguish the two angular laws.

Run `python3 radial_check.py` in this directory. The script verifies the two-state generator identity and the exact ceiling using rational arithmetic in the Python standard library. [Calculation](radial_check.py)
