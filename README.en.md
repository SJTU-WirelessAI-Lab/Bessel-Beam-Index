# Bessel Beam Index · Nondiffracting Theory, Generation & Applications

> [!IMPORTANT]
> 🌐 **Browse online**
> **[sjtu-wirelessai-lab.github.io/Bessel-Beam-Index](https://sjtu-wirelessai-lab.github.io/Bessel-Beam-Index/)**
> Searchable, filterable and sortable, with a roadmap matrix and distribution charts for the three tracks; switch between Chinese / English at the top right. The Markdown tables below are a static mirror.

[中文](README.md) ｜ **English**

A structured index of research on **Bessel beams and nondiffracting waves**: **105 papers**, from McLeod's axicon (1954) and Durnin's exact nondiffracting solutions (1987) to the latest 2026 results, organised into three tracks — **nondiffracting theory, generation & devices, and applications & systems** (near-field / THz communications, wireless power transfer, ISAC, localization, free-space optical communications, optical manipulation, imaging and laser machining) — with **publication year, venue, operating band, beam type, generation method, key features, applications, a one-sentence contribution and a quantitative key result** for every record, plus a paper link (DOI / arXiv) and the first-author affiliation.

> 📦 **Structured data**: [data/beams.json](data/beams.json) (all fields, directly parseable)
> ⚖️ **License**: data and documentation [CC BY 4.0](LICENSE), site code [MIT](LICENSE-CODE) — keep attribution when reusing.

The index currently covers **105** papers from **1954-08 to 2026-07-09** (73 years), **61** first-author organizations and **21** countries / regions. By track: nondiffracting theory **24**, generation & devices **47**, applications & systems **34**. By relevance: **93** core papers and **12** context papers.

**Time and focus**: **44** papers (42%) appeared in 2020 or later, of which **26** are in applications & systems; McLeod's axicon (1954) is the device precursor, Durnin's two papers (1987) founded nondiffracting theory, and the first axicon / holographic generation work appeared in 1988–1993. **Band**: optical 46, THz / sub-THz 24, millimeter wave 10 (THz and mmWave together 32%). **Methods** (multi-label): metasurfaces 14, lenses / phase-shifting surfaces 10, leaky-wave structures 9, antenna arrays 10, axicons / meta-axicons 13.

---

## Contents

- [Overview](#overview)
- [Distributions](#distributions)
- [Nondiffracting theory (24)](#nondiffracting-theory-24)
- [Generation & devices (47)](#generation--devices-47)
- [Applications & systems (34)](#applications--systems-34)
- [Abbreviations](#abbreviations)
- [Scope and conventions](#scope-and-conventions)
- [Data and reproduction](#data-and-reproduction)
- [Citation](#citation)
- [License](#license)

---

## Overview

| Track | Papers | Share | Time span | Focus |
|---|---|---|---|---|
| Nondiffracting theory | 24 | 23% | 1987–2024 | Exact solutions, self-healing mechanisms, space–time nondiffracting wave packets and reviews |
| Generation & devices | 47 | 45% | 1954–2026 | Axicon, metasurface, leaky-wave, antenna-array, lens / phase-shifting-surface launchers and devices |
| Applications & systems | 34 | 32% | 1993–2026 | Near-field / THz communications, wireless power transfer, ISAC, localization and channel measurements, plus free-space optical communications, optical manipulation, imaging and laser machining |
| **Total** | **105** | **100%** | **1954–2026** | IDs B001–B105, chronological |

### Distributions

Single-valued dimensions count records; multi-valued dimensions (methods / features / applications) count label occurrences, so a record may count several times.

**Track**

| Track | Papers | Share |
|---|---|---|
| Nondiffracting theory | 24 | 23% |
| Generation & devices | 47 | 45% |
| Applications & systems | 34 | 32% |

**Decade**

| Decade | Papers | Share |
|---|---|---|
| 1980s | 7 | 7% |
| 1990s | 10 | 10% |
| 2000s | 12 | 11% |
| 2010s | 31 | 30% |
| 2020s | 44 | 42% |

**Band**

| Band | Papers | Share |
|---|---|---|
| THz / sub-THz | 24 | 23% |
| Optical | 46 | 44% |
| Millimeter wave | 10 | 10% |
| Microwave | 13 | 12% |
| Multi-band | 5 | 5% |
| Band-agnostic (theory) | 7 | 7% |

**Beam type**

| Beam type | Papers | Share |
|---|---|---|
| Zeroth-order Bessel | 52 | 50% |
| Quasi-Bessel / quasi-nondiffracting | 10 | 10% |
| Higher-order / vortex Bessel | 12 | 11% |
| Frozen waves / space–time | 5 | 5% |
| General nondiffracting beams | 2 | 2% |
| Near-field focusing / multi-focus | 1 | 1% |
| General / other beams | 23 | 22% |

**Methods** (multi-label)

| Method | Papers | Share |
|---|---|---|
| Analytical theory / modeling | 72 | 35% |
| Experiment / measurement | 58 | 28% |
| Beam synthesis / optimization | 19 | 9% |
| Metasurface / metamaterial | 14 | 7% |
| Axicon / meta-axicon | 13 | 6% |
| Antenna array | 10 | 5% |
| Lens / phase-shifting surface | 10 | 5% |
| Leaky-wave / radial waveguide | 9 | 4% |

**Features** (multi-label)

| Feature | Papers | Share |
|---|---|---|
| Nondiffracting / long depth of field | 96 | 49% |
| Self-healing / blockage-resilient | 19 | 10% |
| Higher-order / vortex / OAM | 18 | 9% |
| Beam steering / off-axis control | 11 | 6% |
| Low-cost / easy fabrication | 10 | 5% |
| Longitudinal shaping / frozen waves | 10 | 5% |
| Broadband / ultrabroadband | 9 | 5% |
| Polarization control / dual-pol | 7 | 4% |
| Frequency / wavelength tunable | 6 | 3% |
| Uniform axial intensity | 6 | 3% |
| Multibeam / multi-target | 4 | 2% |

**Applications** (multi-label)

| Application | Papers | Share |
|---|---|---|
| Beam devices | 44 | 25% |
| Wireless communications | 30 | 17% |
| Near-field links / focusing | 25 | 14% |
| Fundamental theory | 23 | 13% |
| Optical manipulation / nonlinear optics | 20 | 11% |
| Wireless power transfer | 14 | 8% |
| Imaging / detection | 8 | 5% |
| Sensing / ISAC | 5 | 3% |
| Channel modeling / measurement | 3 | 2% |
| Reconfigurable intelligent surfaces | 2 | 1% |
| Near-field localization | 1 | 1% |

**Document type**

| Document type | Papers | Share |
|---|---|---|
| Journal article | 79 | 75% |
| Review / tutorial | 15 | 14% |
| Conference paper | 7 | 7% |
| Preprint | 4 | 4% |

**First-author organizations (≥2 papers)**

| Organization | Papers |
|---|---|
| Sapienza University of Rome | 8 |
| University of St Andrews | 7 |
| Xidian University | 5 |
| SUNY Polytechnic Institute | 5 |
| University of Campinas (UNICAMP) | 4 |
| University of Michigan | 4 |
| University of Rochester | 3 |
| Palacký University Olomouc | 3 |
| Southeast University | 3 |
| Huazhong University of Science and Technology (HUST) | 3 |
| University of Electronic Science and Technology of China (UESTC) | 3 |
| City University of Hong Kong | 3 |
| The University of Electro-Communications | 3 |
| Helsinki University of Technology | 2 |
| Max Planck Institute for the Science of Light | 2 |
| University of Rennes | 2 |

**Country / region**

| Country / region | Papers | Share |
|---|---|---|
| United States | 26 | 25% |
| China | 21 | 20% |
| Italy | 11 | 10% |
| United Kingdom | 9 | 9% |
| Japan | 5 | 5% |
| Germany | 4 | 4% |
| Czechia | 4 | 4% |
| Brazil | 4 | 4% |
| Finland | 3 | 3% |
| France | 3 | 3% |
| Hong Kong, China | 3 | 3% |
| Russia | 2 | 2% |
| Sweden | 2 | 2% |
| India | 1 | 1% |
| Mexico | 1 | 1% |
| Belarus | 1 | 1% |
| Saudi Arabia | 1 | 1% |
| Canada | 1 | 1% |
| Australia | 1 | 1% |
| Slovenia | 1 | 1% |
| Spain | 1 | 1% |

---

## Nondiffracting theory (24)

Exact solutions, self-healing mechanisms, space–time nondiffracting wave packets and reviews. Ordered by publication date, oldest first, matching the ID order.

| Code | Published | First author | Title | Venue | Band | Beam type | Relevance | Contribution |
|---|---|---|---|---|---|---|---|---|
| B002 | 1987-04 | J. Durnin | **[Exact solutions for nondiffracting beams I The scalar theory](https://doi.org/10.1364/JOSAA.4.000651)** | J. Opt. Soc. Am. A | Optical | General nondiffracting beams | Core | First exact solutions of the scalar wave equation for nondiffracting beams: the transverse intensity profile stays unchanged under free-space propagation, with spots as narrow as a few wavelengths and an unbounded depth of field; finite-aperture approximations are shown to retain a very large depth of field. |
| B003 | 1987-04 | J. Durnin | **[Diffraction-free beams](https://doi.org/10.1103/PhysRevLett.58.1499)** | Phys. Rev. Lett. | Optical | Zeroth-order Bessel | Core | First experimental demonstration of diffraction-free (Bessel) beams: a beam produced by an annular aperture keeps its transverse spot almost unchanged while propagating, until its energy is gradually depleted, confirming Durnin's prediction. |
| B004 | 1987-12 | F. Gori | **[Bessel-Gauss beams](https://doi.org/10.1016/0030-4018(87)90276-8)** | Opt. Commun. | Optical | General / other beams | Core | Introduces Bessel–Gauss beams, in which a Gaussian envelope modulates a zero-order Bessel beam to yield a finite-energy, experimentally realizable paraxial family that remains approximately nondiffracting over a finite range. |
| B005 | 1988-02 | J. Durnin | **[Comparison of Bessel and Gaussian beams](https://doi.org/10.1364/OL.13.000079)** | Opt. Lett. | Optical | Zeroth-order Bessel | Core | Compares Bessel and Gaussian beams with the same initial total power and the same FWHM in terms of divergence and power-transport efficiency, quantifying the energy cost of the Bessel beam's long depth of field. |
| B007 | 1989-01 | G. Indebetouw | **[Nondiffracting optical fields: some remarks on their analysis and synthesis](https://doi.org/10.1364/josaa.6.000150)** | J. Opt. Soc. Am. A | Optical | Zeroth-order Bessel | Core | Reinterprets nondiffracting beams through McCutchen's diffraction theory in the spatial-frequency domain, derives the necessary conditions for nondiffracting fields, and discusses synthesis methods and practical limitations. |
| B009 | 1991-09 | S.R. Mishra | **[A vector wave analysis of a Bessel beam](https://doi.org/10.1016/0030-4018(91)90386-r)** | Opt. Commun. | Optical | Zeroth-order Bessel | Core | Presents a vector-wave analysis of the Bessel beam, giving rigorous field-component solutions and highlighting the limits of the scalar approximation under tight focusing or subwavelength conditions. |
| B010 | 1991-12 | Michael R. LaPointe | **[Review of nondiffracting Bessel beams](https://doi.org/10.1117/12.48657)** | Proc. SPIE | Optical | Zeroth-order Bessel | Core | Reviews the theory and early experiments on nondiffracting Bessel beams and reinterprets the reported long propagation distances as an artefact of the generating optics, concluding that nondiffracting propagation had not yet been rigorously demonstrated experimentally. |
| B014 | 1995-08 | Zdeněk Bouchal | **[Non-diffractive Vector Bessel Beams](https://doi.org/10.1080/09500349514551361)** | J. Mod. Opt. | Optical | Higher-order / vortex Bessel | Core | Studies arbitrary-order vector Bessel beams both as exact solutions of the vector Helmholtz equation and as superpositions of angular-spectrum components, analyzing transverse and longitudinal fields for radial, azimuthal, circular and linear polarizations. |
| B016 | 1996-06 | V. Bagini | **[Generalized Bessel-Gauss beams](https://doi.org/10.1080/09500349608232794)** | J. Mod. Opt. | Optical | General / other beams | Core | Develops a superposition model for Bessel–Gauss beams including higher orders, introduces modified Bessel–Gauss beams, and unifies them into a generalized family whose propagation is studied analytically and numerically. |
| B017 | 1998-06 | Z. Bouchal | **[Self-reconstruction of a distorted nondiffracting beam](https://doi.org/10.1016/S0030-4018(98)00085-6)** | Opt. Commun. | Optical | Zeroth-order Bessel | Core | Theoretical and experimental study of the self-reconstruction of a distorted nondiffracting (Bessel) beam: after partial blockage the beam recovers its original transverse intensity profile within a finite propagation distance. |
| B021 | 2002-03 | K Volke-Sepulveda | **[Orbital angular momentum of a high-order Bessel light beam](https://doi.org/10.1088/1464-4266/4/2/373)** | J. Opt. B: Quantum Semiclass. Opt. | Optical | Higher-order / vortex Bessel | Core | Calculates the orbital angular momentum density of high-order Bessel beams within a rigorous vectorial treatment and experimentally demonstrates angular-momentum transfer to trapped particles with reversible rotation. |
| B023 | 2003-07 | Zdeněk Bouchal | **[Nondiffracting Optical Beams: Physical Properties, Experiments, and Applications](https://doi.org/10.1023/a:1024802801048)** | Czech. J. Phys. | Optical | General / other beams | Core | Reviews the physical properties, experimental generation and representative applications of nondiffracting beams, covering propagation invariance, self-reconstruction and uses in optical tweezers, nonlinear optics and atom optics. |
| B025 | 2004 | Michel Zamboni-Rached | **[Stationary optical wave fields with arbitrary longitudinal shape by superposing equal frequency Bessel beams: Frozen Waves](https://doi.org/10.1364/opex.12.004001)** | Opt. Express | Optical | Frozen waves / space–time | Core | Introduces frozen waves: superpositions of equal-frequency Bessel beams that create a stationary, highly localized wave field whose longitudinal intensity pattern can be arbitrarily shaped over a chosen range. |
| B026 | 2005-01 | D McGloin | **[Bessel beams: Diffraction in a new light](https://doi.org/10.1080/0010751042000275259)** | Contemp. Phys. | Optical | General / other beams | Core | A comprehensive review of the wave-optical foundations and experimental generation of Bessel beams (annular slits, axicons, holograms) and their uses in nonlinear optics, ultrashort pulses, atom guiding and optical manipulation. |
| B027 | 2005-11 | Michel Zamboni-Rached | **[Theory of “frozen waves”: modeling the shape of stationary wave fields](https://doi.org/10.1364/josaa.22.002465)** | J. Opt. Soc. Am. A | Optical | Frozen waves / space–time | Core | Establishes the theory of frozen waves, providing an analytical and experimental framework to tailor arbitrary longitudinal intensity patterns through equal-frequency Bessel-beam superpositions, with only the carrier propagating inside the static envelope. |
| B031 | 2010-06 | M. Mazilu | **[Light beats the spread: “non‐diffracting” beams](https://doi.org/10.1002/lpor.200910019)** | Laser Photonics Rev. | Optical | General / other beams | Core | Reviews the theory, generation and properties of “non-diffracting” beams including Bessel, Mathieu and Airy beams, together with applications in imaging, micromanipulation, nonlinear optics and optical transfection. |
| B039 | 2014-08 | E. Recami | **[Non-Diffracting Waves: A new introduction](https://doi.org/10.48550/arXiv.1408.6503)** | arXiv | Band-agnostic (theory) | Frozen waves / space–time | Core | A broad introduction to non-diffracting waves: from Bessel beams and X-waves to Frozen Waves, covering finite-energy truncation, forward-propagation conditions, relativistic interpretation and optical-tweezers applications. |
| B041 | 2014-12 | A. Aiello | **[Wave-optics description of self-healing mechanism in bessel beams](https://doi.org/10.1364/OL.39.006819)** | Opt. Lett. | Optical | Zeroth-order Bessel | Core | Wave-optics description of the self-healing mechanism of Bessel beams, deriving an analytical expression for the minimum propagation distance required for reconstruction behind an obstacle. |
| B042 | 2015-01 | Andrea Aiello | **[Self-healing of Gaussian and Bessel beams: a critical comparison](https://doi.org/10.48550/arXiv.1501.05722)** | arXiv | Optical | Zeroth-order Bessel | Core | Critically compares self-healing of Gaussian and Bessel beams: any beam can reconstruct itself to some extent (the Arago spot being one example); derives a new minimum reconstruction distance valid for arbitrary beams and proposes a witness function quantifying self-healing. |
| B057 | 2017-11 | H. Esat Kondakci | **[Diffraction-free space–time light sheets](https://doi.org/10.1038/s41566-017-0028-9)** | Nat. Photonics | Optical | Frozen waves / space–time | Core | Introduces and demonstrates space–time light sheets: nondiffracting pulsed wave packets localized in one transverse dimension and time, extending nondiffracting beams from monochromatic continuous waves to ultrabroadband pulses. |
| B058 | 2018-05 | Daniel Headland | **[Tutorial: Terahertz beamforming, from concepts to realizations](https://doi.org/10.1063/1.5011063)** | APL Photonics | THz / sub-THz | General / other beams | Context | Tutorial on terahertz beamforming that reconciles microwave array-antenna theory with photonic diffractive optics, reviewing geometric optics, phased arrays, leaky-wave antennas, reflectarrays and transmitarrays and comparing their suitability. |
| B064 | 2020-11 | Svetlana Nikolaevna Khonina | **[Bessel Beam: Significance and Applications—A Progressive Review](https://doi.org/10.3390/mi11110997)** | Micromachines | Optical | General / other beams | Core | Presents a broad review of Bessel-beam generation, properties such as diffraction resistance and self-reconstruction, and applications in optical trapping, material processing, OCT, super-resolution, tight focusing and free-space optical communications. |
| B079 | 2024-02 | Michel Zamboni-Rached | **[Shaping High-Order Diffraction-Free Beams Through Continuous Superposition of Bessel Beams](https://arxiv.org/abs/2402.02828)** | arXiv | Optical | Frozen waves / space–time | Core | Constructs high-order Frozen Waves with topological charge by continuously superposing Bessel beams, providing exact analytic solutions for arbitrarily prescribed longitudinal intensity patterns at micrometer scales for optical tweezers, particle trapping and atom guidance. |
| B084 | 2024-06 | A Srinivasa Rao | **[A conceptual review on Bessel beams](https://doi.org/10.1088/1402-4896/ad4921)** | Phys. Scr. | Optical | Zeroth-order Bessel | Core | A review of 36 years of Bessel-beam research: fundamental concepts and theoretical origin, experimental generation methods, structured modes including higher-order/vortex beams, and applications, advantages and challenges. |

## Generation & devices (47)

Axicon, metasurface, leaky-wave, antenna-array, lens / phase-shifting-surface launchers and devices. Ordered by publication date, oldest first, matching the ID order.

| Code | Published | First author | Title | Venue | Band | Beam type | Relevance | Contribution |
|---|---|---|---|---|---|---|---|---|
| B001 | 1954-08 | John H. McLeod | **[The Axicon: A New Type of Optical Element](https://doi.org/10.1364/josa.44.000592)** | J. Opt. Soc. Am. | Optical | General / other beams | Context | Introduces and names the axicon, explains how a conical lens maps a point source into a continuous focal line, and describes its use in telescopes and autocollimators—laying the device foundation for later axicon-based Bessel-beam generation. |
| B006 | 1988-10 | Jari Turunen | **[Holographic generation of diffraction-free beams](https://doi.org/10.1364/ao.27.003959)** | Appl. Opt. | Optical | Zeroth-order Bessel | Core | Proposes holographic optical elements for generating diffraction-free beams, with theoretical analysis and experimental demonstration, pioneering the hologram/SLM route to Bessel-beam generation. |
| B008 | 1989-11 | Antti Vasara | **[Realization of general nondiffracting beams with computer-generated holograms](https://doi.org/10.1364/josaa.6.001748)** | J. Opt. Soc. Am. A | Optical | General / other beams | Core | Shows by stationary-phase analysis that any nondiffracting field can be approximated with a single computer-generated hologram, and experimentally realizes arbitrary-order Bessel beams and rotationally nonsymmetric fields using binary-amplitude and four-level phase holograms. |
| B011 | 1992-12 | Graeme Scott | **[Efficient generation of nearly diffraction-free beams using an axicon](https://doi.org/10.1117/12.60017)** | Opt. Eng. | Optical | Zeroth-order Bessel | Core | Uses a ZnSe axicon to efficiently generate nearly diffraction-free Bessel beams at 10.6 μm, keeping a ~170 μm central spot over 11 cm and demonstrating laser drilling of plexiglass. |
| B013 | 1993-11 | Jeffrey A. Davis | **[Diffraction-free beams generated with programmable spatial light modulators](https://doi.org/10.1364/ao.32.006368)** | Appl. Opt. | Optical | Zeroth-order Bessel | Core | Generates diffraction-free beams with diffractive optical elements written on a programmable magneto-optic spatial light modulator, laterally shifting and rotating the beam axis by changing the pattern. |
| B015 | 1996-02 | Carl Paterson | **[Higher-order Bessel waves produced by axicon-type computer-generated holograms](https://doi.org/10.1016/0030-4018(95)00637-0)** | Opt. Commun. | Optical | Higher-order / vortex Bessel | Core | Introduces axicon-type computer-generated holograms that combine conical and azimuthal phases to produce higher-order Bessel waves. |
| B018 | 1999-11 | S Monk | **[The generation of Bessel beams at millimetre-wave frequencies by use of an axicon](https://doi.org/10.1016/S0030-4018(99)00463-0)** | Opt. Commun. | Millimeter wave | Zeroth-order Bessel | Core | First extension of the axicon to millimeter waves: at 90 GHz an axicon generates a Bessel beam with a ~4 mm central lobe maintained over more than 60 mm. |
| B019 | 2000-04 | J. Arlt | **[Generation of high-order Bessel beams by use of an axicon](https://doi.org/10.1016/s0030-4018(00)00572-1)** | Opt. Commun. | Optical | Higher-order / vortex Bessel | Core | Demonstrates that axicons efficiently generate high-order Bessel beams of arbitrary order and analyzes how axicon–lens combinations control order, size and propagation, providing practical sources for high-order Bessel tweezers. |
| B024 | 2003-11 | Narupon Chattrapiban | **[Generation of nondiffracting Bessel beams by use of a spatial light modulator](https://doi.org/10.1364/ol.28.002183)** | Opt. Lett. | Optical | Higher-order / vortex Bessel | Core | Uses a programmable spatial light modulator with 64-level phase holograms to generate nondiffracting Bessel beams carrying phase singularities, greatly improving diffraction efficiency over binary gratings while controlling spot size and deflection in real time. |
| B028 | 2008-08 | Oto Brzobohatý | **[High quality quasi-Bessel beam generated by round-tip axicon](https://doi.org/10.1364/oe.16.012688)** | Opt. Express | Optical | Quasi-Bessel / quasi-nondiffracting | Core | Theoretically and experimentally studies the zero-order quasi-Bessel beam formed by a round-tip axicon, shows that tip refraction causes unwanted intensity modulation, and removes it by spatial filtering in the Fourier plane. |
| B029 | 2009-08 | Tomáš Čižmár | **[Tunable Bessel light modes: engineering the axial propagation](https://doi.org/10.1364/oe.17.015558)** | Opt. Express | Optical | Zeroth-order Bessel | Core | Introduces a technique to engineer the axial intensity of Bessel beams, producing modes with constant on-axis intensity or a varying propagation constant that scales the transverse cross-section along the propagation direction. |
| B030 | 2009-12 | Ruslan Vasilyeu | **[Generating superpositions of higher–order Bessel beams](https://doi.org/10.1364/oe.17.023389)** | Opt. Express | Optical | Higher-order / vortex Bessel | Core | First experimental generation of superpositions of higher-order Bessel beams using an SLM and a ring-slit aperture; the intensity pattern rotates on propagation even when the net orbital angular momentum is zero. |
| B035 | 2011-06 | Mohamed A. Salem | **[Microwave Bessel Beams Generation Using Guided Modes](https://doi.org/10.1109/tap.2011.2143683)** | IEEE Trans. Antennas Propag. | Microwave | Zeroth-order Bessel | Core | Devises a microwave Bessel-beam generation method based on superposing guided TE modes of a metallic waveguide, computing modal coefficients by power orthogonality and exciting them with coaxial loop antennas. |
| B036 | 2012-08 | Mauro Ettorre | **[Generation of Propagating Bessel Beams Using Leaky-Wave Modes](https://doi.org/10.1109/TAP.2012.2201088)** | IEEE Trans. Antennas Propag. | Multi-band | Zeroth-order Bessel | Core | Proposes a Bessel-beam launcher based on a radial leaky-wave waveguide (capacitive sheet over a ground plane) whose azimuthally invariant leaky mode has a zeroth-order Bessel normal electric field; provides synthesis rules and a coaxial feed. |
| B037 | 2013-04 | Pierre Lemaitre-Auger | **[Generation of Bessel Beams by Two-Dimensional Antenna Arrays Using Sub-Sampled Distributions](https://doi.org/10.1109/TAP.2012.2232263)** | IEEE Trans. Antennas Propag. | Multi-band | Quasi-Bessel / quasi-nondiffracting | Core | Generates quasi-Bessel beams with a 2-D planar antenna array using a sub-sampled excitation (~4λ spacing) synthesized analytically by least-mean-square error, maintaining a well-collimated beam with low ripple over ~300λ. |
| B038 | 2014-08 | Agnese Mazzinghi | **[Large Depth of Field Pseudo-Bessel Beam Generation With a RLSA Antenna](https://doi.org/10.1109/tap.2014.2324557)** | IEEE Trans. Antennas Propag. | Microwave | Quasi-Bessel / quasi-nondiffracting | Core | Uses a holographically designed radial-line slot array to generate a pseudo-Bessel beam with a propagation distance of several hundred wavelengths in the microwave/millimeter-wave band, demonstrated for non-contact buried-mine detection. |
| B040 | 2014-10 | Carl Pfeiffer | **[Controlling Vector Bessel Beams with Metasurfaces](https://doi.org/10.1103/physrevapplied.2.044012)** | Phys. Rev. Applied | Optical | General / other beams | Core | Designs metasurfaces that convert an ordinary Gaussian beam into a vector Bessel beam with tailored transverse phase and polarization profiles, targeting particle trapping, near-field probes and laser machining. |
| B043 | 2015-03 | Ben Geng Cai | **[Generation of spatial Bessel beams using holographic metasurface](https://doi.org/10.1364/oe.23.007593)** | Opt. Express | Microwave | Zeroth-order Bessel | Core | Uses backward leaky-wave radiation from a holographic metasurface to produce spatial Bessel beams in the microwave regime, tailoring surface impedance via patch sizes to control the radiated field. |
| B044 | 2015-06 | Mauro Ettorre | **[Experimental Validation of Bessel Beam Generation Using an Inward Hankel Aperture Distribution](https://doi.org/10.1109/tap.2015.2419261)** | IEEE Trans. Antennas Propag. | Microwave | Zeroth-order Bessel | Core | Experimentally validates nondiffractive Bessel-beam generation from an inward cylindrical traveling-wave aperture distribution: a 12.5 GHz RLSA maintains a stable ~20 mm half-power beamwidth over more than 12 wavelengths. |
| B045 | 2015-06 | Mei Qing Qi | **[A Broadband Bessel Beam Launcher Using Metamaterial Lens](https://doi.org/10.1038/srep11732)** | Sci. Rep. | Microwave | Quasi-Bessel / quasi-nondiffracting | Core | A gradient-index (GRIN) metamaterial lens converts the spherical wave of a waveguide antenna into a conical wave, producing broadband quasi-Bessel beams from 12 to 18 GHz maintained beyond 1 m, verified by simulation and experiment. |
| B046 | 2015-10 | B. A. Knyazev | **[Generation of Terahertz Surface Plasmon Polaritons Using Nondiffractive Bessel Beams with Orbital Angular Momentum](https://doi.org/10.1103/physrevlett.115.163901)** | Phys. Rev. Lett. | THz / sub-THz | Higher-order / vortex Bessel | Core | Converts a free-electron-laser Gaussian beam (λ = 141 μm) into THz Bessel vortex beams with l = ±1, ±2 using silicon binary diffractive optics, revealing that surface-plasmon generation efficiency depends on the azimuthal component of the incident Poynting vector. |
| B047 | 2015-12 | Xuli Wei | **[Generation of arbitrary order Bessel beams via 3D printed axicons at the terahertz frequency range](https://doi.org/10.1364/ao.54.010641)** | Appl. Opt. | THz / sub-THz | Higher-order / vortex Bessel | Core | Generates arbitrary-order Bessel beams at 0.3 THz with 3D-printed helical axicons, characterizing the fields by 3D scanning and verifying topological charges with fork-like interferograms for THz imaging and OAM communications. |
| B048 | 2016-03 | Walter Fuscaldo | **[Higher-Order Leaky-Mode Bessel-Beam Launcher](https://doi.org/10.1109/tap.2015.2513076)** | IEEE Trans. Antennas Propag. | Millimeter wave | Zeroth-order Bessel | Core | Presents a higher-order leaky-mode Bessel-beam launcher formed by a capacitive sheet over a ground plane, avoiding thin dielectric layers and keeping a stable ~4.3 mm spot at 38–39.5 GHz. |
| B050 | 2016-10 | Shuo Liu | **[Anomalous Refraction and Nondiffractive Bessel-Beam Generation of Terahertz Waves through Transmission-Type Coding Metasurfaces](https://doi.org/10.1021/acsphotonics.6b00515)** | ACS Photonics | THz / sub-THz | Zeroth-order Bessel | Core | Transmission-type coding metasurfaces realize anomalous refraction and nondiffractive Bessel-beam generation at terahertz frequencies, with phase-coding design, simulations and experiments. |
| B051 | 2016-12 | Yi Cheng Zhong | **[Ka-Band Wideband Large Depth-of-Field Beam Generation Through a Phase Shifting Surface Antenna](https://doi.org/10.1109/TAP.2016.2618849)** | IEEE Trans. Antennas Propag. | Millimeter wave | Quasi-Bessel / quasi-nondiffracting | Core | A wideband phase-shifting-surface (PSS) antenna synthesizes the aperture phase by least-mean-square error to generate a stable, large-depth-of-field quasi-nondiffracting beam over 26.5–30.5 GHz with a fixed Z_max. |
| B052 | 2016-12 | Wei Ting Chen | **[Generation of wavelength-independent subwavelength Bessel beams using metasurfaces](https://doi.org/10.1038/lsa.2016.259)** | Light Sci. Appl. | Optical | Zeroth-order Bessel | Core | Realizes ultrathin dielectric meta-axicons with numerical aperture up to 0.9 that generate subwavelength Bessel beams with FWHM down to ~λ/3 and wavelength-independent transverse intensity profiles. |
| B054 | 2017-04 | Davide Comite | **[Exciting Vorticity Through Higher Order Bessel Beams With a Radial-Line Slot-Array Antenna](https://doi.org/10.1109/tap.2017.2670503)** | IEEE Trans. Antennas Propag. | Microwave | Higher-order / vortex Bessel | Core | Synthesizes an inward cylindrical traveling-wave distribution over a finite aperture to generate, with an RLSA, a first-order Bessel vortex (a higher-order nondiffracting beam with azimuthal phase variation) in the radiative near field. |
| B055 | 2017-10 | Erik Saturnino Gamez Rodriguez | **[On the Generation of Nondiffracting Beams in Extremely Subwavelength Applications](https://doi.org/10.1109/tap.2017.2734160)** | IEEE Trans. Antennas Propag. | Band-agnostic (theory) | Zeroth-order Bessel | Core | Designs and experimentally tests extremely subwavelength evanescent Bessel-beam launchers whose concentric-coil apertures are optimized by orthogonal matching pursuit, achieving field correlations above 0.9 at 13.66/13.86 MHz. |
| B056 | 2017-10 | Yi Chen Zhong | **[Wideband Quasi-Nondiffraction Beam With Accurately Controllable Propagating Angle and Depth-of-Field](https://doi.org/10.1109/TAP.2017.2736536)** | IEEE Trans. Antennas Propag. | Millimeter wave | Quasi-Bessel / quasi-nondiffracting | Core | An off-axis quasi-nondiffracting beam is generated by a PSS antenna that combines off-axis focusing with zeroth-order Bessel-beam design, independently and accurately controlling the propagation angle and depth of field over 27–31 GHz. |
| B059 | 2018-06 | Davide Comite | **[Radially Periodic Leaky-Wave Antenna for Bessel Beam Generation Over a Wide-Frequency Range](https://doi.org/10.1109/TAP.2018.2823862)** | IEEE Trans. Antennas Propag. | Microwave | Zeroth-order Bessel | Core | A radially periodic 2-D leaky-wave antenna (annular metal strip grating on a grounded slab) supporting a cylindrical leaky wave generates zeroth-order Bessel beams over 15–21 GHz, validated by dispersion analysis and measurements. |
| B060 | 2018-10 | Peng-Yu Feng | **[Generation of Bessel Beams at Millimeter-Wave Band Using 3-D Printed Axicon Lenses](https://ieeexplore.ieee.org/document/8627640)** | ISAP 2018 | Millimeter wave | Zeroth-order Bessel | Core | A 3-D printed discrete dielectric axicon lens (radius 6.56λ0) fed by a V-band horn generates a Bessel beam at 60 GHz with amplitude ripple below 3 dB over more than 30λ0. |
| B061 | 2019-08 | Pei Zhang | **[Design, Measurement and Analysis of Near-Field Focusing Reflective Metasurface for Dual-Polarization and Multi-Focus Wireless Power Transfer](https://doi.org/10.1109/ACCESS.2019.2934135)** | IEEE Access | Microwave | Near-field focusing / multi-focus | Context | An X-band dual-polarized multi-focus near-field-focusing reflective metasurface realizes single-focus, dual-focus and dual-polarized single-focus modes with measured maximum focusing efficiencies of 71.6%, 68.3% and 65.9% for multi-target wireless power transfer. |
| B062 | 2020-02 | Hua Long | **[Generation of second harmonic Bessel beams through hybrid meta-axicons](https://doi.org/10.1364/OE.384699)** | Opt. Express | Optical | Zeroth-order Bessel | Core | A nonlinear meta-axicon based on Au/WS2 hybrid nanostructures generates zeroth- and first-order second-harmonic Bessel beams under 810 nm femtosecond excitation; SHG efficiency, nondiffracting distance and FWHM are analyzed. |
| B063 | 2020-08 | Geng-Bo Wu | **[A 2-D Beam-Scanning Bessel Launcher for Terahertz Applications](https://doi.org/10.1109/TAP.2020.2988936)** | IEEE Trans. Antennas Propag. | THz / sub-THz | Quasi-Bessel / quasi-nondiffracting | Core | A 300 GHz Bessel-beam launcher based on two in-plane rotatable discrete dielectric lenses steers the beam in azimuth and elevation by co-/counter-rotation, achieving an 86.2° field of view; lenses are 3-D printed. |
| B067 | 2021-06 | Geng-Bo Wu | **[3-D Printed Terahertz Lens to Generate Higher Order Bessel Beams Carrying OAM](https://doi.org/10.1109/tap.2020.3030915)** | IEEE Trans. Antennas Propag. | THz / sub-THz | Higher-order / vortex Bessel | Core | Proposes 3D-printed discrete dielectric lenses that merge hyperbolic, spiral-phase and axicon functions to generate nondiffractive Bessel vortex beams carrying OAM at 300 GHz. |
| B068 | 2022-07 | Arjun Singh | **[Wavefront Engineering at Terahertz Frequencies Through Intelligent Reflecting Surfaces](https://doi.org/10.1109/SPAWC51304.2022.9833975)** | IEEE SPAWC 2022 | THz / sub-THz | General / other beams | Context | Derives performance criteria, design constraints and operating modes of THz IRS, argues for near-field wavefront codebooks under device constraints, and numerically benchmarks Bessel-beam wavefronts against conventional beamforming at (sub-)THz. |
| B071 | 2022-10 | Hao Xue | **[Multitarget Wireless Power Transfer System Using Metasurface for Quasi-Bessel Beams With Large Half Power Beam Length](https://doi.org/10.1109/TMTT.2022.3197619)** | IEEE Trans. Microw. Theory Techn. | Microwave | Quasi-Bessel / quasi-nondiffracting | Core | A transmissive-metasurface multi-target wireless power transfer system shapes a uniform energy distribution over the nondiffracting region of quasi-Bessel beams, extending the half-power beam length by 10% and giving nearly equal efficiency to five targets. |
| B072 | 2022-12 | Edoardo Negri | **[A Leaky-Wave Analysis of Resonant Bessel-Beam Launchers: Design Criteria, Practical Examples, and Potential Applicationsat Microwave and Millimeter-Wave Frequencies](https://doi.org/10.3390/mi13122230)** | Micromachines | Multi-band | Zeroth-order Bessel | Core | Provides a unified leaky-wave analysis of resonant Bessel-beam launchers, distills design rules valid across feeding schemes, polarizations and fabrication technologies, and presents microwave/millimeter-wave examples and applications. |
| B073 | 2023-02 | Edoardo Negri | **[Leaky-Wave Analysis of TM-, TE-, and Hybrid-Polarized Aperture-Fed Bessel-Beam Launchers for Wireless-Power-Transfer Links](https://doi.org/10.1109/TAP.2022.3231086)** | IEEE Trans. Antennas Propag. | Microwave | Zeroth-order Bessel | Core | Analyzes Fabry–Perot-cavity Bessel-beam launchers in which a horizontal magnetic dipole excites both TM and TE leaky modes, develops a hybrid-polarization leaky-wave framework and compares TM, TE and hybrid launchers for near-field WPT links. |
| B076 | 2023-08 | Chenfeng Yang | **[Terahertz Bessel Beam Scanning Enabled by Dispersion-Engineered Metasurface](https://doi.org/10.1109/TMTT.2023.3234610)** | IEEE Trans. Microw. Theory Techn. | THz / sub-THz | Zeroth-order Bessel | Core | A dispersion-engineered reflective metasurface with 79×79 subwavelength elements synthesizes off-axis Bessel phase profiles at multiple frequencies, scanning the radiated beam from 6.4° to 15.2° by changing frequency over 0.8–1.1 THz. |
| B080 | 2024-03 | Nan Li | **[A Broadband Transmissive Metasurface for Non-Diffractive THz OAM Multiplexing and Communication](https://doi.org/10.1109/tap.2024.3362374)** | IEEE Trans. Antennas Propag. | THz / sub-THz | Higher-order / vortex Bessel | Core | Proposes a broadband Huygens transmissive metasurface combining hyperbolic, OAM and axicon phases to multiplex two high-order Bessel OAM beams at 0.1 THz, demonstrating a 112 Gbit/s photonic THz wireless link. |
| B082 | 2024-06 | Aleš Simončič | **[Near-field Beam Steering with Planar Antenna Array](https://doi.org/10.1109/BalkanCom61808.2024.10557212)** | BalkanCom 2024 | THz / sub-THz | Zeroth-order Bessel | Core | Proposes near-field beam steering with a planar array by rotating the phase-wavefront function to any azimuth/elevation while preserving beam shape; at 100 GHz Bessel steering is shown to incur non-negligible cross-polarization mismatch compared with Gaussian beams. |
| B086 | 2024-09 | Zhongsheng Zhai | **[High uniformity Bessel beams with angle-controllable steering](https://doi.org/10.1364/OE.531401)** | Opt. Express | Optical | Zeroth-order Bessel | Core | Combines a Fresnel zone plate with an apodizing phase axicon optimized by a genetic algorithm and nonlinear optimization to produce Bessel beams with highly uniform axial intensity and continuously controllable angle: 94.66% uniformity over a 4.07° range with 0.0008° resolution. |
| B088 | 2024-12 | Zhaoqiang Gao | **[Quasi-Nondiffractive Multibeam Antennas Based on Phase Shift Surfaces](https://doi.org/10.1109/TAP.2024.3484170)** | IEEE Trans. Antennas Propag. | Millimeter wave | Quasi-Bessel / quasi-nondiffracting | Core | Imports far-field multibeam phase synthesis into the near field: a PSS antenna generates quasi-nondiffractive multibeams whose scan angle, depth of field and field-amplitude ratio are independently controllable, even when outer rings overlap (four antennas simulated and measured at 29 GHz). |
| B091 | 2025-03 | E. Negri | **[Ultra-long-range Bessel beams via leaky waves with mitigated open stopband](https://doi.org/10.1063/5.0253371)** | Appl. Phys. Lett. | Multi-band | Zeroth-order Bessel | Core | Applies open-stopband mitigation to a leaky-wave Bessel-beam launcher to substantially extend its nondiffractive range, with theory and full-wave simulations showing a range of about 25 m. |
| B095 | 2025-11 | Zhaoqiang Gao | **[Generation of Quasi-Nondiffractive Beams With Steerable Nondiffracting Regions and Scanning Angles](https://doi.org/10.1109/TAP.2025.3589730)** | IEEE Trans. Antennas Propag. | Millimeter wave | Quasi-Bessel / quasi-nondiffracting | Core | Makes the starting point of the nondiffracting region steerable away from the antenna aperture for the first time, and controls the nondiffracting region and scan angle independently; five prototype antennas (29 GHz / 90 GHz) are simulated and measured. |
| B102 | 2026-03 | Dongha Kim | **[Generating Topological Nondiffracting Beams Using High-Quality-Factor Nonlocal Metasurfaces](https://doi.org/10.1021/acsphotonics.5c02346)** | ACS Photonics | Optical | Higher-order / vortex Bessel | Core | First experimental generation of vortex Bessel beams with high-quality-factor nonlocal metasurfaces; reveals that the sign of the photonic band curvature decides whether the beam stays nondiffracting in front of or behind the metasurface, with an order-of-magnitude longer propagation distance and wavelength-tunable beam diameter and range. |

## Applications & systems (34)

Near-field / thz communications, wireless power transfer, isac, localization and channel measurements, plus free-space optical communications, optical manipulation, imaging and laser machining. Ordered by publication date, oldest first, matching the ID order.

| Code | Published | First author | Title | Venue | Band | Beam type | Relevance | Contribution |
|---|---|---|---|---|---|---|---|---|
| B012 | 1993-03 | T. Wulle | **[Nonlinear optics of Bessel beams](https://doi.org/10.1103/physrevlett.70.1401)** | Phys. Rev. Lett. | Optical | Zeroth-order Bessel | Core | Investigates frequency doubling of zero-order Bessel beams, observing phase-matched second-harmonic generation in a KDP crystal at angles usually unsuited for phase matching and showing that Bessel beams can act as wavelength-tunable light beams. |
| B020 | 2001-10 | J Arlt | **[Optical micromanipulation using a Bessel light beam](https://doi.org/10.1016/s0030-4018(01)01479-1)** | Opt. Commun. | Optical | Zeroth-order Bessel | Core | Demonstrates optical micromanipulation with an axicon-generated Bessel beam, trapping and guiding microparticles—an early landmark of Bessel optical tweezers. |
| B022 | 2002-09 | V. Garcés-Chávez | **[Simultaneous micromanipulation in multiple planes using a self-reconstructing light beam](https://doi.org/10.1038/nature01007)** | Nature | Optical | Zeroth-order Bessel | Core | Exploits the self-reconstruction of a Bessel beam to trap and manipulate microparticles simultaneously in multiple planes, revealing capabilities beyond Gaussian tweezers. |
| B032 | 2010-08 | M. K. Bhuyan | **[High aspect ratio nanochannel machining using single shot femtosecond Bessel beams](https://doi.org/10.1063/1.3479419)** | Appl. Phys. Lett. | Optical | Zeroth-order Bessel | Core | Uses single-shot femtosecond Bessel beams (sub-3 μJ) to machine high-aspect-ratio nanochannels in glass with diameters of 200–800 nm and aspect ratios exceeding 100, demonstrating 230 nm periodic arrays and a through-channel in a 43 μm membrane. |
| B033 | 2010-09 | Florian O. Fahrbach | **[Microscopy with self-reconstructing beams](https://doi.org/10.1038/nphoton.2010.204)** | Nat. Photonics | Optical | Zeroth-order Bessel | Core | Applies self-reconstructing Bessel beams to light-sheet microscopy, exploiting their self-healing and thin-sheet properties for high-contrast imaging deep in biological tissue. |
| B034 | 2011-03 | Thomas A Planchon | **[Rapid three-dimensional isotropic imaging of living cells using Bessel beam plane illumination](https://doi.org/10.1038/nmeth.1586)** | Nat. Methods | Optical | Zeroth-order Bessel | Core | Introduces Bessel-beam plane illumination microscopy, using scanned ultrathin light sheets for rapid three-dimensional isotropic imaging of living cells. |
| B049 | 2016-09 | Jason D. Heebl | **[Wireless Links in the Radiative Near Field via Bessel Beams](https://doi.org/10.1103/physrevapplied.6.034018)** | Phys. Rev. Applied | Microwave | Zeroth-order Bessel | Core | Proposes wireless power transfer in the radiative near field using Bessel beams and analyzes coupled antenna pairs that generate them, laying theoretical and experimental foundations for this transfer mode. |
| B053 | 2017-02 | Shuhui Li | **[Adaptive free-space optical communications through turbulence using self-healing Bessel beams](https://doi.org/10.1038/srep43233)** | Sci. Rep. | Optical | General / other beams | Core | Combines self-healing Bessel beams with adaptive compensation to realize obstruction- and turbulence-tolerant free-space OAM multiplexing, reducing crosstalk among multiple 16-QAM channels and improving BER performance. |
| B065 | 2021 | Srdan Pakovic | **[Bessel–Gauss Beam Launchers for Wireless Power Transfer](https://doi.org/10.1109/ojap.2021.3078234)** | IEEE Open J. Antennas Propag. | Band-agnostic (theory) | General / other beams | Core | Analyzes wireless power transfer between radiating apertures in the radiative near field using a spectral Green's function approach, showing that Bessel–Gauss distributions outperform pure Bessel beams thanks to their limited spectrum and reduced diffraction; a synthesized launcher exceeds 50% efficiency beyond 30λ. |
| B066 | 2021-03 | Faris Alsolamy | **[Cylindrical Vector Beams for Wireless Power Transfer](https://doi.org/10.1109/tap.2020.3026428)** | IEEE Trans. Antennas Propag. | Band-agnostic (theory) | Zeroth-order Bessel | Core | Derives a generalized coupling coefficient between two circular apertures in the Fresnel zone, obtains closed-form couplings for Gaussian, Bessel–Gauss and Laguerre–Gauss beams, and shows that Bessel beams couple more efficiently than Gaussian beams and that a cylindrically apodized Bessel aperture is near-optimal. |
| B069 | 2022-08 | Zehui Lu | **[Tunable Bessel Beam Shaping for Robust Atmospheric Optical Communication](https://doi.org/10.1109/jlt.2022.3172134)** | J. Lightwave Technol. | Optical | Zeroth-order Bessel | Core | Proposes an anti-turbulence free-space optical communication scheme using tunable zero-order Bessel beams that provides 2–3 dB power compensation over Gaussian beams and keeps the link stable under water fog where Gaussian links fail. |
| B070 | 2022-10 | Arjun Singh | **[Bessel Beams for 6G - A Performance Analysis](https://doi.org/10.1109/ieeeconf56349.2022.10052090)** | Asilomar CSSC 2022 | THz / sub-THz | Zeroth-order Bessel | Core | Analyzes the performance of Bessel beams for near-field (sub-)THz communications with large arrays, with numerical results showing advantages over conventional beamforming and motivating Bessel wavefronts as a 6G candidate. |
| B074 | 2023-06 | Arjun Singh | **[Utilization of Bessel Beams in Wideband Sub Terahertz Communication Systems to Mitigate Beamsplit Effects in the Near-field](https://doi.org/10.1109/ICASSP49357.2023.10096275)** | ICASSP 2023 | THz / sub-THz | Zeroth-order Bessel | Core | Indoor measurements above 100 GHz and numerical analysis show that Bessel beams are promising candidates for wideband near-field sub-THz communications, mitigating beam split and relaxing the need for precise near-field beamfocusing. |
| B075 | 2023-08 | Yu Katsuue | **[Demonstration of obstacle-tolerant wireless transmission at 300 GHz using Bessel beam](https://doi.org/10.23919/ursigass57860.2023.10265585)** | URSI GASS 2023 | THz / sub-THz | Zeroth-order Bessel | Core | Reports 300 GHz, 1 Gbps wireless transmission experiments comparing a Bessel beam with a plane wave: behind an obstacle the plane wave is severely distorted whereas the Bessel beam retains its shape and yields better BER. |
| B077 | 2023-09 | Hai Xia Liu | **[Holographic Tensor Metasurface for Simultaneous Wireless Powers and Information Transmissions Using Polarization Diversity](https://doi.org/10.1002/adfm.202307806)** | Adv. Funct. Mater. | Microwave | General nondiffracting beams | Core | Introduces a holographic tensor metasurface and a high-isolation dual-polarized receiving metasurface that shape nondiffractive Bessel beams in two polarizations, enabling simultaneous wireless information and power transfer (SWIPT) with high power-transfer efficiency in obstructed environments. |
| B078 | 2023-10 | Innem V.A.K. Reddy | **[Ultrabroadband terahertz-band communications with self-healing bessel beams](https://doi.org/10.1038/s44172-023-00118-8)** | Commun. Eng. | THz / sub-THz | Zeroth-order Bessel | Core | Compares information-bearing Bessel beams with Gaussian beams with and without blockage, proposes building THz Bessel beams with reconfigurable intelligent surfaces, and introduces metrics quantifying the quality and self-healing of imperfect Bessel beams. |
| B081 | 2024-04 | Santi C. Pavone | **[Near-Field Power Efficiency Maximization of a Bessel-Shaped Beam Through Planar Layered Media](https://doi.org/10.1109/tap.2024.3367411)** | IEEE Trans. Antennas Propag. | Band-agnostic (theory) | Zeroth-order Bessel | Core | Introduces a spectral figure of merit for the Fresnel-region near field that quantifies how much power of a focused Bessel-shaped beam can be delivered through arbitrary planar multilayer media, predicting the axicon angle that maximizes transmission and WPT efficiency. |
| B083 | 2024-06 | Arjun Singh | **[Wavefront Engineering: Realizing Efficient Terahertz Band Communications in 6G and Beyond](https://doi.org/10.1109/mwc.019.2200583)** | IEEE Wireless Commun. | THz / sub-THz | General / other beams | Context | Explains why millimeter-wave techniques cannot be directly transferred to the THz band and surveys wavefront engineering (Bessel beams, wavefront hopping and related schemes) as an enabler for 6G near-field THz communications. |
| B085 | 2024-08 | Duschia Bodet | **[Sub-terahertz near field channel measurements and analysis with beamforming and Bessel beams](https://doi.org/10.1038/s41598-024-70542-z)** | Sci. Rep. | THz / sub-THz | Zeroth-order Bessel | Core | Near-field channel measurements at 100–300 GHz compare conventional beamforming with Bessel beams and show that canonical far-field path-loss models fail in the near field, providing measured evidence for near-field channel modeling. |
| B087 | 2024-12 | Hossein Amininasab | **[Analytical Modeling of Bessel Beam Propagation through Obstacles in 6G sub-THz Systems](https://doi.org/10.1109/GCWkshp64532.2024.11099618)** | IEEE GLOBECOM Wkshps 2024 | THz / sub-THz | Zeroth-order Bessel | Core | An analytical model based on Lorentz–Mie scattering theory characterizes the scattered and total fields of a Bessel beam blocked by a human body, filling the gap of Bessel-beam blockage modeling for 6G sub-THz systems. |
| B089 | 2025-01 | Arjun Singh | **[Near-Field Terahertz Communications for 6G and Beyond: From concepts to realizations](https://doi.org/10.1109/msp.2024.3496395)** | IEEE Signal Process. Mag. | THz / sub-THz | General / other beams | Context | Reviews the progress of near-field THz communications for 6G and beyond from concepts to realizations, emphasizing the massive-near-field regime of high-gain antennas and the role of wavefront engineering such as Bessel beams in physical-layer design. |
| B090 | 2025-03 | Francesca Benassi | **[TE-Polarized Bessel-Beam Launchers for Wireless Power Transfer at Millimeter Waves: Theory, Design, and Experimental Validation](https://doi.org/10.1109/tmtt.2024.3465011)** | IEEE Trans. Microwave Theory Tech. | Millimeter wave | Zeroth-order Bessel | Core | Presents and experimentally validates 30 GHz TE-polarized Bessel-beam launchers: a circular array of four radial slots fed by a meandered microstrip network excites a pure TE leaky mode, and two launchers form a wireless power transfer link with a ~30 mm nondiffractive range. |
| B092 | 2025-05 | Vitaly Petrov | **[Wavefront Hopping for Physical Layer Security in 6G and Beyond Near-Field THz Communications](https://doi.org/10.1109/tcomm.2024.3484937)** | IEEE Trans. Commun. | THz / sub-THz | General / other beams | Core | Proposes wavefront-hopping schemes for physical-layer security in near-field THz communications, exploiting the propagation of Bessel and Airy beams and switching among single-/multi-beam configurations, with a framework evaluating performance–secrecy trade-offs. |
| B093 | 2025-05 | Ruixuan Wang | **[Integrated sensing and communication system based on a photonic integrated broadband multi-beamformer](https://doi.org/10.1364/OE.555053)** | Opt. Express | Microwave | General / other beams | Context | A photonic integrated broadband multi-beamformer with an optically controlled true-time-delay Blass matrix forms five squint-free beams in the Ku band, experimentally enabling simultaneous 1 GHz-bandwidth radar imaging and 2.4 Gbps wireless communication. |
| B094 | 2025-11 | Fan Zhang | **[Near-Field ISAC for THz Wireless Systems](https://doi.org/10.1109/MNET.2025.3598827)** | IEEE Netw. | THz / sub-THz | General / other beams | Context | Reviews near-field ISAC for THz systems: the three key near-field propagation features (spherical waves, beam squint, angle–range coupling), wavenumber-domain near-field sensing and squint-aware ISAC resource allocation, plus open directions. |
| B096 | 2026 | Poorya Mollahosseini | **[When Electromagnetics Meets Optimization: Robust Near-Field Beamforming Under User Location Uncertainty](https://doi.org/10.1109/TWC.2026.3738274)** | IEEE Trans. Wireless Commun. | THz / sub-THz | Zeroth-order Bessel | Core | Robust near-field beamforming under user-location uncertainty via two complementary frameworks: physics-inspired closed-form designs that extend Bessel beams to linear uncertainty regions and curve the focal locus for curved regions, and eigenvalue / Riemannian-gradient optimization, validated by over-the-air measurements at 120 GHz with transmissive metasurfaces. |
| B097 | 2026 | Yajun Zhao | **[RIS-Enabled UAV Communications and Sensing: Opportunities, Challenges, and Key Technologies](https://doi.org/10.1109/TCCN.2026.3657121)** | IEEE Trans. Cogn. Commun. Netw. | Multi-band | General / other beams | Context | Surveys RIS-enabled UAV communications and sensing: dual-layer heterogeneous coverage topology, key RIS design aspects (beam types, antenna tilt, channel estimation, beam tracking) and field trials, emphasizing engineering implementation and standardization. |
| B098 | 2026 | Sota Uchimura | **[Optimization and Characterization of Near-Field Beams With Uniform Linear Arrays](https://doi.org/10.1109/TWC.2025.3627599)** | IEEE Trans. Wireless Commun. | Band-agnostic (theory) | Zeroth-order Bessel | Core | Derives closed-form phase distributions for uniform linear arrays that generate Bessel beams and curving beams, reveals the maximum steering angle and propagation distance and spatial-sampling requirements, and designs obstacle-avoiding curving trajectories via the Lagrangian method. |
| B099 | 2026 | Sota Uchimura | **[Optimal Wavefronts for Maximum Ratio Transmissions Under Path Blockage Effects](https://doi.org/10.1109/TWC.2026.3658566)** | IEEE Trans. Wireless Commun. | Band-agnostic (theory) | General / other beams | Core | A deterministic near-field channel model based on the uniform theory of diffraction (UTD) captures blockage; linear precoders maximizing power density at the target are solved for fully digital and analog arrays, revealing that the optimal wavefront changes with each blockage situation. |
| B100 | 2026 | Sota Uchimura | **[Wavefront Engineering in Array Signal Processing for Terahertz Communications](https://doi.org/10.1109/MWC.2026.3734921)** | IEEE Wireless Commun. | THz / sub-THz | General / other beams | Context | Explains how to bring wavefront engineering into THz array signal processing: reviews beamforming from physics and signal-processing perspectives, optimizes wavefronts under a scattering-aware channel model and shows that spherical-wavefront assumptions alone are insufficient in THz. |
| B101 | 2026-01 | Sai Pavan Deram | **[Compressed Sensing-Driven Near-Field Localization Exploiting Array of Subarrays](https://doi.org/10.48550/ARXIV.2601.21481)** | arXiv | Millimeter wave | General / other beams | Context | A two-stage sparse recovery algorithm (SHARE) first estimates angles unambiguously from subarrays to resolve grating lobes, then performs a localized joint angle–range search over the full sparse aperture, matching or exceeding fully digital 2-D MUSIC at 60.48 GHz. |
| B103 | 2026-05 | Mingxiang Li | **[Beam manipulation for terahertz communications](https://doi.org/10.1038/s44172-026-00676-7)** | Commun. Eng. | THz / sub-THz | General / other beams | Context | Reviews beam manipulation for THz communications, from high-gain far-field beams to near-field beamfocusing (including nondiffracting Bessel beams), discussing the role and challenges of dynamic beam control across 0.1–10 THz. |
| B104 | 2026-06 | Luca del Biondo | **[Efficient Wireless Near-Field Links Between Bessel-Beam Launchers](https://doi.org/10.1109/OJAP.2025.3558890)** | IEEE Open J. Antennas Propag. | Millimeter wave | Zeroth-order Bessel | Core | Systematically analyzes near-field link efficiency between two types of Bessel-beam launchers (compact resonant cavity vs. partially open radial waveguide), showing an optimum distance for identical launchers and a striking efficiency gain when a reduced-size radial waveguide is replaced by a compact cavity. |
| B105 | 2026-07 | Aditya Jolly | **[Bessel Beam Optimization for Near-Field THz Communications under UE Location Uncertainty](https://doi.org/10.48550/arXiv.2607.07069)** | arXiv | THz / sub-THz | Zeroth-order Bessel | Core | Optimizes the cone angle of phase-only Bessel-like near-field beams under UE location uncertainty: closed-form approximations of the spectral-efficiency-optimal configuration for deterministic, Gaussian and uniform location errors match exhaustive search within 0.1% at complexity as low as O(1). |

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

1. **Scope**: public papers in which Bessel / nondiffracting beams are the research subject or a key candidate, drawn from the Zotero collection “Bessel Beam” (with three sub-collections: Nondiffracting Beam Theory, Bessel Beam Generation & Devices, Near-Field & THz Applications) and supplementary entries within the time span; the applications track also covers representative work on free-space optical communications, optical manipulation, imaging and laser machining, and 12 context papers that use Bessel beams as a candidate, baseline or review background are included and marked as such.
2. **Track assignment**: each paper is assigned to exactly one track by its main contribution rather than mechanically following the Zotero sub-collection — e.g. Frozen-Wave theory papers go to nondiffracting theory, link-level analyses of Bessel launchers go to applications, and classic reviews go to theory or applications according to their discipline.
3. **Numbering**: B001–B105 are chronological (ties keep Zotero order); `zotero_key` links each record back to the Zotero item.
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
  title        = {Bessel Beam Index: Nondiffracting Theory, Generation and Applications},
  year         = {2026},
  howpublished = {\url{https://github.com/SJTU-WirelessAI-Lab/Bessel-Beam-Index}},
  note         = {SJTU Wireless AI Lab; data licensed under CC BY 4.0}
}
```

> Suggested attribution: Jianhua Mo, SJTU Wireless AI Lab, *Bessel Beam Index: Nondiffracting Theory, Generation and Applications* (2026), https://github.com/SJTU-WirelessAI-Lab/Bessel-Beam-Index , CC BY 4.0.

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
