# 贝塞尔波束索引 · Bessel Beam Index

> [!IMPORTANT]
> 🌐 **在线浏览**
> **[sjtu-wirelessai-lab.github.io/Bessel-Beam-Index](https://sjtu-wirelessai-lab.github.io/Bessel-Beam-Index/)**
> 可搜索、可筛选、可排序，含三条路线的对比矩阵与分布统计，右上角可切换中文 / English；下文 Markdown 表格为静态版本。

**中文** ｜ [English](README.en.md)

面向**贝塞尔波束（Bessel beam）与无衍射波束**研究的结构化索引：系统汇编 1987 年 Durnin 给出无衍射光束严格解以来公开发表的 **48 篇**文献，按**无衍射理论、产生与器件、近场与太赫兹应用**三条路线组织，统一给出**发表年份、出处、工作频段、光束类型、产生手段、关键特性、应用方向、核心贡献与关键量化结果**，并附论文链接（DOI / arXiv）与第一作者单位。

> 📦 **结构化数据**：[data/beams.json](data/beams.json)（全量字段，可直接解析）
> ⚖️ **许可**：数据与文档 [CC BY 4.0](LICENSE)，站点代码 [MIT](LICENSE-CODE) —— 转载或再分发请保留署名

当前索引 **48** 篇文献、时间跨度 **1987-04 – 2026-07-09**（40 年），覆盖 **33** 家第一作者单位、**15** 个国家/地区。按轨道分：无衍射理论 **12** 篇、产生与器件 **21** 篇、近场与太赫兹应用 **15** 篇；按关联度分：核心文献 **39** 篇、关联文献 **9** 篇。

**时间与研究重心**：2020 年及以后发表 **28** 篇（58%），其中近场与太赫兹应用 **15** 篇；早期文献（1987–1999）全部属于无衍射理论。**频段**：太赫兹/亚太赫兹 15 篇、毫米波 8 篇，合计占 48%；光学 13 篇。**实现手段**（多标签）：超表面 9 篇、透镜/相位变换面 9 篇、漏波结构 5 篇、天线阵列 5 篇、轴锥/超轴锥 4 篇。

---

## 目录

- [概览](#概览)
- [分布](#分布)
- [无衍射理论（12）](#无衍射理论12)
- [产生与器件（21）](#产生与器件21)
- [近场与太赫兹应用（15）](#近场与太赫兹应用15)
- [术语与缩写](#术语与缩写)
- [收录说明](#收录说明)
- [数据与复现](#数据与复现)
- [引用](#引用)
- [许可](#许可)

---

## 概览

| 轨道 | 条目数 | 占比 | 时间跨度 | 主要内容 |
|---|---|---|---|---|
| 无衍射理论 | 12 | 25% | 1987–2024 | 无衍射光束的严格解、自愈机制、时空无衍射波包与综述 |
| 产生与器件 | 21 | 44% | 1999–2026 | 轴锥、超表面、漏波结构、天线阵列、透镜 / 相位变换面等发射器与器件 |
| 近场与太赫兹应用 | 15 | 31% | 2023–2026 | 近场 / 太赫兹通信、无线传能、通感一体化、定位与信道测量 |
| **合计** | **48** | **100%** | **1987–2026** | 编号 B001–B048 按发表时间从旧到新连续编排 |

### 分布

单值维度按条目计数；多值维度（手段 / 特性 / 应用）按标签出现次数计数，同一条目可计入多个取值。

**研究轨道**

| 轨道 | 条目数 | 占比 |
|---|---|---|
| 无衍射理论 | 12 | 25% |
| 产生与器件 | 21 | 44% |
| 近场与太赫兹应用 | 15 | 31% |

**年代**

| 年代 | 条目数 | 占比 |
|---|---|---|
| 1980s | 3 | 6% |
| 1990s | 3 | 6% |
| 2010s | 14 | 29% |
| 2020s | 28 | 58% |

**频段**

| 频段 | 条目数 | 占比 |
|---|---|---|
| 太赫兹 / 亚太赫兹 | 15 | 31% |
| 光学 | 13 | 27% |
| 毫米波 | 8 | 17% |
| 微波 | 6 | 12% |
| 多频段 / 跨频段 | 3 | 6% |
| 不限频段（理论） | 3 | 6% |

**光束类型**

| 光束类型 | 条目数 | 占比 |
|---|---|---|
| 零阶贝塞尔 | 25 | 52% |
| 准贝塞尔 / 准无衍射 | 8 | 17% |
| 高阶 / 涡旋贝塞尔 | 1 | 2% |
| 冻结波 / 时空无衍射 | 3 | 6% |
| 广义无衍射光束 | 1 | 2% |
| 近场聚焦 / 多焦点 | 1 | 2% |
| 通用 / 其他波束 | 9 | 19% |

**产生 / 研究手段**（多标签）

| 手段 | 条目数 | 占比 |
|---|---|---|
| 解析理论 / 建模 | 32 | 31% |
| 实验 / 测量 | 24 | 24% |
| 波束综合 / 优化 | 14 | 14% |
| 透镜 / 相位变换面 | 9 | 9% |
| 超表面 / 超材料 | 9 | 9% |
| 天线阵列 | 5 | 5% |
| 漏波结构 / 径向波导 | 5 | 5% |
| 轴锥 / 超轴锥 | 4 | 4% |

**关键特性**（多标签）

| 特性 | 条目数 | 占比 |
|---|---|---|
| 无衍射 / 大景深 | 39 | 47% |
| 波束扫描 / 偏轴控制 | 10 | 12% |
| 自愈 / 抗遮挡 | 8 | 10% |
| 宽带 / 超宽带 | 7 | 8% |
| 高阶 / 涡旋 / OAM | 4 | 5% |
| 多波束 / 多目标 | 4 | 5% |
| 纵向赋形 / 冻结波 | 3 | 4% |
| 低成本 / 易加工 | 2 | 2% |
| 极化可控 / 双极化 | 2 | 2% |
| 频率 / 波长可调 | 2 | 2% |
| 轴向强度均匀 | 2 | 2% |

**应用方向**（多标签）

| 应用 | 条目数 | 占比 |
|---|---|---|
| 无线通信 | 18 | 20% |
| 波束器件 | 17 | 19% |
| 近场链路 / 聚焦 | 15 | 17% |
| 基础理论 | 11 | 12% |
| 光操控 / 非线性光学 | 7 | 8% |
| 无线传能 (WPT) | 6 | 7% |
| 感知 / 通感一体化 | 5 | 6% |
| 成像 / 检测 | 4 | 4% |
| 信道建模 / 测量 | 3 | 3% |
| 可重构智能表面 (RIS) | 2 | 2% |
| 近场定位 | 1 | 1% |

**文献类型**

| 文献类型 | 条目数 | 占比 |
|---|---|---|
| 期刊论文 | 31 | 65% |
| 综述与教程 | 8 | 17% |
| 会议论文 | 5 | 10% |
| 预印本 | 4 | 8% |

**第一作者单位（≥2 篇）**

| 单位 | 条目数 |
|---|---|
| 西安电子科技大学 | 4 |
| 罗切斯特大学 | 3 |
| 电子科技大学 | 3 |
| 电气通信大学 | 3 |
| 坎皮纳斯州立大学 | 2 |
| 马克斯·普朗克光科学研究所 | 2 |
| 东南大学 | 2 |
| 罗马第一大学 | 2 |
| 香港城市大学 | 2 |
| 纽约州立大学理工学院 | 2 |

**国家 / 地区**

| 国家 / 地区 | 条目数 | 占比 |
|---|---|---|
| 中国 | 15 | 31% |
| 美国 | 13 | 27% |
| 日本 | 4 | 8% |
| 巴西 | 2 | 4% |
| 德国 | 2 | 4% |
| 意大利 | 2 | 4% |
| 中国香港 | 2 | 4% |
| 捷克 | 1 | 2% |
| 英国 | 1 | 2% |
| 加拿大 | 1 | 2% |
| 澳大利亚 | 1 | 2% |
| 斯洛文尼亚 | 1 | 2% |
| 芬兰 | 1 | 2% |
| 西班牙 | 1 | 2% |
| 瑞典 | 1 | 2% |

---

## 无衍射理论（12）

无衍射光束的严格解、自愈机制、时空无衍射波包与综述。按发表时间从旧到新排列，与编号顺序一致。

| 编号 | 发布时间 | 第一作者 | 题名 | 出处 | 频段 | 光束类型 | 关联度 | 核心贡献 |
|---|---|---|---|---|---|---|---|---|
| B001 | 1987-04 | J. Durnin | **[Exact solutions for nondiffracting beams I The scalar theory](https://doi.org/10.1364/JOSAA.4.000651)** | J. Opt. Soc. Am. A | 光学 | 广义无衍射光束 | 核心 | 首次给出标量波动方程的无衍射光束严格解：横向强度分布在自由空间传播中保持不变，光斑可窄至数个波长而景深趋于无穷，并证明有限孔径近似仍能保持极大景深。 |
| B002 | 1987-04 | J. Durnin | **[Diffraction-free beams](https://doi.org/10.1103/PhysRevLett.58.1499)** | Phys. Rev. Lett. | 光学 | 零阶贝塞尔 | 核心 | 首次实验验证无衍射（贝塞尔）光束：由环形孔径产生的光束在传播过程中横向光斑几乎不变，直至能量逐渐耗尽，证实了 Durnin 的理论预测。 |
| B003 | 1988-02 | J. Durnin | **[Comparison of Bessel and Gaussian beams](https://doi.org/10.1364/OL.13.000079)** | Opt. Lett. | 光学 | 零阶贝塞尔 | 核心 | 在相同初始总功率与相同半高全宽条件下，系统比较贝塞尔光束与高斯光束的发散特性与功率传输效率，量化了贝塞尔光束“以能量换景深”的代价。 |
| B004 | 1991-12 | Michael R. LaPointe | **[Review of nondiffracting Bessel beams](https://doi.org/10.1117/12.48657)** | Proc. SPIE | 光学 | 零阶贝塞尔 | 核心 | 综述无衍射贝塞尔光束的理论与早期实验，并用简单光学公式重新解读已有实验：所观察到的长传播距离源于产生系统本身，而非光束的无衍射性，因此当时尚未得到严格实验验证。 |
| B005 | 1998-06 | Z. Bouchal | **[Self-reconstruction of a distorted nondiffracting beam](https://doi.org/10.1016/S0030-4018(98)00085-6)** | Opt. Commun. | 光学 | 零阶贝塞尔 | 核心 | 理论与实验研究畸变无衍射（贝塞尔）光束的自由空间自重建：光束被障碍物局部遮挡后，在有限传播距离内恢复原有横向强度分布。 |
| B009 | 2014-08 | E. Recami | **[Non-Diffracting Waves: A new introduction](https://doi.org/10.48550/arXiv.1408.6503)** | arXiv | 不限频段（理论） | 冻结波 / 时空无衍射 | 核心 | 系统介绍无衍射波（Non-Diffracting Waves）理论：从贝塞尔光束、X 波到冻结波（Frozen Waves），讨论有限能量截断、前向传播条件、相对论解释及光镊应用。 |
| B010 | 2014-12 | A. Aiello | **[Wave-optics description of self-healing mechanism in bessel beams](https://doi.org/10.1364/OL.39.006819)** | Opt. Lett. | 光学 | 零阶贝塞尔 | 核心 | 用波动光学严格描述贝塞尔光束的自愈机制，导出自愈所需最小传播距离的解析表达式，为“遮挡后重建”提供定量理论依据。 |
| B011 | 2015-01 | Andrea Aiello | **[Self-healing of Gaussian and Bessel beams: a critical comparison](https://doi.org/10.48550/arXiv.1501.05722)** | arXiv | 光学 | 零阶贝塞尔 | 核心 | 批判性比较高斯光束与贝塞尔光束的自愈：任何光束都在一定程度上能自重建（Arago 斑即一例），给出适用于任意光束的最小重建距离新公式，并提出量化自愈能力的判据函数。 |
| B016 | 2017-11 | H. Esat Kondakci | **[Diffraction-free space–time light sheets](https://doi.org/10.1038/s41566-017-0028-9)** | Nat. Photonics | 光学 | 冻结波 / 时空无衍射 | 核心 | 提出并实验实现“时空光片”（space–time light sheets）：在脉冲时空域构造的无衍射波包，把无衍射光束从单色连续波推广到超宽带脉冲情形。 |
| B017 | 2018-05 | Daniel Headland | **[Tutorial: Terahertz beamforming, from concepts to realizations](https://doi.org/10.1063/1.5011063)** | APL Photonics | 太赫兹 / 亚太赫兹 | 通用 / 其他波束 | 关联 | 太赫兹波束赋形教程：统一阵列天线理论（微波）与衍射光学（光子）两套波前调控原理，回顾几何光学、相控阵、漏波天线、反射阵与透射阵等实现并比较其适用性。 |
| B029 | 2024-02 | Michel Zamboni-Rached | **[Shaping High-Order Diffraction-Free Beams Through Continuous Superposition of Bessel Beams](https://arxiv.org/abs/2402.02828)** | arXiv | 光学 | 冻结波 / 时空无衍射 | 核心 | 通过贝塞尔光束的连续叠加构造带拓扑荷的高阶冻结波（Frozen Waves），给出任意预设纵向强度图样与高阶拓扑荷的精确解析解，面向光学微操纵、粒子捕获与原子导引。 |
| B031 | 2024-06 | A Srinivasa Rao | **[A conceptual review on Bessel beams](https://doi.org/10.1088/1402-4896/ad4921)** | Phys. Scr. | 光学 | 零阶贝塞尔 | 核心 | 系统综述贝塞尔光束提出 36 年来的发展：基本概念与理论起源、各类实验产生方法、不同结构模式（含高阶/涡旋）以及应用优势与挑战。 |

## 产生与器件（21）

轴锥、超表面、漏波结构、天线阵列、透镜 / 相位变换面等发射器与器件。按发表时间从旧到新排列，与编号顺序一致。

| 编号 | 发布时间 | 第一作者 | 题名 | 出处 | 频段 | 光束类型 | 关联度 | 核心贡献 |
|---|---|---|---|---|---|---|---|---|
| B006 | 1999-11 | S Monk | **[The generation of Bessel beams at millimetre-wave frequencies by use of an axicon](https://doi.org/10.1016/S0030-4018(99)00463-0)** | Opt. Commun. | 毫米波 | 零阶贝塞尔 | 核心 | 首次将轴锥引入毫米波段：在 90 GHz 用轴锥产生中心主瓣直径约 4 mm 的贝塞尔光束，无衍射传播距离超过 60 mm。 |
| B007 | 2012-08 | Mauro Ettorre | **[Generation of Propagating Bessel Beams Using Leaky-Wave Modes](https://doi.org/10.1109/TAP.2012.2201088)** | IEEE Trans. Antennas Propag. | 多频段 / 跨频段 | 零阶贝塞尔 | 核心 | 提出基于径向漏波波导的贝塞尔光束产生器：容性覆层加接地板支持方位角不变的漏波模，其法向电场为零阶贝塞尔函数分布，并给出任意零阶贝塞尔光束的综合设计规则与同轴馈电方案。 |
| B008 | 2013-04 | Pierre Lemaitre-Auger | **[Generation of Bessel Beams by Two-Dimensional Antenna Arrays Using Sub-Sampled Distributions](https://doi.org/10.1109/TAP.2012.2232263)** | IEEE Trans. Antennas Propag. | 多频段 / 跨频段 | 准贝塞尔 / 准无衍射 | 核心 | 提出用二维平面天线阵列产生准贝塞尔光束：以约 4λ 间距的子采样激励分布配合最小均方误差解析综合，在约 300λ 传播距离内维持低幅度起伏的准直聚焦波束。 |
| B012 | 2015-06 | Mei Qing Qi | **[A Broadband Bessel Beam Launcher Using Metamaterial Lens](https://doi.org/10.1038/srep11732)** | Sci. Rep. | 微波 | 准贝塞尔 / 准无衍射 | 核心 | 设计梯度折射率（GRIN）超材料透镜，把波导天线的球面波转换为锥面波，在 12–18 GHz 宽带内产生可维持 1 m 以上的准贝塞尔光束，仿真与实验一致。 |
| B013 | 2016-10 | Shuo Liu | **[Anomalous Refraction and Nondiffractive Bessel-Beam Generation of Terahertz Waves through Transmission-Type Coding Metasurfaces](https://doi.org/10.1021/acsphotonics.6b00515)** | ACS Photonics | 太赫兹 / 亚太赫兹 | 零阶贝塞尔 | 核心 | 提出透射型编码超表面，在太赫兹波段同时实现异常折射与无衍射贝塞尔光束产生，给出相位编码设计、仿真与实验验证。 |
| B014 | 2016-12 | Yi Cheng Zhong | **[Ka-Band Wideband Large Depth-of-Field Beam Generation Through a Phase Shifting Surface Antenna](https://doi.org/10.1109/TAP.2016.2618849)** | IEEE Trans. Antennas Propag. | 毫米波 | 准贝塞尔 / 准无衍射 | 核心 | 提出宽带相位变换面（PSS）天线：以最小均方误差综合孔径相位，在 26.5–30.5 GHz 的 Ka 波段产生景深固定、宽带稳定的大景深准无衍射波束。 |
| B015 | 2017-10 | Yi Chen Zhong | **[Wideband Quasi-Nondiffraction Beam With Accurately Controllable Propagating Angle and Depth-of-Field](https://doi.org/10.1109/TAP.2017.2736536)** | IEEE Trans. Antennas Propag. | 毫米波 | 准贝塞尔 / 准无衍射 | 核心 | 提出偏轴准无衍射波束的相位变换面天线：将偏轴聚焦天线与零阶贝塞尔天线设计方法结合，在 27–31 GHz 内精确且独立地控制传播角与景深。 |
| B018 | 2018-06 | Davide Comite | **[Radially Periodic Leaky-Wave Antenna for Bessel Beam Generation Over a Wide-Frequency Range](https://doi.org/10.1109/TAP.2018.2823862)** | IEEE Trans. Antennas Propag. | 微波 | 零阶贝塞尔 | 核心 | 提出径向周期二维漏波天线（接地介质板上的环形金属条栅），支持快后向空间谐波的柱面漏波，在 15–21 GHz 宽频带内产生零阶贝塞尔光束并给出实测验证。 |
| B019 | 2018-10 | Peng-Yu Feng | **[Generation of Bessel Beams at Millimeter-Wave Band Using 3-D Printed Axicon Lenses](https://ieeexplore.ieee.org/document/8627640)** | ISAP 2018 | 毫米波 | 零阶贝塞尔 | 核心 | 设计 3D 打印离散介质轴锥透镜（半径 6.56λ0），由 V 波段角锥喇叭馈电，在 60 GHz 产生幅度起伏小于 3 dB、传播超过 30λ0 的贝塞尔光束。 |
| B020 | 2019-08 | Pei Zhang | **[Design, Measurement and Analysis of Near-Field Focusing Reflective Metasurface for Dual-Polarization and Multi-Focus Wireless Power Transfer](https://doi.org/10.1109/ACCESS.2019.2934135)** | IEEE Access | 微波 | 近场聚焦 / 多焦点 | 关联 | 设计 X 波段双极化、多焦点近场聚焦反射超表面，实现单馈单焦点、单馈双焦点与双极化单焦点三种工作模式，实测最大聚焦效率 71.6% / 68.3% / 65.9%，面向多目标无线传能。 |
| B021 | 2020-02 | Hua Long | **[Generation of second harmonic Bessel beams through hybrid meta-axicons](https://doi.org/10.1364/OE.384699)** | Opt. Express | 光学 | 零阶贝塞尔 | 核心 | 提出基于 Au/WS2 混合纳米结构的非线性超轴锥：在 810 nm 飞秒激光激发下产生零阶与一阶二次谐波贝塞尔光束，并分析倍频效率、无衍射距离与半高全宽。 |
| B022 | 2020-08 | Geng-Bo Wu | **[A 2-D Beam-Scanning Bessel Launcher for Terahertz Applications](https://doi.org/10.1109/TAP.2020.2988936)** | IEEE Trans. Antennas Propag. | 太赫兹 / 亚太赫兹 | 准贝塞尔 / 准无衍射 | 核心 | 提出基于两片可面内旋转的离散介质透镜（DDL）的 300 GHz 贝塞尔光束发射器：两透镜同向/反向旋转分别实现方位与俯仰扫描，视场角达 86.2°，3D 打印制造。 |
| B023 | 2022-07 | Arjun Singh | **[Wavefront Engineering at Terahertz Frequencies Through Intelligent Reflecting Surfaces](https://doi.org/10.1109/SPAWC51304.2022.9833975)** | IEEE SPAWC 2022 | 太赫兹 / 亚太赫兹 | 通用 / 其他波束 | 关联 | 推导太赫兹 IRS 的性能准则、设计约束与可能的工作模式，指出器件受限时需在近场定义波前码本，并数值比较贝塞尔光束波前与常规波束赋形在 (sub-)THz 通信中的表现。 |
| B024 | 2022-10 | Hao Xue | **[Multitarget Wireless Power Transfer System Using Metasurface for Quasi-Bessel Beams With Large Half Power Beam Length](https://doi.org/10.1109/TMTT.2022.3197619)** | IEEE Trans. Microw. Theory Techn. | 微波 | 准贝塞尔 / 准无衍射 | 核心 | 提出透射超表面多目标无线传能系统：通过特殊相位设计在准贝塞尔光束无衍射区形成均匀能量分布，半功率波束长度提升约 10%，五个目标获得近乎相等的传能效率。 |
| B025 | 2023-02 | Edoardo Negri | **[Leaky-Wave Analysis of TM-, TE-, and Hybrid-Polarized Aperture-Fed Bessel-Beam Launchers for Wireless-Power-Transfer Links](https://doi.org/10.1109/TAP.2022.3231086)** | IEEE Trans. Antennas Propag. | 微波 | 零阶贝塞尔 | 核心 | 分析水平磁偶极子同时激励 TM/TE 漏波模的 Fabry–Perot 谐振腔型贝塞尔光束发射器，建立混合极化漏波解析框架，并比较 TM、TE 与混合极化发射器在近场无线传能链路中的效率。 |
| B027 | 2023-08 | Chenfeng Yang | **[Terahertz Bessel Beam Scanning Enabled by Dispersion-Engineered Metasurface](https://doi.org/10.1109/TMTT.2023.3234610)** | IEEE Trans. Microw. Theory Techn. | 太赫兹 / 亚太赫兹 | 零阶贝塞尔 | 核心 | 提出色散工程反射超表面：以 79×79 亚波长单元拟合多个频点的偏轴贝塞尔相位分布，在 0.8–1.1 THz 通过改变频率实现离轴贝塞尔光束方向从 6.4° 到 15.2° 的扫描。 |
| B030 | 2024-06 | Aleš Simončič | **[Near-field Beam Steering with Planar Antenna Array](https://doi.org/10.1109/BalkanCom61808.2024.10557212)** | BalkanCom 2024 | 太赫兹 / 亚太赫兹 | 零阶贝塞尔 | 核心 | 提出基于相位波前函数旋转的平面天线阵近场波束扫描方法，可在任意方位/俯仰角保持波束形状；比较 100 GHz 下高斯与贝塞尔波束扫描，指出贝塞尔转向伴随不可忽略的交叉极化失配。 |
| B033 | 2024-09 | Zhongsheng Zhai | **[High uniformity Bessel beams with angle-controllable steering](https://doi.org/10.1364/OE.531401)** | Opt. Express | 光学 | 零阶贝塞尔 | 核心 | 将菲涅尔波带片（FZP）与经遗传算法/非线性优化设计的变迹相位轴锥结合，实现轴向强度高度均匀、出射角可连续控制的贝塞尔光束：均匀度 94.66%，角度范围 4.07°，分辨率 0.0008°。 |
| B035 | 2024-12 | Zhaoqiang Gao | **[Quasi-Nondiffractive Multibeam Antennas Based on Phase Shift Surfaces](https://doi.org/10.1109/TAP.2024.3484170)** | IEEE Trans. Antennas Propag. | 毫米波 | 准贝塞尔 / 准无衍射 | 核心 | 将远场多波束相位综合引入近场，提出基于相位变换面的准无衍射多波束天线：可独立控制各波束扫描角、景深与电场幅度比，波束外环重叠也不影响无衍射特性（4 款天线仿真与实测）。 |
| B038 | 2025-11 | Zhaoqiang Gao | **[Generation of Quasi-Nondiffractive Beams With Steerable Nondiffracting Regions and Scanning Angles](https://doi.org/10.1109/TAP.2025.3589730)** | IEEE Trans. Antennas Propag. | 毫米波 | 准贝塞尔 / 准无衍射 | 核心 | 首次使准无衍射波束的无衍射区起点可离开天线口径进行调控，并实现无衍射区与扫描角的独立控制；五款天线样机（29 GHz / 90 GHz）的仿真与实测结果一致。 |
| B045 | 2026-03 | Dongha Kim | **[Generating Topological Nondiffracting Beams Using High-Quality-Factor Nonlocal Metasurfaces](https://doi.org/10.1021/acsphotonics.5c02346)** | ACS Photonics | 光学 | 高阶 / 涡旋贝塞尔 | 核心 | 首次用高品质因子非局域超表面实验产生涡旋贝塞尔光束，并揭示无衍射光束与光子能带曲率的联系：能带曲率符号决定光束在超表面前方还是后方保持无衍射，且传播距离较传统方案提升一个数量级、束径与传播距离可随波长调谐。 |

## 近场与太赫兹应用（15）

近场 / 太赫兹通信、无线传能、通感一体化、定位与信道测量。按发表时间从旧到新排列，与编号顺序一致。

| 编号 | 发布时间 | 第一作者 | 题名 | 出处 | 频段 | 光束类型 | 关联度 | 核心贡献 |
|---|---|---|---|---|---|---|---|---|
| B026 | 2023-06 | Arjun Singh | **[Utilization of Bessel Beams in Wideband Sub Terahertz Communication Systems to Mitigate Beamsplit Effects in the Near-field](https://doi.org/10.1109/ICASSP49357.2023.10096275)** | ICASSP 2023 | 太赫兹 / 亚太赫兹 | 零阶贝塞尔 | 核心 | 结合室内 >100 GHz 传输测量与数值分析，论证贝塞尔光束可作为近场宽带亚太赫兹通信的候选波束：其近场传播特性类似远场波束赋形，可缓解宽带波束分裂并降低对精确波束聚焦的依赖。 |
| B028 | 2023-10 | Innem V.A.K. Reddy | **[Ultrabroadband terahertz-band communications with self-healing bessel beams](https://doi.org/10.1038/s44172-023-00118-8)** | Commun. Eng. | 太赫兹 / 亚太赫兹 | 零阶贝塞尔 | 核心 | 比较携带信息的贝塞尔光束与高斯光束在有无遮挡时的传输性能，提出用可重构智能表面构造太赫兹贝塞尔光束，并给出量化非理想贝塞尔光束质量与自愈能力的指标。 |
| B032 | 2024-08 | Duschia Bodet | **[Sub-terahertz near field channel measurements and analysis with beamforming and Bessel beams](https://doi.org/10.1038/s41598-024-70542-z)** | Sci. Rep. | 太赫兹 / 亚太赫兹 | 零阶贝塞尔 | 核心 | 在 100–300 GHz 开展近场信道测量，对比常规波束赋形与贝塞尔光束的近场传播特性，指出经典远场路径损耗模型在近场失效，并为近场信道建模提供实测依据。 |
| B034 | 2024-12 | Hossein Amininasab | **[Analytical Modeling of Bessel Beam Propagation through Obstacles in 6G sub-THz Systems](https://doi.org/10.1109/GCWkshp64532.2024.11099618)** | IEEE GLOBECOM Wkshps 2024 | 太赫兹 / 亚太赫兹 | 零阶贝塞尔 | 核心 | 基于 Lorentz–Mie 散射理论建立贝塞尔光束经人体遮挡后的散射场与总电场解析模型，填补 6G sub-THz 系统人体遮挡场景下贝塞尔光束传播建模的空白。 |
| B036 | 2025-05 | Ruixuan Wang | **[Integrated sensing and communication system based on a photonic integrated broadband multi-beamformer](https://doi.org/10.1364/OE.555053)** | Opt. Express | 微波 | 通用 / 其他波束 | 关联 | 提出基于光子集成宽带多波束形成器（光控真时延 Blass 矩阵）的通感一体化系统，在 Ku 波段同时合成五个无斜视波束，实验实现 1 GHz 带宽微波成像与 2.4 Gbps 无线通信。 |
| B037 | 2025-11 | Fan Zhang | **[Near-Field ISAC for THz Wireless Systems](https://doi.org/10.1109/MNET.2025.3598827)** | IEEE Netw. | 太赫兹 / 亚太赫兹 | 通用 / 其他波束 | 关联 | 综述太赫兹近场通感一体化：剖析近场传播三大特征（球面波、波束斜视、角度-距离耦合），回顾基于波数域的近场感知与利用波束斜视的 ISAC 资源分配框架，并展望开放方向。 |
| B039 | 2026 | Poorya Mollahosseini | **[When Electromagnetics Meets Optimization: Robust Near-Field Beamforming Under User Location Uncertainty](https://doi.org/10.1109/TWC.2026.3738274)** | IEEE Trans. Wireless Commun. | 太赫兹 / 亚太赫兹 | 零阶贝塞尔 | 核心 | 面向用户位置不确定性提出两类近场鲁棒波束设计：物理启发的闭式设计（将贝塞尔波束扩展到与线状不确定性区域对齐，并设计焦曲线贴合弯曲不确定性区域的波束）与基于特征值/黎曼梯度上升的优化框架，并在 120 GHz 透射超表面平台实测验证。 |
| B040 | 2026 | Yajun Zhao | **[RIS-Enabled UAV Communications and Sensing: Opportunities, Challenges, and Key Technologies](https://doi.org/10.1109/TCCN.2026.3657121)** | IEEE Trans. Cogn. Commun. Netw. | 多频段 / 跨频段 | 通用 / 其他波束 | 关联 | 综述面向无人机通信与感知的 RIS 使能网络：分析双层异构覆盖拓扑、RIS 关键设计（波束类型、天线倾角、信道估计、波束跟踪）及外场实测，强调工程实现与标准化。 |
| B041 | 2026 | Sota Uchimura | **[Optimization and Characterization of Near-Field Beams With Uniform Linear Arrays](https://doi.org/10.1109/TWC.2025.3627599)** | IEEE Trans. Wireless Commun. | 不限频段（理论） | 零阶贝塞尔 | 核心 | 推导均匀线阵（ULA）产生贝塞尔波束与弯曲波束的闭式相位分布，揭示最大扫描角与传播距离及空间采样定理约束；并用拉格朗日方法设计绕过障碍物的弯曲波束轨迹，系统比较多类近场波束的统计特性。 |
| B042 | 2026 | Sota Uchimura | **[Optimal Wavefronts for Maximum Ratio Transmissions Under Path Blockage Effects](https://doi.org/10.1109/TWC.2026.3658566)** | IEEE Trans. Wireless Commun. | 不限频段（理论） | 通用 / 其他波束 | 核心 | 基于一致性绕射理论（UTD）建立含障碍物的确定性近场信道模型，求解全数字与模拟阵列下最大化目标点功率密度的线性预编码，揭示最优波前随遮挡情形而变化、以及传统无遮挡模型不足以优化受遮挡近场系统。 |
| B043 | 2026 | Sota Uchimura | **[Wavefront Engineering in Array Signal Processing for Terahertz Communications](https://doi.org/10.1109/MWC.2026.3734921)** | IEEE Wireless Commun. | 太赫兹 / 亚太赫兹 | 通用 / 其他波束 | 关联 | 阐述如何将波前工程引入太赫兹阵列信号处理：回顾波束赋形物理与信号处理视角，在含周围散射体的信道下优化波前并比较波前工程与纯优化波束成形器，指出仅靠球面波假设在 THz 频段并不充分。 |
| B044 | 2026-01 | Sai Pavan Deram | **[Compressed Sensing-Driven Near-Field Localization Exploiting Array of Subarrays](https://doi.org/10.48550/ARXIV.2601.21481)** | arXiv | 毫米波 | 通用 / 其他波束 | 关联 | 提出两阶段稀疏恢复算法 SHARE：先用子阵做无模糊粗角度估计消除栅瓣模糊，再用完整稀疏孔径做局部联合角度-距离搜索，在 60.48 GHz 下达到甚至超过全数字 2D-MUSIC 的近场定位精度。 |
| B046 | 2026-05 | Mingxiang Li | **[Beam manipulation for terahertz communications](https://doi.org/10.1038/s44172-026-00676-7)** | Commun. Eng. | 太赫兹 / 亚太赫兹 | 通用 / 其他波束 | 关联 | 综述太赫兹通信中的波束操控：从高增益定向波束到近场波束聚焦（含贝塞尔等无衍射波束），讨论动态波束操控在 0.1–10 THz 通信中的关键作用、实现路径与挑战。 |
| B047 | 2026-06 | Luca del Biondo | **[Efficient Wireless Near-Field Links Between Bessel-Beam Launchers](https://doi.org/10.1109/OJAP.2025.3558890)** | IEEE Open J. Antennas Propag. | 毫米波 | 零阶贝塞尔 | 核心 | 系统分析两类贝塞尔光束发射器（紧凑谐振腔与部分开放径向波导）之间的毫米波近场链路效率：同类发射器存在最优距离；当缩小一侧器件尺寸时，用紧凑谐振腔替代开放径向波导可在特定工作点显著提升链路效率。 |
| B048 | 2026-07 | Aditya Jolly | **[Bessel Beam Optimization for Near-Field THz Communications under UE Location Uncertainty](https://doi.org/10.48550/arXiv.2607.07069)** | arXiv | 太赫兹 / 亚太赫兹 | 零阶贝塞尔 | 核心 | 研究 UE 位置不确定条件下仅相位贝塞尔类近场波束的“锥角”优化：以频谱效率最大化为目标，对确定性位置、高斯误差与均匀误差分别给出低复杂度闭式近似，与穷举搜索差距 <0.1%，复杂度可降至 O(1)。 |

---

## 术语与缩写

| 缩写 / 术语 | 英文全称与中文释义 |
|---|---|
| BB | Bessel Beam（贝塞尔光束） |
| NDW | Non-Diffracting Wave（无衍射波 / 非衍射波） |
| DOF | Depth of Field（景深） |
| HPBL | Half-Power Beam Length（半功率波束长度） |
| FoV | Field of View（视场角） |
| FWHM | Full Width at Half Maximum（半高全宽） |
| OAM | Orbital Angular Momentum（轨道角动量） |
| PSS | Phase-Shifting Surface（相位变换面） |
| LWA | Leaky-Wave Antenna（漏波天线） |
| CLW | Cylindrical Leaky Wave（柱面漏波） |
| DDL | Discrete Dielectric Lens（离散介质透镜） |
| FZP | Fresnel Zone Plate（菲涅尔波带片） |
| GRIN | Gradient-Index（梯度折射率） |
| RIS / IRS | Reconfigurable / Intelligent Reflecting Surface（可重构 / 智能反射面） |
| THz / sub-THz | Terahertz / sub-terahertz（太赫兹 / 亚太赫兹） |
| ULA | Uniform Linear Array（均匀线阵） |
| XL-MIMO | Extremely Large-scale MIMO（超大规模 MIMO） |
| ISAC | Integrated Sensing and Communication（通感一体化） |
| WPT | Wireless Power Transfer（无线能量传输） |
| MRT | Maximum Ratio Transmission（最大比传输） |
| UTD | Uniform Theory of Diffraction（一致性绕射理论） |
| SHG | Second Harmonic Generation（二次谐波产生） |
| UE | User Equipment（用户设备） |
| CSI | Channel State Information（信道状态信息） |
| SNR | Signal-to-Noise Ratio（信噪比） |
| Mie | Lorenz–Mie scattering theory（洛伦兹–米散射理论） |
| Frozen Wave | 冻结波：沿纵向按预设函数赋形的贝塞尔叠加波 |
| Meta-axicon | 超轴锥：以超表面实现的轴锥相位元件 |
| Space–time light sheet | 时空光片：在横向一维与时间维保持局域的无衍射脉冲波包 |

---

## 收录说明

1. **收录范围**：以贝塞尔波束 / 无衍射波束为研究对象或关键候选方案的公开文献，来源为 Zotero 分类「Bessel Beam」（含三个子分类：Nondiffracting Beam Theory、Bessel Beam Generation & Devices、Near-Field & THz Applications）及其时间跨度内的补充条目；另收入少量把贝塞尔光束作为候选方案、对比基线或综述背景的**关联文献**（9 篇）。
2. **轨道归属**：每条文献只归入一个轨道（无衍射理论 / 产生与器件 / 近场与太赫兹应用），按其主要贡献内容判定，而非机械沿用 Zotero 子分类——例如冻结波理论文献归入无衍射理论、面向链路的贝塞尔发射器分析归入应用。
3. **编号规则**：B001–B048 按发表时间从旧到新连续编号（同日保留 Zotero 原始顺序）；每条记录的 `zotero_key` 可回查 Zotero 条目，`code` 与编号一一对应。
4. **频段口径**：微波（<26.5 GHz）、毫米波（26.5–100 GHz）、太赫兹 / 亚太赫兹（≥100 GHz）、光学；论文同时覆盖两个以上频段的器件或综述记为「多频段 / 跨频段」，未指定载频的理论工作记为「不限频段（理论）」。例：Ka 波段 PSS 天线（26.5–30.5 GHz）归入毫米波，90 GHz 轴锥与 100 GHz 阵列实验归入毫米波 / 太赫兹。
5. **量化结果**：卡片与 README 中的频率、带宽、效率、视场角等数字均摘录自原文摘要或正文；「核心贡献」「关键结果」为整理者归纳，不是原文逐字翻译，英文版为对应意译。
6. **「—」** 表示原文未注明或不适用，不做补全或推断；仅有年份的条目（部分 2026 年在线发表论文）按年份显示并排在该年最前。

---

## 数据与复现

本仓库为静态站点，数据分两层：`data/zotero_raw.json` 是从 Zotero 分类抓取的原始元数据（题名、作者、出处、卷期页、DOI、摘要、标签），`data/annotations.json` 是人工标注层（轨道、关联度、频段、光束类型、手段、特性、应用、中英文核心贡献与关键结果、第一作者单位）。`tools/build_data.py` 合并并校验为 `data/beams.json`，`tools/build_site.py` 再生成前端数据与两版 README。

```bash
# 1.（可选，需本机 Zotero 运行并开启本地 API）从 Zotero 分类同步原始元数据
python tools/fetch_zotero.py            # -> data/zotero_raw.json

# 2. 合并人工标注并校验（枚举取值、i18n 标签、必填字段）
python tools/build_data.py              # -> data/beams.json

# 3. 生成前端数据与中英文 README
python tools/build_site.py              # -> assets/data.js + README.md + README.en.md
```

新增或修订条目的最小路径：在 `data/annotations.json` 中编辑对应 Zotero key 的对象（或新增一条），再依次执行第 2、3 步；若同时在 Zotero 中补充了文献，先执行第 1 步。`data/beams.json` 中每条记录的字段含义见「收录说明」。

---

## 引用

```bibtex
@misc{mo2026besselindex,
  author       = {Mo, Jianhua},
  title        = {Bessel Beam Index: Nondiffracting Theory, Generation and Near-Field Applications},
  year         = {2026},
  howpublished = {\url{https://github.com/SJTU-WirelessAI-Lab/Bessel-Beam-Index}},
  note         = {SJTU Wireless AI Lab; data licensed under CC BY 4.0}
}
```

建议署名格式：

> 数据来源：Jianhua Mo, SJTU Wireless AI Lab, *Bessel Beam Index: Nondiffracting Theory, Generation and Near-Field Applications* (2026), https://github.com/SJTU-WirelessAI-Lab/Bessel-Beam-Index ，许可 CC BY 4.0。

---

## 许可

本仓库采用**数据与代码分离**的双许可：

| 范围 | 文件 | 许可 |
|---|---|---|
| 数据与文档 | `data/beams.json`、`data/annotations.json`、`data/i18n/*.json`、`assets/data.js`、`README.md`、`README.en.md` | CC BY 4.0 |
| 站点代码 | `index.html`、`assets/app.js`、`assets/style.css`、`tools/*.py` | MIT |

**CC BY 4.0** 允许复制、再分发、改编，并可用于商业目的，条件是**署名**（给出作者、来源链接与许可链接）并**注明是否作出修改**。**MIT** 允许在保留版权声明与许可声明的前提下自由使用、修改与再分发站点代码。

> 说明：条目中的论文题名、作者、出版信息等事实性内容，其权利仍归各原文作者与出版方；本许可仅覆盖本仓库自行整理的数据结构、字段取值、标注文字与代码；不随仓库分发任何论文原文。

---

© 2026 SJTU-WirelessAI-Lab · 维护者：莫建华（上海交通大学集成电路学院）· 数据截至 2026-12
