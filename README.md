# 贝塞尔波束索引 · Bessel Beam Index

> [!IMPORTANT]
> 🌐 **在线浏览**
> **[sjtu-wirelessai-lab.github.io/Bessel-Beam-Index](https://sjtu-wirelessai-lab.github.io/Bessel-Beam-Index/)**
> 可搜索、可筛选、可排序，含三条路线的对比矩阵与分布统计，右上角可切换中文 / English；下文 Markdown 表格为静态版本。

**中文** ｜ [English](README.en.md)

面向**贝塞尔波束（Bessel beam）与无衍射波束**研究的结构化索引：汇编从 1954 年 McLeod 提出轴锥、1987 年 Durnin 给出无衍射光束严格解到 2026 年最新工作的 **105 篇**公开文献，按**无衍射理论、产生与器件、应用与系统**三条路线组织，应用覆盖近场 / 太赫兹通信、无线传能、通感一体化、定位、自由空间光通信、光操控、成像与激光加工；统一给出**发表年份、出处、工作频段、光束类型、产生手段、关键特性、应用方向、核心贡献与关键量化结果**，并附论文链接（DOI / arXiv）与第一作者单位。

> 📦 **结构化数据**：[data/beams.json](data/beams.json)（全量字段，可直接解析）
> ⚖️ **许可**：数据与文档 [CC BY 4.0](LICENSE)，站点代码 [MIT](LICENSE-CODE) —— 转载或再分发请保留署名

当前索引 **105** 篇文献、时间跨度 **1954-08 – 2026-07-09**（73 年），覆盖 **61** 家第一作者单位、**21** 个国家/地区。按轨道分：无衍射理论 **24** 篇、产生与器件 **47** 篇、应用与系统 **34** 篇；按关联度分：核心文献 **93** 篇、关联文献 **12** 篇。

**时间与研究重心**：2020 年及以后发表 **44** 篇（42%），其中应用与系统 **26** 篇；1954 年 McLeod 的轴锥是器件前身，1987 年 Durnin 的两篇论文奠定无衍射理论，1988–1993 年出现轴锥 / 全息产生的早期工作。**频段**：光学 46 篇、太赫兹/亚太赫兹 24 篇、毫米波 10 篇（太赫兹与毫米波合计占 32%）。**实现手段**（多标签）：超表面 14 篇、透镜/相位变换面 10 篇、漏波结构 9 篇、天线阵列 10 篇、轴锥/超轴锥 13 篇。

---

## 目录

- [概览](#概览)
- [分布](#分布)
- [无衍射理论（24）](#无衍射理论24)
- [产生与器件（47）](#产生与器件47)
- [应用与系统（34）](#应用与系统34)
- [术语与缩写](#术语与缩写)
- [收录说明](#收录说明)
- [数据与复现](#数据与复现)
- [引用](#引用)
- [许可](#许可)

---

## 概览

| 轨道 | 条目数 | 占比 | 时间跨度 | 主要内容 |
|---|---|---|---|---|
| 无衍射理论 | 24 | 23% | 1987–2024 | 无衍射光束的严格解、自愈机制、时空无衍射波包与综述 |
| 产生与器件 | 47 | 45% | 1954–2026 | 轴锥、超表面、漏波结构、天线阵列、透镜 / 相位变换面等发射器与器件 |
| 应用与系统 | 34 | 32% | 1993–2026 | 近场 / 太赫兹通信、无线传能、通感一体化、定位与信道测量，以及自由空间光通信、光操控、成像与激光加工 |
| **合计** | **105** | **100%** | **1954–2026** | 编号 B001–B105 按发表时间从旧到新连续编排 |

### 分布

单值维度按条目计数；多值维度（手段 / 特性 / 应用）按标签出现次数计数，同一条目可计入多个取值。

**研究轨道**

| 轨道 | 条目数 | 占比 |
|---|---|---|
| 无衍射理论 | 24 | 23% |
| 产生与器件 | 47 | 45% |
| 应用与系统 | 34 | 32% |

**年代**

| 年代 | 条目数 | 占比 |
|---|---|---|
| 1980s | 7 | 7% |
| 1990s | 10 | 10% |
| 2000s | 12 | 11% |
| 2010s | 31 | 30% |
| 2020s | 44 | 42% |

**频段**

| 频段 | 条目数 | 占比 |
|---|---|---|
| 太赫兹 / 亚太赫兹 | 24 | 23% |
| 光学 | 46 | 44% |
| 毫米波 | 10 | 10% |
| 微波 | 13 | 12% |
| 多频段 / 跨频段 | 5 | 5% |
| 不限频段（理论） | 7 | 7% |

**光束类型**

| 光束类型 | 条目数 | 占比 |
|---|---|---|
| 零阶贝塞尔 | 52 | 50% |
| 准贝塞尔 / 准无衍射 | 10 | 10% |
| 高阶 / 涡旋贝塞尔 | 12 | 11% |
| 冻结波 / 时空无衍射 | 5 | 5% |
| 广义无衍射光束 | 2 | 2% |
| 近场聚焦 / 多焦点 | 1 | 1% |
| 通用 / 其他波束 | 23 | 22% |

**产生 / 研究手段**（多标签）

| 手段 | 条目数 | 占比 |
|---|---|---|
| 解析理论 / 建模 | 72 | 35% |
| 实验 / 测量 | 58 | 28% |
| 波束综合 / 优化 | 19 | 9% |
| 超表面 / 超材料 | 14 | 7% |
| 轴锥 / 超轴锥 | 13 | 6% |
| 天线阵列 | 10 | 5% |
| 透镜 / 相位变换面 | 10 | 5% |
| 漏波结构 / 径向波导 | 9 | 4% |

**关键特性**（多标签）

| 特性 | 条目数 | 占比 |
|---|---|---|
| 无衍射 / 大景深 | 96 | 49% |
| 自愈 / 抗遮挡 | 19 | 10% |
| 高阶 / 涡旋 / OAM | 18 | 9% |
| 波束扫描 / 偏轴控制 | 11 | 6% |
| 低成本 / 易加工 | 10 | 5% |
| 纵向赋形 / 冻结波 | 10 | 5% |
| 宽带 / 超宽带 | 9 | 5% |
| 极化可控 / 双极化 | 7 | 4% |
| 频率 / 波长可调 | 6 | 3% |
| 轴向强度均匀 | 6 | 3% |
| 多波束 / 多目标 | 4 | 2% |

**应用方向**（多标签）

| 应用 | 条目数 | 占比 |
|---|---|---|
| 波束器件 | 44 | 25% |
| 无线通信 | 30 | 17% |
| 近场链路 / 聚焦 | 25 | 14% |
| 基础理论 | 23 | 13% |
| 光操控 / 非线性光学 | 20 | 11% |
| 无线传能 (WPT) | 14 | 8% |
| 成像 / 检测 | 8 | 5% |
| 感知 / 通感一体化 | 5 | 3% |
| 信道建模 / 测量 | 3 | 2% |
| 可重构智能表面 (RIS) | 2 | 1% |
| 近场定位 | 1 | 1% |

**文献类型**

| 文献类型 | 条目数 | 占比 |
|---|---|---|
| 期刊论文 | 79 | 75% |
| 综述与教程 | 15 | 14% |
| 会议论文 | 7 | 7% |
| 预印本 | 4 | 4% |

**第一作者单位（≥2 篇）**

| 单位 | 条目数 |
|---|---|
| 罗马第一大学 | 8 |
| 圣安德鲁斯大学 | 7 |
| 西安电子科技大学 | 5 |
| 纽约州立大学理工学院 | 5 |
| 坎皮纳斯州立大学 | 4 |
| 密歇根大学 | 4 |
| 罗切斯特大学 | 3 |
| 帕拉茨基大学 | 3 |
| 东南大学 | 3 |
| 华中科技大学 | 3 |
| 电子科技大学 | 3 |
| 香港城市大学 | 3 |
| 电气通信大学 | 3 |
| 赫尔辛基理工大学 | 2 |
| 马克斯·普朗克光科学研究所 | 2 |
| 雷恩第一大学 | 2 |

**国家 / 地区**

| 国家 / 地区 | 条目数 | 占比 |
|---|---|---|
| 美国 | 26 | 25% |
| 中国 | 21 | 20% |
| 意大利 | 11 | 10% |
| 英国 | 9 | 9% |
| 日本 | 5 | 5% |
| 德国 | 4 | 4% |
| 捷克 | 4 | 4% |
| 巴西 | 4 | 4% |
| 芬兰 | 3 | 3% |
| 法国 | 3 | 3% |
| 中国香港 | 3 | 3% |
| 俄罗斯 | 2 | 2% |
| 瑞典 | 2 | 2% |
| 印度 | 1 | 1% |
| 墨西哥 | 1 | 1% |
| 白俄罗斯 | 1 | 1% |
| 沙特阿拉伯 | 1 | 1% |
| 加拿大 | 1 | 1% |
| 澳大利亚 | 1 | 1% |
| 斯洛文尼亚 | 1 | 1% |
| 西班牙 | 1 | 1% |

---

## 无衍射理论（24）

无衍射光束的严格解、自愈机制、时空无衍射波包与综述。按发表时间从旧到新排列，与编号顺序一致。

| 编号 | 发布时间 | 第一作者 | 题名 | 出处 | 频段 | 光束类型 | 关联度 | 核心贡献 |
|---|---|---|---|---|---|---|---|---|
| B002 | 1987-04 | J. Durnin | **[Exact solutions for nondiffracting beams I The scalar theory](https://doi.org/10.1364/JOSAA.4.000651)** | J. Opt. Soc. Am. A | 光学 | 广义无衍射光束 | 核心 | 首次给出标量波动方程的无衍射光束严格解：横向强度分布在自由空间传播中保持不变，光斑可窄至数个波长而景深趋于无穷，并证明有限孔径近似仍能保持极大景深。 |
| B003 | 1987-04 | J. Durnin | **[Diffraction-free beams](https://doi.org/10.1103/PhysRevLett.58.1499)** | Phys. Rev. Lett. | 光学 | 零阶贝塞尔 | 核心 | 首次实验验证无衍射（贝塞尔）光束：由环形孔径产生的光束在传播过程中横向光斑几乎不变，直至能量逐渐耗尽，证实了 Durnin 的理论预测。 |
| B004 | 1987-12 | F. Gori | **[Bessel-Gauss beams](https://doi.org/10.1016/0030-4018(87)90276-8)** | Opt. Commun. | 光学 | 通用 / 其他波束 | 核心 | 提出贝塞尔-高斯光束模型：用高斯包络调制零阶贝塞尔光束，得到能量有限、可在实验室实现且在一段距离内近似无衍射的傍轴光束族。 |
| B005 | 1988-02 | J. Durnin | **[Comparison of Bessel and Gaussian beams](https://doi.org/10.1364/OL.13.000079)** | Opt. Lett. | 光学 | 零阶贝塞尔 | 核心 | 在相同初始总功率与相同半高全宽条件下，系统比较贝塞尔光束与高斯光束的发散特性与功率传输效率，量化了贝塞尔光束“以能量换景深”的代价。 |
| B007 | 1989-01 | G. Indebetouw | **[Nondiffracting optical fields: some remarks on their analysis and synthesis](https://doi.org/10.1364/josaa.6.000150)** | J. Opt. Soc. Am. A | 光学 | 零阶贝塞尔 | 核心 | 借助 McCutchen 衍射理论从空间频谱角度重新诠释无衍射光束，导出产生无衍射场的必要条件，并讨论合成方法与实际限制。 |
| B009 | 1991-09 | S.R. Mishra | **[A vector wave analysis of a Bessel beam](https://doi.org/10.1016/0030-4018(91)90386-r)** | Opt. Commun. | 光学 | 零阶贝塞尔 | 核心 | 对贝塞尔光束进行矢量波动分析，给出电场各分量的严格解，指出标量近似在强聚焦或亚波长情形下的局限。 |
| B010 | 1991-12 | Michael R. LaPointe | **[Review of nondiffracting Bessel beams](https://doi.org/10.1117/12.48657)** | Proc. SPIE | 光学 | 零阶贝塞尔 | 核心 | 综述无衍射贝塞尔光束的理论与早期实验，并用简单光学公式重新解读已有实验：所观察到的长传播距离源于产生系统本身，而非光束的无衍射性，因此当时尚未得到严格实验验证。 |
| B014 | 1995-08 | Zdeněk Bouchal | **[Non-diffractive Vector Bessel Beams](https://doi.org/10.1080/09500349514551361)** | J. Mod. Opt. | 光学 | 高阶 / 涡旋贝塞尔 | 核心 | 把任意阶矢量贝塞尔光束作为矢量亥姆霍兹方程的精确解及角谱叠加来研究，分析径向、方位、圆与线偏振下的横向和纵向分量。 |
| B016 | 1996-06 | V. Bagini | **[Generalized Bessel-Gauss beams](https://doi.org/10.1080/09500349608232794)** | J. Mod. Opt. | 光学 | 通用 / 其他波束 | 核心 | 建立包含高阶项的贝塞尔-高斯光束叠加模型，并引入修正贝塞尔-高斯光束，得到统一的广义贝塞尔-高斯光束族，解析与数值研究其传播特性。 |
| B017 | 1998-06 | Z. Bouchal | **[Self-reconstruction of a distorted nondiffracting beam](https://doi.org/10.1016/S0030-4018(98)00085-6)** | Opt. Commun. | 光学 | 零阶贝塞尔 | 核心 | 理论与实验研究畸变无衍射（贝塞尔）光束的自由空间自重建：光束被障碍物局部遮挡后，在有限传播距离内恢复原有横向强度分布。 |
| B021 | 2002-03 | K Volke-Sepulveda | **[Orbital angular momentum of a high-order Bessel light beam](https://doi.org/10.1088/1464-4266/4/2/373)** | J. Opt. B: Quantum Semiclass. Opt. | 光学 | 高阶 / 涡旋贝塞尔 | 核心 | 在严格矢量理论下推导高阶贝塞尔光束的轨道角动量密度，并实验演示高阶贝塞尔光镊中角动量向微粒的传递与旋转方向反转。 |
| B023 | 2003-07 | Zdeněk Bouchal | **[Nondiffracting Optical Beams: Physical Properties, Experiments, and Applications](https://doi.org/10.1023/a:1024802801048)** | Czech. J. Phys. | 光学 | 通用 / 其他波束 | 核心 | 综述无衍射光束的物理性质、实验产生与代表性应用，覆盖贝塞尔光束的传播不变性、自重构及在光镊、非线性光学和原子光学中的用途。 |
| B025 | 2004 | Michel Zamboni-Rached | **[Stationary optical wave fields with arbitrary longitudinal shape by superposing equal frequency Bessel beams: Frozen Waves](https://doi.org/10.1364/opex.12.004001)** | Opt. Express | 光学 | 冻结波 / 时空无衍射 | 核心 | 提出“冻结波”：叠加同频贝塞尔光束，在传播轴上构造纵向强度包络任意可控、横向高度局域的静态波场，包络不随传播移动。 |
| B026 | 2005-01 | D McGloin | **[Bessel beams: Diffraction in a new light](https://doi.org/10.1080/0010751042000275259)** | Contemp. Phys. | 光学 | 通用 / 其他波束 | 核心 | 系统综述贝塞尔光束的波动光学基础与实验产生方式（环缝、轴锥、全息等），并梳理其在非线性光学、超短脉冲、原子导引与光操控中的应用。 |
| B027 | 2005-11 | Michel Zamboni-Rached | **[Theory of “frozen waves”: modeling the shape of stationary wave fields](https://doi.org/10.1364/josaa.22.002465)** | J. Opt. Soc. Am. A | 光学 | 冻结波 / 时空无衍射 | 核心 | 系统建立冻结波理论，给出通过同频贝塞尔光束叠加定制任意纵向强度分布的解析方法与实验验证框架，载波在静态包络内传播。 |
| B031 | 2010-06 | M. Mazilu | **[Light beats the spread: “non‐diffracting” beams](https://doi.org/10.1002/lpor.200910019)** | Laser Photonics Rev. | 光学 | 通用 / 其他波束 | 核心 | 综述包括贝塞尔、马蒂厄与艾里光束在内的“无衍射”光束理论、产生方法与性质，并介绍其在成像、微操控、非线性光学与光转染中的应用。 |
| B039 | 2014-08 | E. Recami | **[Non-Diffracting Waves: A new introduction](https://doi.org/10.48550/arXiv.1408.6503)** | arXiv | 不限频段（理论） | 冻结波 / 时空无衍射 | 核心 | 系统介绍无衍射波（Non-Diffracting Waves）理论：从贝塞尔光束、X 波到冻结波（Frozen Waves），讨论有限能量截断、前向传播条件、相对论解释及光镊应用。 |
| B041 | 2014-12 | A. Aiello | **[Wave-optics description of self-healing mechanism in bessel beams](https://doi.org/10.1364/OL.39.006819)** | Opt. Lett. | 光学 | 零阶贝塞尔 | 核心 | 用波动光学严格描述贝塞尔光束的自愈机制，导出自愈所需最小传播距离的解析表达式，为“遮挡后重建”提供定量理论依据。 |
| B042 | 2015-01 | Andrea Aiello | **[Self-healing of Gaussian and Bessel beams: a critical comparison](https://doi.org/10.48550/arXiv.1501.05722)** | arXiv | 光学 | 零阶贝塞尔 | 核心 | 批判性比较高斯光束与贝塞尔光束的自愈：任何光束都在一定程度上能自重建（Arago 斑即一例），给出适用于任意光束的最小重建距离新公式，并提出量化自愈能力的判据函数。 |
| B057 | 2017-11 | H. Esat Kondakci | **[Diffraction-free space–time light sheets](https://doi.org/10.1038/s41566-017-0028-9)** | Nat. Photonics | 光学 | 冻结波 / 时空无衍射 | 核心 | 提出并实验实现“时空光片”（space–time light sheets）：在脉冲时空域构造的无衍射波包，把无衍射光束从单色连续波推广到超宽带脉冲情形。 |
| B058 | 2018-05 | Daniel Headland | **[Tutorial: Terahertz beamforming, from concepts to realizations](https://doi.org/10.1063/1.5011063)** | APL Photonics | 太赫兹 / 亚太赫兹 | 通用 / 其他波束 | 关联 | 太赫兹波束赋形教程：统一阵列天线理论（微波）与衍射光学（光子）两套波前调控原理，回顾几何光学、相控阵、漏波天线、反射阵与透射阵等实现并比较其适用性。 |
| B064 | 2020-11 | Svetlana Nikolaevna Khonina | **[Bessel Beam: Significance and Applications—A Progressive Review](https://doi.org/10.3390/mi11110997)** | Micromachines | 光学 | 通用 / 其他波束 | 核心 | 全面评述贝塞尔光束的产生方法、无衍射与自重构等特性，以及其在光镊、材料加工、光学相干层析、超分辨、紧聚焦与自由空间光通信中的应用。 |
| B079 | 2024-02 | Michel Zamboni-Rached | **[Shaping High-Order Diffraction-Free Beams Through Continuous Superposition of Bessel Beams](https://arxiv.org/abs/2402.02828)** | arXiv | 光学 | 冻结波 / 时空无衍射 | 核心 | 通过贝塞尔光束的连续叠加构造带拓扑荷的高阶冻结波（Frozen Waves），给出任意预设纵向强度图样与高阶拓扑荷的精确解析解，面向光学微操纵、粒子捕获与原子导引。 |
| B084 | 2024-06 | A Srinivasa Rao | **[A conceptual review on Bessel beams](https://doi.org/10.1088/1402-4896/ad4921)** | Phys. Scr. | 光学 | 零阶贝塞尔 | 核心 | 系统综述贝塞尔光束提出 36 年来的发展：基本概念与理论起源、各类实验产生方法、不同结构模式（含高阶/涡旋）以及应用优势与挑战。 |

## 产生与器件（47）

轴锥、超表面、漏波结构、天线阵列、透镜 / 相位变换面等发射器与器件。按发表时间从旧到新排列，与编号顺序一致。

| 编号 | 发布时间 | 第一作者 | 题名 | 出处 | 频段 | 光束类型 | 关联度 | 核心贡献 |
|---|---|---|---|---|---|---|---|---|
| B001 | 1954-08 | John H. McLeod | **[The Axicon: A New Type of Optical Element](https://doi.org/10.1364/josa.44.000592)** | J. Opt. Soc. Am. | 光学 | 通用 / 其他波束 | 关联 | 首次提出并命名“轴锥”（axicon）光学元件，阐释锥透镜把点源成像为连续焦线的原理及其在望远镜、自准直仪中的应用，为后来轴锥产生贝塞尔光束奠定器件基础。 |
| B006 | 1988-10 | Jari Turunen | **[Holographic generation of diffraction-free beams](https://doi.org/10.1364/ao.27.003959)** | Appl. Opt. | 光学 | 零阶贝塞尔 | 核心 | 提出用全息光学元件产生无衍射光束，给出理论分析与实验演示，开创了全息/空间光调制器产生贝塞尔光束的技术路线。 |
| B008 | 1989-11 | Antti Vasara | **[Realization of general nondiffracting beams with computer-generated holograms](https://doi.org/10.1364/josaa.6.001748)** | J. Opt. Soc. Am. A | 光学 | 通用 / 其他波束 | 核心 | 用稳相法证明任意无衍射光束都可用单张计算全息图近似产生，并用二值振幅和四电平相位全息图实验生成任意阶贝塞尔光束及旋转非对称无衍射场。 |
| B011 | 1992-12 | Graeme Scott | **[Efficient generation of nearly diffraction-free beams using an axicon](https://doi.org/10.1117/12.60017)** | Opt. Eng. | 光学 | 零阶贝塞尔 | 核心 | 用 ZnSe 轴锥在 10.6 μm 波长高效产生近无衍射贝塞尔光束，中心光斑半径约 170 μm 且维持达 11 cm，并演示对有机玻璃的激光打孔。 |
| B013 | 1993-11 | Jeffrey A. Davis | **[Diffraction-free beams generated with programmable spatial light modulators](https://doi.org/10.1364/ao.32.006368)** | Appl. Opt. | 光学 | 零阶贝塞尔 | 核心 | 用可编程磁光空间光调制器写入衍射光学元件产生无衍射光束，通过改变写入图案使光束轴横向平移或旋转。 |
| B015 | 1996-02 | Carl Paterson | **[Higher-order Bessel waves produced by axicon-type computer-generated holograms](https://doi.org/10.1016/0030-4018(95)00637-0)** | Opt. Commun. | 光学 | 高阶 / 涡旋贝塞尔 | 核心 | 提出用轴锥型计算全息图产生高阶贝塞尔波，把锥形相位与方位相位结合，实现高阶贝塞尔光束的全息产生。 |
| B018 | 1999-11 | S Monk | **[The generation of Bessel beams at millimetre-wave frequencies by use of an axicon](https://doi.org/10.1016/S0030-4018(99)00463-0)** | Opt. Commun. | 毫米波 | 零阶贝塞尔 | 核心 | 首次将轴锥引入毫米波段：在 90 GHz 用轴锥产生中心主瓣直径约 4 mm 的贝塞尔光束，无衍射传播距离超过 60 mm。 |
| B019 | 2000-04 | J. Arlt | **[Generation of high-order Bessel beams by use of an axicon](https://doi.org/10.1016/s0030-4018(00)00572-1)** | Opt. Commun. | 光学 | 高阶 / 涡旋贝塞尔 | 核心 | 实验证明轴锥可高效产生任意高阶贝塞尔光束，并分析轴锥与透镜组合对光束阶数、尺寸和传播的控制，为高阶贝塞尔光镊提供实用光源。 |
| B024 | 2003-11 | Narupon Chattrapiban | **[Generation of nondiffracting Bessel beams by use of a spatial light modulator](https://doi.org/10.1364/ol.28.002183)** | Opt. Lett. | 光学 | 高阶 / 涡旋贝塞尔 | 核心 | 利用 64 级相位全息的可编程空间光调制器实验产生带相位奇点的无衍射贝塞尔光束，相比二值光栅显著提高衍射效率，并实时控制光斑尺寸与偏转角度。 |
| B028 | 2008-08 | Oto Brzobohatý | **[High quality quasi-Bessel beam generated by round-tip axicon](https://doi.org/10.1364/oe.16.012688)** | Opt. Express | 光学 | 准贝塞尔 / 准无衍射 | 核心 | 理论与实验研究圆顶轴锥产生的零阶准贝塞尔光束，指出尖端折射引起的强度调制会破坏光斑均匀性，并提出在傅里叶面做空间滤波消除该调制。 |
| B029 | 2009-08 | Tomáš Čižmár | **[Tunable Bessel light modes: engineering the axial propagation](https://doi.org/10.1364/oe.17.015558)** | Opt. Express | 光学 | 零阶贝塞尔 | 核心 | 提出对贝塞尔光束轴向强度分布进行工程调控的方法，可产生轴向强度恒定或传播常数沿轴渐变的可调贝塞尔光模，从而按需缩放横向截面。 |
| B030 | 2009-12 | Ruslan Vasilyeu | **[Generating superpositions of higher–order Bessel beams](https://doi.org/10.1364/oe.17.023389)** | Opt. Express | 光学 | 高阶 / 涡旋贝塞尔 | 核心 | 用空间光调制器与环形缝首次实验产生多个高阶贝塞尔光束的叠加，即使总轨道角动量为零，光强图样仍随传播发生旋转。 |
| B035 | 2011-06 | Mohamed A. Salem | **[Microwave Bessel Beams Generation Using Guided Modes](https://doi.org/10.1109/tap.2011.2143683)** | IEEE Trans. Antennas Propag. | 微波 | 零阶贝塞尔 | 核心 | 提出在微波频段用金属波导的多个导模叠加产生贝塞尔光束的方法，由模场正交关系求展开系数并用同轴环天线激励。 |
| B036 | 2012-08 | Mauro Ettorre | **[Generation of Propagating Bessel Beams Using Leaky-Wave Modes](https://doi.org/10.1109/TAP.2012.2201088)** | IEEE Trans. Antennas Propag. | 多频段 / 跨频段 | 零阶贝塞尔 | 核心 | 提出基于径向漏波波导的贝塞尔光束产生器：容性覆层加接地板支持方位角不变的漏波模，其法向电场为零阶贝塞尔函数分布，并给出任意零阶贝塞尔光束的综合设计规则与同轴馈电方案。 |
| B037 | 2013-04 | Pierre Lemaitre-Auger | **[Generation of Bessel Beams by Two-Dimensional Antenna Arrays Using Sub-Sampled Distributions](https://doi.org/10.1109/TAP.2012.2232263)** | IEEE Trans. Antennas Propag. | 多频段 / 跨频段 | 准贝塞尔 / 准无衍射 | 核心 | 提出用二维平面天线阵列产生准贝塞尔光束：以约 4λ 间距的子采样激励分布配合最小均方误差解析综合，在约 300λ 传播距离内维持低幅度起伏的准直聚焦波束。 |
| B038 | 2014-08 | Agnese Mazzinghi | **[Large Depth of Field Pseudo-Bessel Beam Generation With a RLSA Antenna](https://doi.org/10.1109/tap.2014.2324557)** | IEEE Trans. Antennas Propag. | 微波 | 准贝塞尔 / 准无衍射 | 核心 | 用全息设计的径向线缝隙阵（RLSA）在微波/毫米波频段产生传播距离达数百波长的伪贝塞尔光束，并用于掩埋地雷的非接触探测。 |
| B040 | 2014-10 | Carl Pfeiffer | **[Controlling Vector Bessel Beams with Metasurfaces](https://doi.org/10.1103/physrevapplied.2.044012)** | Phys. Rev. Applied | 光学 | 通用 / 其他波束 | 核心 | 设计超表面把普通高斯光束转换为矢量贝塞尔光束，可在横向同时调控相位与偏振分布，面向微粒俘获、近场探针与激光加工。 |
| B043 | 2015-03 | Ben Geng Cai | **[Generation of spatial Bessel beams using holographic metasurface](https://doi.org/10.1364/oe.23.007593)** | Opt. Express | 微波 | 零阶贝塞尔 | 核心 | 利用全息超表面支持的漏波反向辐射在微波频段产生空间贝塞尔光束，通过改变金属贴片尺寸调制表面阻抗，从而调控漏波辐射特性。 |
| B044 | 2015-06 | Mauro Ettorre | **[Experimental Validation of Bessel Beam Generation Using an Inward Hankel Aperture Distribution](https://doi.org/10.1109/tap.2015.2419261)** | IEEE Trans. Antennas Propag. | 微波 | 零阶贝塞尔 | 核心 | 实验验证利用内向柱面行波孔径分布产生无衍射贝塞尔光束：12.5 GHz 径向线缝隙阵（RLSA）在大于 12 个波长范围内保持约 20 mm 的稳定半功率波束宽度。 |
| B045 | 2015-06 | Mei Qing Qi | **[A Broadband Bessel Beam Launcher Using Metamaterial Lens](https://doi.org/10.1038/srep11732)** | Sci. Rep. | 微波 | 准贝塞尔 / 准无衍射 | 核心 | 设计梯度折射率（GRIN）超材料透镜，把波导天线的球面波转换为锥面波，在 12–18 GHz 宽带内产生可维持 1 m 以上的准贝塞尔光束，仿真与实验一致。 |
| B046 | 2015-10 | B. A. Knyazev | **[Generation of Terahertz Surface Plasmon Polaritons Using Nondiffractive Bessel Beams with Orbital Angular Momentum](https://doi.org/10.1103/physrevlett.115.163901)** | Phys. Rev. Lett. | 太赫兹 / 亚太赫兹 | 高阶 / 涡旋贝塞尔 | 核心 | 用硅二元衍射光学元件把自由电子激光高斯束（λ=141 μm）转换为 l=±1、±2 的 THz 贝塞尔涡旋光束，并发现表面等离激元激发效率依赖于入射光坡印廷矢量的方位分量。 |
| B047 | 2015-12 | Xuli Wei | **[Generation of arbitrary order Bessel beams via 3D printed axicons at the terahertz frequency range](https://doi.org/10.1364/ao.54.010641)** | Appl. Opt. | 太赫兹 / 亚太赫兹 | 高阶 / 涡旋贝塞尔 | 核心 | 用 3D 打印螺旋轴锥在 0.3 THz 产生任意阶贝塞尔光束，借助三维场扫描与叉形干涉图验证其拓扑电荷，面向太赫兹成像与 OAM 通信。 |
| B048 | 2016-03 | Walter Fuscaldo | **[Higher-Order Leaky-Mode Bessel-Beam Launcher](https://doi.org/10.1109/tap.2015.2513076)** | IEEE Trans. Antennas Propag. | 毫米波 | 零阶贝塞尔 | 核心 | 提出基于高次漏模的贝塞尔光束发射器：在接地面上覆盖电容性贴片构成漏波径向波导，避免薄介质层，38–39.5 GHz 实测光斑稳定在约 4.3 mm。 |
| B050 | 2016-10 | Shuo Liu | **[Anomalous Refraction and Nondiffractive Bessel-Beam Generation of Terahertz Waves through Transmission-Type Coding Metasurfaces](https://doi.org/10.1021/acsphotonics.6b00515)** | ACS Photonics | 太赫兹 / 亚太赫兹 | 零阶贝塞尔 | 核心 | 提出透射型编码超表面，在太赫兹波段同时实现异常折射与无衍射贝塞尔光束产生，给出相位编码设计、仿真与实验验证。 |
| B051 | 2016-12 | Yi Cheng Zhong | **[Ka-Band Wideband Large Depth-of-Field Beam Generation Through a Phase Shifting Surface Antenna](https://doi.org/10.1109/TAP.2016.2618849)** | IEEE Trans. Antennas Propag. | 毫米波 | 准贝塞尔 / 准无衍射 | 核心 | 提出宽带相位变换面（PSS）天线：以最小均方误差综合孔径相位，在 26.5–30.5 GHz 的 Ka 波段产生景深固定、宽带稳定的大景深准无衍射波束。 |
| B052 | 2016-12 | Wei Ting Chen | **[Generation of wavelength-independent subwavelength Bessel beams using metasurfaces](https://doi.org/10.1038/lsa.2016.259)** | Light Sci. Appl. | 光学 | 零阶贝塞尔 | 核心 | 用介质超表面实现高数值孔径（NA≈0.9）的超薄“超轴锥”，产生半高宽约 λ/3 的亚波长贝塞尔光束，且横向光强分布与波长无关。 |
| B054 | 2017-04 | Davide Comite | **[Exciting Vorticity Through Higher Order Bessel Beams With a Radial-Line Slot-Array Antenna](https://doi.org/10.1109/tap.2017.2670503)** | IEEE Trans. Antennas Propag. | 微波 | 高阶 / 涡旋贝塞尔 | 核心 | 在有限孔径上合成内向柱面行波分布，用径向线缝隙阵在辐射近场产生一阶贝塞尔涡旋，即具有方位相位变化的高阶无衍射光束。 |
| B055 | 2017-10 | Erik Saturnino Gamez Rodriguez | **[On the Generation of Nondiffracting Beams in Extremely Subwavelength Applications](https://doi.org/10.1109/tap.2017.2734160)** | IEEE Trans. Antennas Propag. | 不限频段（理论） | 零阶贝塞尔 | 核心 | 设计并实验测试极亚波长倏逝贝塞尔光束发射器：由若干同心线圈构成的孔径经正交匹配追踪优化，在 13.66/13.86 MHz 下产生的场分布与目标分布相关系数超过 0.9。 |
| B056 | 2017-10 | Yi Chen Zhong | **[Wideband Quasi-Nondiffraction Beam With Accurately Controllable Propagating Angle and Depth-of-Field](https://doi.org/10.1109/TAP.2017.2736536)** | IEEE Trans. Antennas Propag. | 毫米波 | 准贝塞尔 / 准无衍射 | 核心 | 提出偏轴准无衍射波束的相位变换面天线：将偏轴聚焦天线与零阶贝塞尔天线设计方法结合，在 27–31 GHz 内精确且独立地控制传播角与景深。 |
| B059 | 2018-06 | Davide Comite | **[Radially Periodic Leaky-Wave Antenna for Bessel Beam Generation Over a Wide-Frequency Range](https://doi.org/10.1109/TAP.2018.2823862)** | IEEE Trans. Antennas Propag. | 微波 | 零阶贝塞尔 | 核心 | 提出径向周期二维漏波天线（接地介质板上的环形金属条栅），支持快后向空间谐波的柱面漏波，在 15–21 GHz 宽频带内产生零阶贝塞尔光束并给出实测验证。 |
| B060 | 2018-10 | Peng-Yu Feng | **[Generation of Bessel Beams at Millimeter-Wave Band Using 3-D Printed Axicon Lenses](https://ieeexplore.ieee.org/document/8627640)** | ISAP 2018 | 毫米波 | 零阶贝塞尔 | 核心 | 设计 3D 打印离散介质轴锥透镜（半径 6.56λ0），由 V 波段角锥喇叭馈电，在 60 GHz 产生幅度起伏小于 3 dB、传播超过 30λ0 的贝塞尔光束。 |
| B061 | 2019-08 | Pei Zhang | **[Design, Measurement and Analysis of Near-Field Focusing Reflective Metasurface for Dual-Polarization and Multi-Focus Wireless Power Transfer](https://doi.org/10.1109/ACCESS.2019.2934135)** | IEEE Access | 微波 | 近场聚焦 / 多焦点 | 关联 | 设计 X 波段双极化、多焦点近场聚焦反射超表面，实现单馈单焦点、单馈双焦点与双极化单焦点三种工作模式，实测最大聚焦效率 71.6% / 68.3% / 65.9%，面向多目标无线传能。 |
| B062 | 2020-02 | Hua Long | **[Generation of second harmonic Bessel beams through hybrid meta-axicons](https://doi.org/10.1364/OE.384699)** | Opt. Express | 光学 | 零阶贝塞尔 | 核心 | 提出基于 Au/WS2 混合纳米结构的非线性超轴锥：在 810 nm 飞秒激光激发下产生零阶与一阶二次谐波贝塞尔光束，并分析倍频效率、无衍射距离与半高全宽。 |
| B063 | 2020-08 | Geng-Bo Wu | **[A 2-D Beam-Scanning Bessel Launcher for Terahertz Applications](https://doi.org/10.1109/TAP.2020.2988936)** | IEEE Trans. Antennas Propag. | 太赫兹 / 亚太赫兹 | 准贝塞尔 / 准无衍射 | 核心 | 提出基于两片可面内旋转的离散介质透镜（DDL）的 300 GHz 贝塞尔光束发射器：两透镜同向/反向旋转分别实现方位与俯仰扫描，视场角达 86.2°，3D 打印制造。 |
| B067 | 2021-06 | Geng-Bo Wu | **[3-D Printed Terahertz Lens to Generate Higher Order Bessel Beams Carrying OAM](https://doi.org/10.1109/tap.2020.3030915)** | IEEE Trans. Antennas Propag. | 太赫兹 / 亚太赫兹 | 高阶 / 涡旋贝塞尔 | 核心 | 提出 3D 打印离散介质透镜，在 300 GHz 将双曲透镜、螺旋相位板与轴锥的功能合为一体，产生携带轨道角动量的无衍射贝塞尔涡旋波束。 |
| B068 | 2022-07 | Arjun Singh | **[Wavefront Engineering at Terahertz Frequencies Through Intelligent Reflecting Surfaces](https://doi.org/10.1109/SPAWC51304.2022.9833975)** | IEEE SPAWC 2022 | 太赫兹 / 亚太赫兹 | 通用 / 其他波束 | 关联 | 推导太赫兹 IRS 的性能准则、设计约束与可能的工作模式，指出器件受限时需在近场定义波前码本，并数值比较贝塞尔光束波前与常规波束赋形在 (sub-)THz 通信中的表现。 |
| B071 | 2022-10 | Hao Xue | **[Multitarget Wireless Power Transfer System Using Metasurface for Quasi-Bessel Beams With Large Half Power Beam Length](https://doi.org/10.1109/TMTT.2022.3197619)** | IEEE Trans. Microw. Theory Techn. | 微波 | 准贝塞尔 / 准无衍射 | 核心 | 提出透射超表面多目标无线传能系统：通过特殊相位设计在准贝塞尔光束无衍射区形成均匀能量分布，半功率波束长度提升约 10%，五个目标获得近乎相等的传能效率。 |
| B072 | 2022-12 | Edoardo Negri | **[A Leaky-Wave Analysis of Resonant Bessel-Beam Launchers: Design Criteria, Practical Examples, and Potential Applicationsat Microwave and Millimeter-Wave Frequencies](https://doi.org/10.3390/mi13122230)** | Micromachines | 多频段 / 跨频段 | 零阶贝塞尔 | 核心 | 从漏波理论统一分析谐振型贝塞尔光束发射器，归纳适用于各种馈电方式、偏振与工艺实现的设计准则，并给出微波/毫米波频段的实例与潜在应用。 |
| B073 | 2023-02 | Edoardo Negri | **[Leaky-Wave Analysis of TM-, TE-, and Hybrid-Polarized Aperture-Fed Bessel-Beam Launchers for Wireless-Power-Transfer Links](https://doi.org/10.1109/TAP.2022.3231086)** | IEEE Trans. Antennas Propag. | 微波 | 零阶贝塞尔 | 核心 | 分析水平磁偶极子同时激励 TM/TE 漏波模的 Fabry–Perot 谐振腔型贝塞尔光束发射器，建立混合极化漏波解析框架，并比较 TM、TE 与混合极化发射器在近场无线传能链路中的效率。 |
| B076 | 2023-08 | Chenfeng Yang | **[Terahertz Bessel Beam Scanning Enabled by Dispersion-Engineered Metasurface](https://doi.org/10.1109/TMTT.2023.3234610)** | IEEE Trans. Microw. Theory Techn. | 太赫兹 / 亚太赫兹 | 零阶贝塞尔 | 核心 | 提出色散工程反射超表面：以 79×79 亚波长单元拟合多个频点的偏轴贝塞尔相位分布，在 0.8–1.1 THz 通过改变频率实现离轴贝塞尔光束方向从 6.4° 到 15.2° 的扫描。 |
| B080 | 2024-03 | Nan Li | **[A Broadband Transmissive Metasurface for Non-Diffractive THz OAM Multiplexing and Communication](https://doi.org/10.1109/tap.2024.3362374)** | IEEE Trans. Antennas Propag. | 太赫兹 / 亚太赫兹 | 高阶 / 涡旋贝塞尔 | 核心 | 提出宽带 Huygens 透射超表面，融合双曲相位、OAM 相位与轴锥相位，在 0.1 THz 复用两路高阶贝塞尔 OAM 光束，并演示 112 Gbit/s 光子太赫兹无线通信。 |
| B082 | 2024-06 | Aleš Simončič | **[Near-field Beam Steering with Planar Antenna Array](https://doi.org/10.1109/BalkanCom61808.2024.10557212)** | BalkanCom 2024 | 太赫兹 / 亚太赫兹 | 零阶贝塞尔 | 核心 | 提出基于相位波前函数旋转的平面天线阵近场波束扫描方法，可在任意方位/俯仰角保持波束形状；比较 100 GHz 下高斯与贝塞尔波束扫描，指出贝塞尔转向伴随不可忽略的交叉极化失配。 |
| B086 | 2024-09 | Zhongsheng Zhai | **[High uniformity Bessel beams with angle-controllable steering](https://doi.org/10.1364/OE.531401)** | Opt. Express | 光学 | 零阶贝塞尔 | 核心 | 将菲涅尔波带片（FZP）与经遗传算法/非线性优化设计的变迹相位轴锥结合，实现轴向强度高度均匀、出射角可连续控制的贝塞尔光束：均匀度 94.66%，角度范围 4.07°，分辨率 0.0008°。 |
| B088 | 2024-12 | Zhaoqiang Gao | **[Quasi-Nondiffractive Multibeam Antennas Based on Phase Shift Surfaces](https://doi.org/10.1109/TAP.2024.3484170)** | IEEE Trans. Antennas Propag. | 毫米波 | 准贝塞尔 / 准无衍射 | 核心 | 将远场多波束相位综合引入近场，提出基于相位变换面的准无衍射多波束天线：可独立控制各波束扫描角、景深与电场幅度比，波束外环重叠也不影响无衍射特性（4 款天线仿真与实测）。 |
| B091 | 2025-03 | E. Negri | **[Ultra-long-range Bessel beams via leaky waves with mitigated open stopband](https://doi.org/10.1063/5.0253371)** | Appl. Phys. Lett. | 多频段 / 跨频段 | 零阶贝塞尔 | 核心 | 首次将开阻带抑制技术用于漏波贝塞尔光束发射器，显著延长无衍射传输距离，理论与全波仿真表明传输距离可达约 25 m。 |
| B095 | 2025-11 | Zhaoqiang Gao | **[Generation of Quasi-Nondiffractive Beams With Steerable Nondiffracting Regions and Scanning Angles](https://doi.org/10.1109/TAP.2025.3589730)** | IEEE Trans. Antennas Propag. | 毫米波 | 准贝塞尔 / 准无衍射 | 核心 | 首次使准无衍射波束的无衍射区起点可离开天线口径进行调控，并实现无衍射区与扫描角的独立控制；五款天线样机（29 GHz / 90 GHz）的仿真与实测结果一致。 |
| B102 | 2026-03 | Dongha Kim | **[Generating Topological Nondiffracting Beams Using High-Quality-Factor Nonlocal Metasurfaces](https://doi.org/10.1021/acsphotonics.5c02346)** | ACS Photonics | 光学 | 高阶 / 涡旋贝塞尔 | 核心 | 首次用高品质因子非局域超表面实验产生涡旋贝塞尔光束，并揭示无衍射光束与光子能带曲率的联系：能带曲率符号决定光束在超表面前方还是后方保持无衍射，且传播距离较传统方案提升一个数量级、束径与传播距离可随波长调谐。 |

## 应用与系统（34）

近场 / 太赫兹通信、无线传能、通感一体化、定位与信道测量，以及自由空间光通信、光操控、成像与激光加工。按发表时间从旧到新排列，与编号顺序一致。

| 编号 | 发布时间 | 第一作者 | 题名 | 出处 | 频段 | 光束类型 | 关联度 | 核心贡献 |
|---|---|---|---|---|---|---|---|---|
| B012 | 1993-03 | T. Wulle | **[Nonlinear optics of Bessel beams](https://doi.org/10.1103/physrevlett.70.1401)** | Phys. Rev. Lett. | 光学 | 零阶贝塞尔 | 核心 | 研究零阶贝塞尔光束的倍频特性，在 KDP 晶体中观察到通常相位匹配条件不支持的相位匹配二次谐波产生，说明贝塞尔光束可视为波长可调的光束。 |
| B020 | 2001-10 | J Arlt | **[Optical micromanipulation using a Bessel light beam](https://doi.org/10.1016/s0030-4018(01)01479-1)** | Opt. Commun. | 光学 | 零阶贝塞尔 | 核心 | 展示用轴锥产生的贝塞尔光束进行光学微操控，实现对微粒的俘获与导引，是贝塞尔光镊早期的代表性工作。 |
| B022 | 2002-09 | V. Garcés-Chávez | **[Simultaneous micromanipulation in multiple planes using a self-reconstructing light beam](https://doi.org/10.1038/nature01007)** | Nature | 光学 | 零阶贝塞尔 | 核心 | 利用贝塞尔光束的自重构特性，在多个平面同时俘获并操控微粒，展示自重构光场在光操控中区别于高斯光束的独特能力。 |
| B032 | 2010-08 | M. K. Bhuyan | **[High aspect ratio nanochannel machining using single shot femtosecond Bessel beams](https://doi.org/10.1063/1.3479419)** | Appl. Phys. Lett. | 光学 | 零阶贝塞尔 | 核心 | 用单脉冲飞秒贝塞尔光束（脉冲能量低于 3 μJ）在玻璃中加工高深宽比纳米通道，直径 200–800 nm、深宽比超过 100，并演示 230 nm 周期阵列与 43 μm 厚膜贯通孔。 |
| B033 | 2010-09 | Florian O. Fahrbach | **[Microscopy with self-reconstructing beams](https://doi.org/10.1038/nphoton.2010.204)** | Nat. Photonics | 光学 | 零阶贝塞尔 | 核心 | 将自重构贝塞尔光束用于光片显微，利用其自修复与薄光片特性实现深层生物组织的高对比度成像。 |
| B034 | 2011-03 | Thomas A Planchon | **[Rapid three-dimensional isotropic imaging of living cells using Bessel beam plane illumination](https://doi.org/10.1038/nmeth.1586)** | Nat. Methods | 光学 | 零阶贝塞尔 | 核心 | 提出贝塞尔光束平面照明显微术，利用扫描形成的超薄光片实现活细胞快速三维各向同性成像。 |
| B049 | 2016-09 | Jason D. Heebl | **[Wireless Links in the Radiative Near Field via Bessel Beams](https://doi.org/10.1103/physrevapplied.6.034018)** | Phys. Rev. Applied | 微波 | 零阶贝塞尔 | 核心 | 提出在辐射近场利用贝塞尔光束实现无线能量传输，分析可产生贝塞尔光束的耦合天线对的独特性质，为这种传能模式奠定理论与实验基础。 |
| B053 | 2017-02 | Shuhui Li | **[Adaptive free-space optical communications through turbulence using self-healing Bessel beams](https://doi.org/10.1038/srep43233)** | Sci. Rep. | 光学 | 通用 / 其他波束 | 核心 | 结合自修复贝塞尔光束与自适应补偿技术，实现抗遮挡、抗湍流的自由空间 OAM 复用链路，有效降低多路 16-QAM 信号的串扰并改善误码率。 |
| B065 | 2021 | Srdan Pakovic | **[Bessel–Gauss Beam Launchers for Wireless Power Transfer](https://doi.org/10.1109/ojap.2021.3078234)** | IEEE Open J. Antennas Propag. | 不限频段（理论） | 通用 / 其他波束 | 核心 | 研究贝塞尔-高斯光束发射器在辐射近场无线传能中的效率：基于谱域格林函数导出共轭匹配下的功率传输效率，证明贝塞尔-高斯分布因频谱有限、衍射更弱而优于纯贝塞尔分布，合成发射器在大于 30λ 距离上效率超过 50%。 |
| B066 | 2021-03 | Faris Alsolamy | **[Cylindrical Vector Beams for Wireless Power Transfer](https://doi.org/10.1109/tap.2020.3026428)** | IEEE Trans. Antennas Propag. | 不限频段（理论） | 零阶贝塞尔 | 核心 | 推导菲涅尔区两圆孔径间的广义耦合系数，给出高斯、贝塞尔-高斯与拉盖尔-高斯光束的闭式耦合表达式，证明贝塞尔光束耦合效率高于高斯光束且柱对称变迹的贝塞尔照明接近最优。 |
| B069 | 2022-08 | Zehui Lu | **[Tunable Bessel Beam Shaping for Robust Atmospheric Optical Communication](https://doi.org/10.1109/jlt.2022.3172134)** | J. Lightwave Technol. | 光学 | 零阶贝塞尔 | 核心 | 提出基于可调零阶贝塞尔光束的抗湍流自由空间光通信方案，相比高斯光束可提供 2–3 dB 功率补偿，并在水雾导致高斯链路中断时仍能维持链路稳定。 |
| B070 | 2022-10 | Arjun Singh | **[Bessel Beams for 6G - A Performance Analysis](https://doi.org/10.1109/ieeeconf56349.2022.10052090)** | Asilomar CSSC 2022 | 太赫兹 / 亚太赫兹 | 零阶贝塞尔 | 核心 | 分析（亚）太赫兹大规模阵列近场通信中贝塞尔光束的性能，数值结果表明在近场场景下贝塞尔波束可优于传统波束赋形，为 6G 候选波前提供依据。 |
| B074 | 2023-06 | Arjun Singh | **[Utilization of Bessel Beams in Wideband Sub Terahertz Communication Systems to Mitigate Beamsplit Effects in the Near-field](https://doi.org/10.1109/ICASSP49357.2023.10096275)** | ICASSP 2023 | 太赫兹 / 亚太赫兹 | 零阶贝塞尔 | 核心 | 结合室内 >100 GHz 传输测量与数值分析，论证贝塞尔光束可作为近场宽带亚太赫兹通信的候选波束：其近场传播特性类似远场波束赋形，可缓解宽带波束分裂并降低对精确波束聚焦的依赖。 |
| B075 | 2023-08 | Yu Katsuue | **[Demonstration of obstacle-tolerant wireless transmission at 300 GHz using Bessel beam](https://doi.org/10.23919/ursigass57860.2023.10265585)** | URSI GASS 2023 | 太赫兹 / 亚太赫兹 | 零阶贝塞尔 | 核心 | 在 300 GHz、1 Gbps 无线传输实验中对比贝塞尔光束与平面波：障碍物后平面波场分布严重畸变，而贝塞尔光束仍大致保持原有分布且误码率更优。 |
| B077 | 2023-09 | Hai Xia Liu | **[Holographic Tensor Metasurface for Simultaneous Wireless Powers and Information Transmissions Using Polarization Diversity](https://doi.org/10.1002/adfm.202307806)** | Adv. Funct. Mater. | 微波 | 广义无衍射光束 | 核心 | 提出全息张量超表面与高隔离双偏振接收超表面，分别调控两种偏振的无衍射贝塞尔光束，实现障碍环境下高功率传输效率的无线信息与能量同传（SWIPT）。 |
| B078 | 2023-10 | Innem V.A.K. Reddy | **[Ultrabroadband terahertz-band communications with self-healing bessel beams](https://doi.org/10.1038/s44172-023-00118-8)** | Commun. Eng. | 太赫兹 / 亚太赫兹 | 零阶贝塞尔 | 核心 | 比较携带信息的贝塞尔光束与高斯光束在有无遮挡时的传输性能，提出用可重构智能表面构造太赫兹贝塞尔光束，并给出量化非理想贝塞尔光束质量与自愈能力的指标。 |
| B081 | 2024-04 | Santi C. Pavone | **[Near-Field Power Efficiency Maximization of a Bessel-Shaped Beam Through Planar Layered Media](https://doi.org/10.1109/tap.2024.3367411)** | IEEE Trans. Antennas Propag. | 不限频段（理论） | 零阶贝塞尔 | 核心 | 提出适用于近场菲涅尔区的谱图优值，用于量化 Bessel 形波束穿过任意平面多层介质时可有效传输的功率，并预测使传输与无线传能效率最大化的轴锥角。 |
| B083 | 2024-06 | Arjun Singh | **[Wavefront Engineering: Realizing Efficient Terahertz Band Communications in 6G and Beyond](https://doi.org/10.1109/mwc.019.2200583)** | IEEE Wireless Commun. | 太赫兹 / 亚太赫兹 | 通用 / 其他波束 | 关联 | 阐述为何毫米波技术难以直接移植到太赫兹频段，系统讨论面向 6G 的波前工程（贝塞尔光束、波前跳跃等）在近场太赫兹通信中的机遇与实现路线。 |
| B085 | 2024-08 | Duschia Bodet | **[Sub-terahertz near field channel measurements and analysis with beamforming and Bessel beams](https://doi.org/10.1038/s41598-024-70542-z)** | Sci. Rep. | 太赫兹 / 亚太赫兹 | 零阶贝塞尔 | 核心 | 在 100–300 GHz 开展近场信道测量，对比常规波束赋形与贝塞尔光束的近场传播特性，指出经典远场路径损耗模型在近场失效，并为近场信道建模提供实测依据。 |
| B087 | 2024-12 | Hossein Amininasab | **[Analytical Modeling of Bessel Beam Propagation through Obstacles in 6G sub-THz Systems](https://doi.org/10.1109/GCWkshp64532.2024.11099618)** | IEEE GLOBECOM Wkshps 2024 | 太赫兹 / 亚太赫兹 | 零阶贝塞尔 | 核心 | 基于 Lorentz–Mie 散射理论建立贝塞尔光束经人体遮挡后的散射场与总电场解析模型，填补 6G sub-THz 系统人体遮挡场景下贝塞尔光束传播建模的空白。 |
| B089 | 2025-01 | Arjun Singh | **[Near-Field Terahertz Communications for 6G and Beyond: From concepts to realizations](https://doi.org/10.1109/msp.2024.3496395)** | IEEE Signal Process. Mag. | 太赫兹 / 亚太赫兹 | 通用 / 其他波束 | 关联 | 综述 6G 及未来近场太赫兹通信从概念到实现的进展，强调高增益天线带来“大规模近场”效应，并讨论贝塞尔光束等波前工程方法在物理层设计中的作用。 |
| B090 | 2025-03 | Francesca Benassi | **[TE-Polarized Bessel-Beam Launchers for Wireless Power Transfer at Millimeter Waves: Theory, Design, and Experimental Validation](https://doi.org/10.1109/tmtt.2024.3465011)** | IEEE Trans. Microwave Theory Tech. | 毫米波 | 零阶贝塞尔 | 核心 | 提出并实验验证 30 GHz TE 偏振贝塞尔光束发射器：四径向缝隙圆阵与单端口曲折微带馈电网络激励纯 TE 漏模，两发射器构成无线传能链路，无衍射距离约 30 mm。 |
| B092 | 2025-05 | Vitaly Petrov | **[Wavefront Hopping for Physical Layer Security in 6G and Beyond Near-Field THz Communications](https://doi.org/10.1109/tcomm.2024.3484937)** | IEEE Trans. Commun. | 太赫兹 / 亚太赫兹 | 通用 / 其他波束 | 核心 | 提出面向近场太赫兹通信物理层安全的“波前跳变”方案，利用贝塞尔光束与艾里光束在近场的传播特性在单波束/多波束间切换，并建立性能与保密性的评估框架。 |
| B093 | 2025-05 | Ruixuan Wang | **[Integrated sensing and communication system based on a photonic integrated broadband multi-beamformer](https://doi.org/10.1364/OE.555053)** | Opt. Express | 微波 | 通用 / 其他波束 | 关联 | 提出基于光子集成宽带多波束形成器（光控真时延 Blass 矩阵）的通感一体化系统，在 Ku 波段同时合成五个无斜视波束，实验实现 1 GHz 带宽微波成像与 2.4 Gbps 无线通信。 |
| B094 | 2025-11 | Fan Zhang | **[Near-Field ISAC for THz Wireless Systems](https://doi.org/10.1109/MNET.2025.3598827)** | IEEE Netw. | 太赫兹 / 亚太赫兹 | 通用 / 其他波束 | 关联 | 综述太赫兹近场通感一体化：剖析近场传播三大特征（球面波、波束斜视、角度-距离耦合），回顾基于波数域的近场感知与利用波束斜视的 ISAC 资源分配框架，并展望开放方向。 |
| B096 | 2026 | Poorya Mollahosseini | **[When Electromagnetics Meets Optimization: Robust Near-Field Beamforming Under User Location Uncertainty](https://doi.org/10.1109/TWC.2026.3738274)** | IEEE Trans. Wireless Commun. | 太赫兹 / 亚太赫兹 | 零阶贝塞尔 | 核心 | 面向用户位置不确定性提出两类近场鲁棒波束设计：物理启发的闭式设计（将贝塞尔波束扩展到与线状不确定性区域对齐，并设计焦曲线贴合弯曲不确定性区域的波束）与基于特征值/黎曼梯度上升的优化框架，并在 120 GHz 透射超表面平台实测验证。 |
| B097 | 2026 | Yajun Zhao | **[RIS-Enabled UAV Communications and Sensing: Opportunities, Challenges, and Key Technologies](https://doi.org/10.1109/TCCN.2026.3657121)** | IEEE Trans. Cogn. Commun. Netw. | 多频段 / 跨频段 | 通用 / 其他波束 | 关联 | 综述面向无人机通信与感知的 RIS 使能网络：分析双层异构覆盖拓扑、RIS 关键设计（波束类型、天线倾角、信道估计、波束跟踪）及外场实测，强调工程实现与标准化。 |
| B098 | 2026 | Sota Uchimura | **[Optimization and Characterization of Near-Field Beams With Uniform Linear Arrays](https://doi.org/10.1109/TWC.2025.3627599)** | IEEE Trans. Wireless Commun. | 不限频段（理论） | 零阶贝塞尔 | 核心 | 推导均匀线阵（ULA）产生贝塞尔波束与弯曲波束的闭式相位分布，揭示最大扫描角与传播距离及空间采样定理约束；并用拉格朗日方法设计绕过障碍物的弯曲波束轨迹，系统比较多类近场波束的统计特性。 |
| B099 | 2026 | Sota Uchimura | **[Optimal Wavefronts for Maximum Ratio Transmissions Under Path Blockage Effects](https://doi.org/10.1109/TWC.2026.3658566)** | IEEE Trans. Wireless Commun. | 不限频段（理论） | 通用 / 其他波束 | 核心 | 基于一致性绕射理论（UTD）建立含障碍物的确定性近场信道模型，求解全数字与模拟阵列下最大化目标点功率密度的线性预编码，揭示最优波前随遮挡情形而变化、以及传统无遮挡模型不足以优化受遮挡近场系统。 |
| B100 | 2026 | Sota Uchimura | **[Wavefront Engineering in Array Signal Processing for Terahertz Communications](https://doi.org/10.1109/MWC.2026.3734921)** | IEEE Wireless Commun. | 太赫兹 / 亚太赫兹 | 通用 / 其他波束 | 关联 | 阐述如何将波前工程引入太赫兹阵列信号处理：回顾波束赋形物理与信号处理视角，在含周围散射体的信道下优化波前并比较波前工程与纯优化波束成形器，指出仅靠球面波假设在 THz 频段并不充分。 |
| B101 | 2026-01 | Sai Pavan Deram | **[Compressed Sensing-Driven Near-Field Localization Exploiting Array of Subarrays](https://doi.org/10.48550/ARXIV.2601.21481)** | arXiv | 毫米波 | 通用 / 其他波束 | 关联 | 提出两阶段稀疏恢复算法 SHARE：先用子阵做无模糊粗角度估计消除栅瓣模糊，再用完整稀疏孔径做局部联合角度-距离搜索，在 60.48 GHz 下达到甚至超过全数字 2D-MUSIC 的近场定位精度。 |
| B103 | 2026-05 | Mingxiang Li | **[Beam manipulation for terahertz communications](https://doi.org/10.1038/s44172-026-00676-7)** | Commun. Eng. | 太赫兹 / 亚太赫兹 | 通用 / 其他波束 | 关联 | 综述太赫兹通信中的波束操控：从高增益定向波束到近场波束聚焦（含贝塞尔等无衍射波束），讨论动态波束操控在 0.1–10 THz 通信中的关键作用、实现路径与挑战。 |
| B104 | 2026-06 | Luca del Biondo | **[Efficient Wireless Near-Field Links Between Bessel-Beam Launchers](https://doi.org/10.1109/OJAP.2025.3558890)** | IEEE Open J. Antennas Propag. | 毫米波 | 零阶贝塞尔 | 核心 | 系统分析两类贝塞尔光束发射器（紧凑谐振腔与部分开放径向波导）之间的毫米波近场链路效率：同类发射器存在最优距离；当缩小一侧器件尺寸时，用紧凑谐振腔替代开放径向波导可在特定工作点显著提升链路效率。 |
| B105 | 2026-07 | Aditya Jolly | **[Bessel Beam Optimization for Near-Field THz Communications under UE Location Uncertainty](https://doi.org/10.48550/arXiv.2607.07069)** | arXiv | 太赫兹 / 亚太赫兹 | 零阶贝塞尔 | 核心 | 研究 UE 位置不确定条件下仅相位贝塞尔类近场波束的“锥角”优化：以频谱效率最大化为目标，对确定性位置、高斯误差与均匀误差分别给出低复杂度闭式近似，与穷举搜索差距 <0.1%，复杂度可降至 O(1)。 |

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

1. **收录范围**：以贝塞尔波束 / 无衍射波束为研究对象或关键候选方案的公开文献，来源为 Zotero 分类「Bessel Beam」（含三个子分类：Nondiffracting Beam Theory、Bessel Beam Generation & Devices、Near-Field & THz Applications）及其时间跨度内的补充条目；应用轨除近场 / 太赫兹通信、无线传能与通感定位外，也收录自由空间光通信、光操控、成像与激光加工等代表性工作；另收入少量把贝塞尔光束作为候选方案、对比基线或综述背景的**关联文献**（12 篇）。
2. **轨道归属**：每条文献只归入一个轨道（无衍射理论 / 产生与器件 / 应用与系统），按其主要贡献内容判定，而非机械沿用 Zotero 子分类——例如冻结波理论文献归入无衍射理论、面向链路的贝塞尔发射器分析归入应用、经典综述按学科归入理论或应用。
3. **编号规则**：B001–B105 按发表时间从旧到新连续编号（同日保留 Zotero 原始顺序）；每条记录的 `zotero_key` 可回查 Zotero 条目，`code` 与编号一一对应。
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
  title        = {Bessel Beam Index: Nondiffracting Theory, Generation and Applications},
  year         = {2026},
  howpublished = {\url{https://github.com/SJTU-WirelessAI-Lab/Bessel-Beam-Index}},
  note         = {SJTU Wireless AI Lab; data licensed under CC BY 4.0}
}
```

建议署名格式：

> 数据来源：Jianhua Mo, SJTU Wireless AI Lab, *Bessel Beam Index: Nondiffracting Theory, Generation and Applications* (2026), https://github.com/SJTU-WirelessAI-Lab/Bessel-Beam-Index ，许可 CC BY 4.0。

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
