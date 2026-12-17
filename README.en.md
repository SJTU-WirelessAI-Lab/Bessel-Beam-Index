# Bessel Beam Index · Nondiffracting Theory, Generation & Near-Field Applications

> [!IMPORTANT]
> 🌐 **Browse online**
> **[sjtu-wirelessai-lab.github.io/Bessel-Beam-Index](https://sjtu-wirelessai-lab.github.io/Bessel-Beam-Index/)**
> Searchable, filterable and sortable, with a roadmap matrix and distribution charts for the three tracks; switch between Chinese / English at the top right. The Markdown tables below are a static mirror.

[中文](README.md) ｜ **English**

A structured index of research on **Bessel beams and nondiffracting waves**: **48 papers** published since Durnin's exact solutions of nondiffracting beams in 1987, organised into three tracks — **nondiffracting theory, generation & devices, and near-field & THz applications** — with **publication year, venue, operating band, beam type, generation method, key features, applications, a one-sentence contribution and a quantitative key result** for every record, plus a paper link (DOI / arXiv) and the first-author affiliation.

> 📦 **Structured data**: [data/beams.json](data/beams.json) (all fields, directly parseable)
> ⚖️ **License**: data and documentation [CC BY 4.0](LICENSE), site code [MIT](LICENSE-CODE) — keep attribution when reusing.

The index currently covers **48** papers from **1987-04 to 2026-07-09** (40 years), **33** first-author organizations and **15** countries / regions. By track: nondiffracting theory **12**, generation & devices **21**, near-field & THz applications **15**. By relevance: **39** core papers and **9** context papers.

**Time and focus**: **28** papers (58%) appeared in 2020 or later, of which **15** are in near-field & THz applications; all early papers (1987–1999) belong to nondiffracting theory. **Band**: THz / sub-THz 15 and millimeter wave 8 — 48% combined; optical 13. **Methods** (multi-label): metasurfaces 9, lenses / phase-shifting surfaces 9, leaky-wave structures 5, antenna arrays 5, axicons / meta-axicons 4.

---

## Contents

- [Overview](#overview)
- [Distributions](#distributions)
- [Nondiffracting theory (12)](#nondiffracting-theory-12)
- [Generation & devices (21)](#generation--devices-21)
- [Near-field & THz applications (15)](#near-field--thz-applications-15)
- [Abbreviations](#abbreviations)
- [Scope and conventions](#scope-and-conventions)
- [Data and reproduction](#data-and-reproduction)
- [Citation](#citation)
- [License](#license)

---

## Overview

| Track | Papers | Share | Time span | Focus |
|---|---|---|---|---|
| Nondiffracting theory | 12 | 25% | 1987–2024 | Exact solutions, self-healing mechanisms, space–time nondiffracting wave packets and reviews |
| Generation & devices | 21 | 44% | 1999–2026 | Axicon, metasurface, leaky-wave, antenna-array, lens / phase-shifting-surface launchers and devices |
| Near-field & THz applications | 15 | 31% | 2023–2026 | Near-field / THz communications, wireless power transfer, ISAC, localization and channel measurements |
| **Total** | **48** | **100%** | **1987–2026** | IDs B001–B048, chronological |

### Distributions

Single-valued dimensions count records; multi-valued dimensions (methods / features / applications) count label occurrences, so a record may count several times.

**Track**

| Track | Papers | Share |
|---|---|---|
| Nondiffracting theory | 12 | 25% |
| Generation & devices | 21 | 44% |
| Near-field & THz applications | 15 | 31% |

**Decade**

| Decade | Papers | Share |
|---|---|---|
| 1980s | 3 | 6% |
| 1990s | 3 | 6% |
| 2010s | 14 | 29% |
| 2020s | 28 | 58% |

**Band**

| Band | Papers | Share |
|---|---|---|
| THz / sub-THz | 15 | 31% |
| Optical | 13 | 27% |
| Millimeter wave | 8 | 17% |
| Microwave | 6 | 12% |
| Multi-band | 3 | 6% |
| Band-agnostic (theory) | 3 | 6% |

**Beam type**

| Beam type | Papers | Share |
|---|---|---|
| Zeroth-order Bessel | 25 | 52% |
| Quasi-Bessel / quasi-nondiffracting | 8 | 17% |
| Higher-order / vortex Bessel | 1 | 2% |
| Frozen waves / space–time | 3 | 6% |
| General nondiffracting beams | 1 | 2% |
| Near-field focusing / multi-focus | 1 | 2% |
| General / other beams | 9 | 19% |

**Methods** (multi-label)

| Method | Papers | Share |
|---|---|---|
| Analytical theory / modeling | 32 | 31% |
| Experiment / measurement | 24 | 24% |
| Beam synthesis / optimization | 14 | 14% |
| Lens / phase-shifting surface | 9 | 9% |
| Metasurface / metamaterial | 9 | 9% |
| Antenna array | 5 | 5% |
| Leaky-wave / radial waveguide | 5 | 5% |
| Axicon / meta-axicon | 4 | 4% |

**Features** (multi-label)

| Feature | Papers | Share |
|---|---|---|
| Nondiffracting / long depth of field | 39 | 47% |
| Beam steering / off-axis control | 10 | 12% |
| Self-healing / blockage-resilient | 8 | 10% |
| Broadband / ultrabroadband | 7 | 8% |
| Higher-order / vortex / OAM | 4 | 5% |
| Multibeam / multi-target | 4 | 5% |
| Longitudinal shaping / frozen waves | 3 | 4% |
| Low-cost / easy fabrication | 2 | 2% |
| Polarization control / dual-pol | 2 | 2% |
| Frequency / wavelength tunable | 2 | 2% |
| Uniform axial intensity | 2 | 2% |

**Applications** (multi-label)

| Application | Papers | Share |
|---|---|---|
| Wireless communications | 18 | 20% |
| Beam devices | 17 | 19% |
| Near-field links / focusing | 15 | 17% |
| Fundamental theory | 11 | 12% |
| Optical manipulation / nonlinear optics | 7 | 8% |
| Wireless power transfer | 6 | 7% |
| Sensing / ISAC | 5 | 6% |
| Imaging / detection | 4 | 4% |
| Channel modeling / measurement | 3 | 3% |
| Reconfigurable intelligent surfaces | 2 | 2% |
| Near-field localization | 1 | 1% |

**Document type**

| Document type | Papers | Share |
|---|---|---|
| Journal article | 31 | 65% |
| Review / tutorial | 8 | 17% |
| Conference paper | 5 | 10% |
| Preprint | 4 | 8% |

**First-author organizations (≥2 papers)**

| Organization | Papers |
|---|---|
| Xidian University | 4 |
| University of Rochester | 3 |
| University of Electronic Science and Technology of China (UESTC) | 3 |
| The University of Electro-Communications | 3 |
| University of Campinas (UNICAMP) | 2 |
| Max Planck Institute for the Science of Light | 2 |
| Southeast University | 2 |
| Sapienza University of Rome | 2 |
| City University of Hong Kong | 2 |
| SUNY Polytechnic Institute | 2 |

**Country / region**

| Country / region | Papers | Share |
|---|---|---|
| China | 15 | 31% |
| United States | 13 | 27% |
| Japan | 4 | 8% |
| Brazil | 2 | 4% |
| Germany | 2 | 4% |
| Italy | 2 | 4% |
| Hong Kong, China | 2 | 4% |
| Czechia | 1 | 2% |
| United Kingdom | 1 | 2% |
| Canada | 1 | 2% |
| Australia | 1 | 2% |
| Slovenia | 1 | 2% |
| Finland | 1 | 2% |
| Spain | 1 | 2% |
| Sweden | 1 | 2% |

---

## Nondiffracting theory (12)

Exact solutions, self-healing mechanisms, space–time nondiffracting wave packets and reviews. Ordered by publication date, oldest first, matching the ID order.

| Code | Published | First author | Title | Venue | Band | Beam type | Relevance | Contribution |
|---|---|---|---|---|---|---|---|---|
| B001 | 1987-04 | J. Durnin | **[Exact solutions for nondiffracting beams I The scalar theory](https://doi.org/10.1364/JOSAA.4.000651)** | J. Opt. Soc. Am. A | Optical | General nondiffracting beams | Core | First exact solutions of the scalar wave equation for nondiffracting beams: the transverse intensity profile stays unchanged under free-space propagation, with spots as narrow as a few wavelengths and an unbounded depth of field; finite-aperture approximations are shown to retain a very large depth of field. |
| B002 | 1987-04 | J. Durnin | **[Diffraction-free beams](https://doi.org/10.1103/PhysRevLett.58.1499)** | Phys. Rev. Lett. | Optical | Zeroth-order Bessel | Core | First experimental demonstration of diffraction-free (Bessel) beams: a beam produced by an annular aperture keeps its transverse spot almost unchanged while propagating, until its energy is gradually depleted, confirming Durnin's prediction. |
| B003 | 1988-02 | J. Durnin | **[Comparison of Bessel and Gaussian beams](https://doi.org/10.1364/OL.13.000079)** | Opt. Lett. | Optical | Zeroth-order Bessel | Core | Compares Bessel and Gaussian beams with the same initial total power and the same FWHM in terms of divergence and power-transport efficiency, quantifying the energy cost of the Bessel beam's long depth of field. |
| B004 | 1991-12 | Michael R. LaPointe | **[Review of nondiffracting Bessel beams](https://doi.org/10.1117/12.48657)** | Proc. SPIE | Optical | Zeroth-order Bessel | Core | Reviews the theory and early experiments on nondiffracting Bessel beams and reinterprets the reported long propagation distances as an artefact of the generating optics, concluding that nondiffracting propagation had not yet been rigorously demonstrated experimentally. |
| B005 | 1998-06 | Z. Bouchal | **[Self-reconstruction of a distorted nondiffracting beam](https://doi.org/10.1016/S0030-4018(98)00085-6)** | Opt. Commun. | Optical | Zeroth-order Bessel | Core | Theoretical and experimental study of the self-reconstruction of a distorted nondiffracting (Bessel) beam: after partial blockage the beam recovers its original transverse intensity profile within a finite propagation distance. |
| B009 | 2014-08 | E. Recami | **[Non-Diffracting Waves: A new introduction](https://doi.org/10.48550/arXiv.1408.6503)** | arXiv | Band-agnostic (theory) | Frozen waves / space–time | Core | A broad introduction to non-diffracting waves: from Bessel beams and X-waves to Frozen Waves, covering finite-energy truncation, forward-propagation conditions, relativistic interpretation and optical-tweezers applications. |
| B010 | 2014-12 | A. Aiello | **[Wave-optics description of self-healing mechanism in bessel beams](https://doi.org/10.1364/OL.39.006819)** | Opt. Lett. | Optical | Zeroth-order Bessel | Core | Wave-optics description of the self-healing mechanism of Bessel beams, deriving an analytical expression for the minimum propagation distance required for reconstruction behind an obstacle. |
| B011 | 2015-01 | Andrea Aiello | **[Self-healing of Gaussian and Bessel beams: a critical comparison](https://doi.org/10.48550/arXiv.1501.05722)** | arXiv | Optical | Zeroth-order Bessel | Core | Critically compares self-healing of Gaussian and Bessel beams: any beam can reconstruct itself to some extent (the Arago spot being one example); derives a new minimum reconstruction distance valid for arbitrary beams and proposes a witness function quantifying self-healing. |
| B016 | 2017-11 | H. Esat Kondakci | **[Diffraction-free space–time light sheets](https://doi.org/10.1038/s41566-017-0028-9)** | Nat. Photonics | Optical | Frozen waves / space–time | Core | Introduces and demonstrates space–time light sheets: nondiffracting pulsed wave packets localized in one transverse dimension and time, extending nondiffracting beams from monochromatic continuous waves to ultrabroadband pulses. |
| B017 | 2018-05 | Daniel Headland | **[Tutorial: Terahertz beamforming, from concepts to realizations](https://doi.org/10.1063/1.5011063)** | APL Photonics | THz / sub-THz | General / other beams | Context | Tutorial on terahertz beamforming that reconciles microwave array-antenna theory with photonic diffractive optics, reviewing geometric optics, phased arrays, leaky-wave antennas, reflectarrays and transmitarrays and comparing their suitability. |
| B029 | 2024-02 | Michel Zamboni-Rached | **[Shaping High-Order Diffraction-Free Beams Through Continuous Superposition of Bessel Beams](https://arxiv.org/abs/2402.02828)** | arXiv | Optical | Frozen waves / space–time | Core | Constructs high-order Frozen Waves with topological charge by continuously superposing Bessel beams, providing exact analytic solutions for arbitrarily prescribed longitudinal intensity patterns at micrometer scales for optical tweezers, particle trapping and atom guidance. |
| B031 | 2024-06 | A Srinivasa Rao | **[A conceptual review on Bessel beams](https://doi.org/10.1088/1402-4896/ad4921)** | Phys. Scr. | Optical | Zeroth-order Bessel | Core | A review of 36 years of Bessel-beam research: fundamental concepts and theoretical origin, experimental generation methods, structured modes including higher-order/vortex beams, and applications, advantages and challenges. |

## Generation & devices (21)

Axicon, metasurface, leaky-wave, antenna-array, lens / phase-shifting-surface launchers and devices. Ordered by publication date, oldest first, matching the ID order.

| Code | Published | First author | Title | Venue | Band | Beam type | Relevance | Contribution |
|---|---|---|---|---|---|---|---|---|
| B006 | 1999-11 | S Monk | **[The generation of Bessel beams at millimetre-wave frequencies by use of an axicon](https://doi.org/10.1016/S0030-4018(99)00463-0)** | Opt. Commun. | Millimeter wave | Zeroth-order Bessel | Core | First extension of the axicon to millimeter waves: at 90 GHz an axicon generates a Bessel beam with a ~4 mm central lobe maintained over more than 60 mm. |
| B007 | 2012-08 | Mauro Ettorre | **[Generation of Propagating Bessel Beams Using Leaky-Wave Modes](https://doi.org/10.1109/TAP.2012.2201088)** | IEEE Trans. Antennas Propag. | Multi-band | Zeroth-order Bessel | Core | Proposes a Bessel-beam launcher based on a radial leaky-wave waveguide (capacitive sheet over a ground plane) whose azimuthally invariant leaky mode has a zeroth-order Bessel normal electric field; provides synthesis rules and a coaxial feed. |
| B008 | 2013-04 | Pierre Lemaitre-Auger | **[Generation of Bessel Beams by Two-Dimensional Antenna Arrays Using Sub-Sampled Distributions](https://doi.org/10.1109/TAP.2012.2232263)** | IEEE Trans. Antennas Propag. | Multi-band | Quasi-Bessel / quasi-nondiffracting | Core | Generates quasi-Bessel beams with a 2-D planar antenna array using a sub-sampled excitation (~4λ spacing) synthesized analytically by least-mean-square error, maintaining a well-collimated beam with low ripple over ~300λ. |
| B012 | 2015-06 | Mei Qing Qi | **[A Broadband Bessel Beam Launcher Using Metamaterial Lens](https://doi.org/10.1038/srep11732)** | Sci. Rep. | Microwave | Quasi-Bessel / quasi-nondiffracting | Core | A gradient-index (GRIN) metamaterial lens converts the spherical wave of a waveguide antenna into a conical wave, producing broadband quasi-Bessel beams from 12 to 18 GHz maintained beyond 1 m, verified by simulation and experiment. |
| B013 | 2016-10 | Shuo Liu | **[Anomalous Refraction and Nondiffractive Bessel-Beam Generation of Terahertz Waves through Transmission-Type Coding Metasurfaces](https://doi.org/10.1021/acsphotonics.6b00515)** | ACS Photonics | THz / sub-THz | Zeroth-order Bessel | Core | Transmission-type coding metasurfaces realize anomalous refraction and nondiffractive Bessel-beam generation at terahertz frequencies, with phase-coding design, simulations and experiments. |
| B014 | 2016-12 | Yi Cheng Zhong | **[Ka-Band Wideband Large Depth-of-Field Beam Generation Through a Phase Shifting Surface Antenna](https://doi.org/10.1109/TAP.2016.2618849)** | IEEE Trans. Antennas Propag. | Millimeter wave | Quasi-Bessel / quasi-nondiffracting | Core | A wideband phase-shifting-surface (PSS) antenna synthesizes the aperture phase by least-mean-square error to generate a stable, large-depth-of-field quasi-nondiffracting beam over 26.5–30.5 GHz with a fixed Z_max. |
| B015 | 2017-10 | Yi Chen Zhong | **[Wideband Quasi-Nondiffraction Beam With Accurately Controllable Propagating Angle and Depth-of-Field](https://doi.org/10.1109/TAP.2017.2736536)** | IEEE Trans. Antennas Propag. | Millimeter wave | Quasi-Bessel / quasi-nondiffracting | Core | An off-axis quasi-nondiffracting beam is generated by a PSS antenna that combines off-axis focusing with zeroth-order Bessel-beam design, independently and accurately controlling the propagation angle and depth of field over 27–31 GHz. |
| B018 | 2018-06 | Davide Comite | **[Radially Periodic Leaky-Wave Antenna for Bessel Beam Generation Over a Wide-Frequency Range](https://doi.org/10.1109/TAP.2018.2823862)** | IEEE Trans. Antennas Propag. | Microwave | Zeroth-order Bessel | Core | A radially periodic 2-D leaky-wave antenna (annular metal strip grating on a grounded slab) supporting a cylindrical leaky wave generates zeroth-order Bessel beams over 15–21 GHz, validated by dispersion analysis and measurements. |
| B019 | 2018-10 | Peng-Yu Feng | **[Generation of Bessel Beams at Millimeter-Wave Band Using 3-D Printed Axicon Lenses](https://ieeexplore.ieee.org/document/8627640)** | ISAP 2018 | Millimeter wave | Zeroth-order Bessel | Core | A 3-D printed discrete dielectric axicon lens (radius 6.56λ0) fed by a V-band horn generates a Bessel beam at 60 GHz with amplitude ripple below 3 dB over more than 30λ0. |
| B020 | 2019-08 | Pei Zhang | **[Design, Measurement and Analysis of Near-Field Focusing Reflective Metasurface for Dual-Polarization and Multi-Focus Wireless Power Transfer](https://doi.org/10.1109/ACCESS.2019.2934135)** | IEEE Access | Microwave | Near-field focusing / multi-focus | Context | An X-band dual-polarized multi-focus near-field-focusing reflective metasurface realizes single-focus, dual-focus and dual-polarized single-focus modes with measured maximum focusing efficiencies of 71.6%, 68.3% and 65.9% for multi-target wireless power transfer. |
| B021 | 2020-02 | Hua Long | **[Generation of second harmonic Bessel beams through hybrid meta-axicons](https://doi.org/10.1364/OE.384699)** | Opt. Express | Optical | Zeroth-order Bessel | Core | A nonlinear meta-axicon based on Au/WS2 hybrid nanostructures generates zeroth- and first-order second-harmonic Bessel beams under 810 nm femtosecond excitation; SHG efficiency, nondiffracting distance and FWHM are analyzed. |
| B022 | 2020-08 | Geng-Bo Wu | **[A 2-D Beam-Scanning Bessel Launcher for Terahertz Applications](https://doi.org/10.1109/TAP.2020.2988936)** | IEEE Trans. Antennas Propag. | THz / sub-THz | Quasi-Bessel / quasi-nondiffracting | Core | A 300 GHz Bessel-beam launcher based on two in-plane rotatable discrete dielectric lenses steers the beam in azimuth and elevation by co-/counter-rotation, achieving an 86.2° field of view; lenses are 3-D printed. |
| B023 | 2022-07 | Arjun Singh | **[Wavefront Engineering at Terahertz Frequencies Through Intelligent Reflecting Surfaces](https://doi.org/10.1109/SPAWC51304.2022.9833975)** | IEEE SPAWC 2022 | THz / sub-THz | General / other beams | Context | Derives performance criteria, design constraints and operating modes of THz IRS, argues for near-field wavefront codebooks under device constraints, and numerically benchmarks Bessel-beam wavefronts against conventional beamforming at (sub-)THz. |
| B024 | 2022-10 | Hao Xue | **[Multitarget Wireless Power Transfer System Using Metasurface for Quasi-Bessel Beams With Large Half Power Beam Length](https://doi.org/10.1109/TMTT.2022.3197619)** | IEEE Trans. Microw. Theory Techn. | Microwave | Quasi-Bessel / quasi-nondiffracting | Core | A transmissive-metasurface multi-target wireless power transfer system shapes a uniform energy distribution over the nondiffracting region of quasi-Bessel beams, extending the half-power beam length by 10% and giving nearly equal efficiency to five targets. |
| B025 | 2023-02 | Edoardo Negri | **[Leaky-Wave Analysis of TM-, TE-, and Hybrid-Polarized Aperture-Fed Bessel-Beam Launchers for Wireless-Power-Transfer Links](https://doi.org/10.1109/TAP.2022.3231086)** | IEEE Trans. Antennas Propag. | Microwave | Zeroth-order Bessel | Core | Analyzes Fabry–Perot-cavity Bessel-beam launchers in which a horizontal magnetic dipole excites both TM and TE leaky modes, develops a hybrid-polarization leaky-wave framework and compares TM, TE and hybrid launchers for near-field WPT links. |
| B027 | 2023-08 | Chenfeng Yang | **[Terahertz Bessel Beam Scanning Enabled by Dispersion-Engineered Metasurface](https://doi.org/10.1109/TMTT.2023.3234610)** | IEEE Trans. Microw. Theory Techn. | THz / sub-THz | Zeroth-order Bessel | Core | A dispersion-engineered reflective metasurface with 79×79 subwavelength elements synthesizes off-axis Bessel phase profiles at multiple frequencies, scanning the radiated beam from 6.4° to 15.2° by changing frequency over 0.8–1.1 THz. |
| B030 | 2024-06 | Aleš Simončič | **[Near-field Beam Steering with Planar Antenna Array](https://doi.org/10.1109/BalkanCom61808.2024.10557212)** | BalkanCom 2024 | THz / sub-THz | Zeroth-order Bessel | Core | Proposes near-field beam steering with a planar array by rotating the phase-wavefront function to any azimuth/elevation while preserving beam shape; at 100 GHz Bessel steering is shown to incur non-negligible cross-polarization mismatch compared with Gaussian beams. |
| B033 | 2024-09 | Zhongsheng Zhai | **[High uniformity Bessel beams with angle-controllable steering](https://doi.org/10.1364/OE.531401)** | Opt. Express | Optical | Zeroth-order Bessel | Core | Combines a Fresnel zone plate with an apodizing phase axicon optimized by a genetic algorithm and nonlinear optimization to produce Bessel beams with highly uniform axial intensity and continuously controllable angle: 94.66% uniformity over a 4.07° range with 0.0008° resolution. |
| B035 | 2024-12 | Zhaoqiang Gao | **[Quasi-Nondiffractive Multibeam Antennas Based on Phase Shift Surfaces](https://doi.org/10.1109/TAP.2024.3484170)** | IEEE Trans. Antennas Propag. | Millimeter wave | Quasi-Bessel / quasi-nondiffracting | Core | Imports far-field multibeam phase synthesis into the near field: a PSS antenna generates quasi-nondiffractive multibeams whose scan angle, depth of field and field-amplitude ratio are independently controllable, even when outer rings overlap (four antennas simulated and measured at 29 GHz). |
| B038 | 2025-11 | Zhaoqiang Gao | **[Generation of Quasi-Nondiffractive Beams With Steerable Nondiffracting Regions and Scanning Angles](https://doi.org/10.1109/TAP.2025.3589730)** | IEEE Trans. Antennas Propag. | Millimeter wave | Quasi-Bessel / quasi-nondiffracting | Core | Makes the starting point of the nondiffracting region steerable away from the antenna aperture for the first time, and controls the nondiffracting region and scan angle independently; five prototype antennas (29 GHz / 90 GHz) are simulated and measured. |
| B045 | 2026-03 | Dongha Kim | **[Generating Topological Nondiffracting Beams Using High-Quality-Factor Nonlocal Metasurfaces](https://doi.org/10.1021/acsphotonics.5c02346)** | ACS Photonics | Optical | Higher-order / vortex Bessel | Core | First experimental generation of vortex Bessel beams with high-quality-factor nonlocal metasurfaces; reveals that the sign of the photonic band curvature decides whether the beam stays nondiffracting in front of or behind the metasurface, with an order-of-magnitude longer propagation distance and wavelength-tunable beam diameter and range. |

## Near-field & THz applications (15)

Near-field / thz communications, wireless power transfer, isac, localization and channel measurements. Ordered by publication date, oldest first, matching the ID order.

| Code | Published | First author | Title | Venue | Band | Beam type | Relevance | Contribution |
|---|---|---|---|---|---|---|---|---|
| B026 | 2023-06 | Arjun Singh | **[Utilization of Bessel Beams in Wideband Sub Terahertz Communication Systems to Mitigate Beamsplit Effects in the Near-field](https://doi.org/10.1109/ICASSP49357.2023.10096275)** | ICASSP 2023 | THz / sub-THz | Zeroth-order Bessel | Core | Indoor measurements above 100 GHz and numerical analysis show that Bessel beams are promising candidates for wideband near-field sub-THz communications, mitigating beam split and relaxing the need for precise near-field beamfocusing. |
| B028 | 2023-10 | Innem V.A.K. Reddy | **[Ultrabroadband terahertz-band communications with self-healing bessel beams](https://doi.org/10.1038/s44172-023-00118-8)** | Commun. Eng. | THz / sub-THz | Zeroth-order Bessel | Core | Compares information-bearing Bessel beams with Gaussian beams with and without blockage, proposes building THz Bessel beams with reconfigurable intelligent surfaces, and introduces metrics quantifying the quality and self-healing of imperfect Bessel beams. |
| B032 | 2024-08 | Duschia Bodet | **[Sub-terahertz near field channel measurements and analysis with beamforming and Bessel beams](https://doi.org/10.1038/s41598-024-70542-z)** | Sci. Rep. | THz / sub-THz | Zeroth-order Bessel | Core | Near-field channel measurements at 100–300 GHz compare conventional beamforming with Bessel beams and show that canonical far-field path-loss models fail in the near field, providing measured evidence for near-field channel modeling. |
| B034 | 2024-12 | Hossein Amininasab | **[Analytical Modeling of Bessel Beam Propagation through Obstacles in 6G sub-THz Systems](https://doi.org/10.1109/GCWkshp64532.2024.11099618)** | IEEE GLOBECOM Wkshps 2024 | THz / sub-THz | Zeroth-order Bessel | Core | An analytical model based on Lorentz–Mie scattering theory characterizes the scattered and total fields of a Bessel beam blocked by a human body, filling the gap of Bessel-beam blockage modeling for 6G sub-THz systems. |
| B036 | 2025-05 | Ruixuan Wang | **[Integrated sensing and communication system based on a photonic integrated broadband multi-beamformer](https://doi.org/10.1364/OE.555053)** | Opt. Express | Microwave | General / other beams | Context | A photonic integrated broadband multi-beamformer with an optically controlled true-time-delay Blass matrix forms five squint-free beams in the Ku band, experimentally enabling simultaneous 1 GHz-bandwidth radar imaging and 2.4 Gbps wireless communication. |
| B037 | 2025-11 | Fan Zhang | **[Near-Field ISAC for THz Wireless Systems](https://doi.org/10.1109/MNET.2025.3598827)** | IEEE Netw. | THz / sub-THz | General / other beams | Context | Reviews near-field ISAC for THz systems: the three key near-field propagation features (spherical waves, beam squint, angle–range coupling), wavenumber-domain near-field sensing and squint-aware ISAC resource allocation, plus open directions. |
| B039 | 2026 | Poorya Mollahosseini | **[When Electromagnetics Meets Optimization: Robust Near-Field Beamforming Under User Location Uncertainty](https://doi.org/10.1109/TWC.2026.3738274)** | IEEE Trans. Wireless Commun. | THz / sub-THz | Zeroth-order Bessel | Core | Robust near-field beamforming under user-location uncertainty via two complementary frameworks: physics-inspired closed-form designs that extend Bessel beams to linear uncertainty regions and curve the focal locus for curved regions, and eigenvalue / Riemannian-gradient optimization, validated by over-the-air measurements at 120 GHz with transmissive metasurfaces. |
| B040 | 2026 | Yajun Zhao | **[RIS-Enabled UAV Communications and Sensing: Opportunities, Challenges, and Key Technologies](https://doi.org/10.1109/TCCN.2026.3657121)** | IEEE Trans. Cogn. Commun. Netw. | Multi-band | General / other beams | Context | Surveys RIS-enabled UAV communications and sensing: dual-layer heterogeneous coverage topology, key RIS design aspects (beam types, antenna tilt, channel estimation, beam tracking) and field trials, emphasizing engineering implementation and standardization. |
| B041 | 2026 | Sota Uchimura | **[Optimization and Characterization of Near-Field Beams With Uniform Linear Arrays](https://doi.org/10.1109/TWC.2025.3627599)** | IEEE Trans. Wireless Commun. | Band-agnostic (theory) | Zeroth-order Bessel | Core | Derives closed-form phase distributions for uniform linear arrays that generate Bessel beams and curving beams, reveals the maximum steering angle and propagation distance and spatial-sampling requirements, and designs obstacle-avoiding curving trajectories via the Lagrangian method. |
| B042 | 2026 | Sota Uchimura | **[Optimal Wavefronts for Maximum Ratio Transmissions Under Path Blockage Effects](https://doi.org/10.1109/TWC.2026.3658566)** | IEEE Trans. Wireless Commun. | Band-agnostic (theory) | General / other beams | Core | A deterministic near-field channel model based on the uniform theory of diffraction (UTD) captures blockage; linear precoders maximizing power density at the target are solved for fully digital and analog arrays, revealing that the optimal wavefront changes with each blockage situation. |
| B043 | 2026 | Sota Uchimura | **[Wavefront Engineering in Array Signal Processing for Terahertz Communications](https://doi.org/10.1109/MWC.2026.3734921)** | IEEE Wireless Commun. | THz / sub-THz | General / other beams | Context | Explains how to bring wavefront engineering into THz array signal processing: reviews beamforming from physics and signal-processing perspectives, optimizes wavefronts under a scattering-aware channel model and shows that spherical-wavefront assumptions alone are insufficient in THz. |
| B044 | 2026-01 | Sai Pavan Deram | **[Compressed Sensing-Driven Near-Field Localization Exploiting Array of Subarrays](https://doi.org/10.48550/ARXIV.2601.21481)** | arXiv | Millimeter wave | General / other beams | Context | A two-stage sparse recovery algorithm (SHARE) first estimates angles unambiguously from subarrays to resolve grating lobes, then performs a localized joint angle–range search over the full sparse aperture, matching or exceeding fully digital 2-D MUSIC at 60.48 GHz. |
| B046 | 2026-05 | Mingxiang Li | **[Beam manipulation for terahertz communications](https://doi.org/10.1038/s44172-026-00676-7)** | Commun. Eng. | THz / sub-THz | General / other beams | Context | Reviews beam manipulation for THz communications, from high-gain far-field beams to near-field beamfocusing (including nondiffracting Bessel beams), discussing the role and challenges of dynamic beam control across 0.1–10 THz. |
| B047 | 2026-06 | Luca del Biondo | **[Efficient Wireless Near-Field Links Between Bessel-Beam Launchers](https://doi.org/10.1109/OJAP.2025.3558890)** | IEEE Open J. Antennas Propag. | Millimeter wave | Zeroth-order Bessel | Core | Systematically analyzes near-field link efficiency between two types of Bessel-beam launchers (compact resonant cavity vs. partially open radial waveguide), showing an optimum distance for identical launchers and a striking efficiency gain when a reduced-size radial waveguide is replaced by a compact cavity. |
| B048 | 2026-07 | Aditya Jolly | **[Bessel Beam Optimization for Near-Field THz Communications under UE Location Uncertainty](https://doi.org/10.48550/arXiv.2607.07069)** | arXiv | THz / sub-THz | Zeroth-order Bessel | Core | Optimizes the cone angle of phase-only Bessel-like near-field beams under UE location uncertainty: closed-form approximations of the spectral-efficiency-optimal configuration for deterministic, Gaussian and uniform location errors match exhaustive search within 0.1% at complexity as low as O(1). |

---

## Abbreviations

| Abbreviation / term | Full name and explanation |
|---|---|
| BB | Bessel beam |
| NDW | Non-diffracting wave |
| DOF | Depth of field |
| HPBL | Half-power beam length |
| FoV | Field of view |
| FWHM | Full width at half maximum |
| OAM | Orbital angular momentum |
| PSS | Phase-shifting surface |
| LWA | Leaky-wave antenna |
| CLW | Cylindrical leaky wave |
| DDL | Discrete dielectric lens |
| FZP | Fresnel zone plate |
| GRIN | Gradient-index |
| RIS / IRS | Reconfigurable / intelligent reflecting surface |
| THz / sub-THz | Terahertz / sub-terahertz |
| ULA | Uniform linear array |
| XL-MIMO | Extremely large-scale MIMO |
| ISAC | Integrated sensing and communication |
| WPT | Wireless power transfer |
| MRT | Maximum ratio transmission |
| UTD | Uniform theory of diffraction |
| SHG | Second harmonic generation |
| UE | User equipment |
| CSI | Channel state information |
| SNR | Signal-to-noise ratio |
| Mie | Lorenz–Mie scattering theory |
| Frozen Wave | Nondiffracting wave with a preset longitudinal intensity profile built from Bessel beams |
| Meta-axicon | Axicon phase element implemented by a metasurface |
| Space–time light sheet | Ultrabroadband pulsed wave packet that does not diffract in one transverse dimension and time |

---

## Scope and conventions

1. **Scope**: public papers in which Bessel / nondiffracting beams are the research subject or a key candidate, drawn from the Zotero collection “Bessel Beam” (with three sub-collections: Nondiffracting Beam Theory, Bessel Beam Generation & Devices, Near-Field & THz Applications) and supplementary entries within the time span; nine context papers that use Bessel beams as a candidate, baseline or review background are included and marked as such.
2. **Track assignment**: each paper is assigned to exactly one track by its main contribution rather than mechanically following the Zotero sub-collection — e.g. Frozen-Wave theory papers go to nondiffracting theory, and link-level analyses of Bessel launchers go to applications.
3. **Numbering**: B001–B048 are chronological (ties keep Zotero order); `zotero_key` links each record back to the Zotero item.
4. **Band convention**: microwave (<26.5 GHz), millimeter wave (26.5–100 GHz), THz / sub-THz (≥100 GHz), optical. Devices or reviews covering two or more bands are labelled multi-band; theory without a carrier frequency is band-agnostic. For example, Ka-band PSS antennas (26.5–30.5 GHz) are counted as millimeter wave; 90 GHz axicons and 100 GHz array experiments are millimeter wave / THz respectively.
5. **Quantitative results**: frequencies, bandwidths, efficiencies and fields of view are quoted from the abstracts or full texts; the contribution and key-result sentences are the maintainer's summaries, with the Chinese version as the original and English as its faithful paraphrase.
6. **“—”** means not stated or not applicable; a few 2026 online-first papers carry a year only and are listed first within that year.

---

## Data and reproduction

The repository is a static site with two data layers: `data/zotero_raw.json` holds raw metadata pulled from Zotero (title, authors, venue, volume / issue / pages, DOI, abstract, tags), and `data/annotations.json` is the curated layer (track, relevance, band, beam type, methods, features, applications, bilingual contribution and key result, first-author organization). `tools/build_data.py` merges and validates them into `data/beams.json`; `tools/build_site.py` generates the front-end data and both READMEs.

```bash
# 1. (optional; requires a running Zotero with the local API enabled) sync raw metadata
python tools/fetch_zotero.py            # -> data/zotero_raw.json

# 2. merge curated annotations and validate
python tools/build_data.py              # -> data/beams.json

# 3. regenerate front-end data and both READMEs
python tools/build_site.py              # -> assets/data.js + README.md + README.en.md
```

To add or fix an entry, edit its object in `data/annotations.json` (keyed by Zotero item key) and run steps 2 and 3; run step 1 first if the Zotero collection was updated.

---

## Citation

```bibtex
@misc{mo2026besselindex,
  author       = {Mo, Jianhua},
  title        = {Bessel Beam Index: Nondiffracting Theory, Generation and Near-Field Applications},
  year         = {2026},
  howpublished = {\url{https://github.com/SJTU-WirelessAI-Lab/Bessel-Beam-Index}},
  note         = {SJTU Wireless AI Lab; data licensed under CC BY 4.0}
}
```

> Suggested attribution: Jianhua Mo, SJTU Wireless AI Lab, *Bessel Beam Index: Nondiffracting Theory, Generation and Near-Field Applications* (2026), https://github.com/SJTU-WirelessAI-Lab/Bessel-Beam-Index , CC BY 4.0.

---

## License

This repository uses a dual license separating data from code:

| Scope | Files | License |
|---|---|---|
| Data and documentation | `data/beams.json`, `data/annotations.json`, `data/i18n/*.json`, `assets/data.js`, `README.md`, `README.en.md` | CC BY 4.0 |
| Site code | `index.html`, `assets/app.js`, `assets/style.css`, `tools/*.py` | MIT |

**CC BY 4.0** permits copying, redistribution, adaptation and commercial use with **attribution** (author, source link and license link) and **an indication of changes**. **MIT** permits free use, modification and redistribution of the site code provided the copyright and permission notices are retained.

> Bibliographic facts (titles, authors, publication details) remain the property of the respective authors and publishers. The licenses cover only the structure, field values, annotations and code created in this repository; no paper PDFs are redistributed.

---

© 2026 SJTU-WirelessAI-Lab · Maintainer: Jianhua Mo (School of Integrated Circuits, Shanghai Jiao Tong University) · Data as of 2026-12
