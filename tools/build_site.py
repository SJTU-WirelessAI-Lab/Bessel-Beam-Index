#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/build_site.py
===================
读取 data/beams.json + data/i18n/{labels,abbr}.json，生成：

    assets/data.js   前端数据（window.BB_DATA / window.BB_I18N / window.BB_ABBR）
    README.md        中文 README（统计表 + 三条路线全表）
    README.en.md     英文 README（与中文版同源，数值完全一致）

用法：
    python tools/build_site.py
"""
import json
import os
import sys
from collections import Counter, OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

TRACK_ORDER = ["theory", "generation", "applications"]
BAND_ORDER = ["thz", "optical", "mmwave", "microwave", "multi", "general"]
BEAM_ORDER = ["bessel0", "quasi", "bessel_high", "frozen", "nondiffracting", "focused", "general"]
DOC_ORDER = ["article", "review", "conference", "preprint"]
REL_ORDER = ["core", "context"]
DECADE_ORDER = ["1980", "1990", "2000", "2010", "2020"]


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def esc(s):
    return str(s if s is not None else "").replace("|", "\\|").replace("\n", " ").strip()


def pct(n, total):
    return f"{round(n / total * 100)}%"


def main():
    d = load(os.path.join(DATA, "beams.json"))
    labels = load(os.path.join(DATA, "i18n", "labels.json"))
    abbr = load(os.path.join(DATA, "i18n", "abbr.json"))
    recs, meta = d["records"], d["meta"]
    total = len(recs)

    # ------------------------------------------------------------ assets/data.js
    js = (
        "/* 自动生成：python tools/build_site.py（来源 data/beams.json + data/i18n/*.json）。请勿手改。 */\n"
        "window.BB_DATA = " + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + ";\n"
        "window.BB_I18N = " + json.dumps(labels, ensure_ascii=False, separators=(",", ":")) + ";\n"
        "window.BB_ABBR = " + json.dumps(abbr, ensure_ascii=False, separators=(",", ":")) + ";\n"
    )
    with open(os.path.join(ROOT, "assets", "data.js"), "w", encoding="utf-8") as f:
        f.write(js)

    # ------------------------------------------------------------ 统计工具
    def z(field, v):
        return labels.get(field, {}).get(v, [v, v])[0]

    def e(field, v):
        return labels.get(field, {}).get(v, [v, v])[1]

    def zorg(v):
        return v

    def eorg(v):
        return labels["org"].get(v, v)

    def zctry(v):
        return v

    def ectry(v):
        return labels["country"].get(v, v)

    def cnt_single(field, order=None):
        c = Counter(r[field] for r in recs)
        keys = order if order else sorted(c, key=lambda k: (-c[k], k))
        return [(k, c.get(k, 0)) for k in keys if c.get(k, 0) > 0]

    def cnt_multi(field):
        c = Counter()
        for r in recs:
            for v in r[field]:
                c[v] += 1
        return sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))

    track_c = Counter(r["track"] for r in recs)
    rel_c = Counter(r["relevance"] for r in recs)
    band_c = Counter(r["band"] for r in recs)
    late = sum(1 for r in recs if r["year"] >= 2020)
    thz_mm = band_c.get("thz", 0) + band_c.get("mmwave", 0)
    meth_c = cnt_multi("methods")

    # ------------------------------------------------------------ README 生成
    def make_readme(lang):
        zh = lang == "zh"
        L = (lambda field, v: z(field, v)) if zh else (lambda field, v: e(field, v))
        ORG = zorg if zh else eorg
        CTRY = zctry if zh else ectry
        C = (lambda r, k: r[k]) if zh else (lambda r, k: r.get(k + "_en") or r[k])
        out = []
        A = out.append

        title = "贝塞尔波束索引 · Bessel Beam Index" if zh else "Bessel Beam Index · Nondiffracting Theory, Generation & Applications"
        A(f"# {title}\n")
        if zh:
            A("> [!IMPORTANT]")
            A("> 🌐 **在线浏览**")
            A("> **[sjtu-wirelessai-lab.github.io/Bessel-Beam-Index](https://sjtu-wirelessai-lab.github.io/Bessel-Beam-Index/)**")
            A("> 可搜索、可筛选、可排序，含三条路线的对比矩阵与分布统计，右上角可切换中文 / English；下文 Markdown 表格为静态版本。\n")
            A("**中文** ｜ [English](README.en.md)\n")
            A("面向**贝塞尔波束（Bessel beam）与无衍射波束**研究的结构化索引：汇编从 1954 年 McLeod 提出轴锥、1987 年 Durnin 给出无衍射光束严格解到 2026 年最新工作的 **"
              f"{total} 篇**公开文献，按**无衍射理论、产生与器件、应用与系统**三条路线组织，"
              "应用覆盖近场 / 太赫兹通信、无线传能、通感一体化、定位、自由空间光通信、光操控、成像与激光加工；"
              "统一给出**发表年份、出处、工作频段、光束类型、产生手段、关键特性、应用方向、核心贡献与关键量化结果**，并附论文链接（DOI / arXiv）与第一作者单位。\n")
            A(f"> 📦 **结构化数据**：[data/beams.json](data/beams.json)（全量字段，可直接解析）")
            A("> ⚖️ **许可**：数据与文档 [CC BY 4.0](LICENSE)，站点代码 [MIT](LICENSE-CODE) —— 转载或再分发请保留署名\n")
            A(f"当前索引 **{total}** 篇文献、时间跨度 **{meta['first_month']} – {meta['last_month']}**（{meta['last_year'] - meta['first_year'] + 1} 年），"
              f"覆盖 **{meta['org_count']}** 家第一作者单位、**{meta['country_count']}** 个国家/地区。"
              f"按轨道分：无衍射理论 **{track_c.get('theory', 0)}** 篇、产生与器件 **{track_c.get('generation', 0)}** 篇、应用与系统 **{track_c.get('applications', 0)}** 篇；"
              f"按关联度分：核心文献 **{rel_c.get('core', 0)}** 篇、关联文献 **{rel_c.get('context', 0)}** 篇。\n")
            A("**时间与研究重心**：2020 年及以后发表 "
              f"**{late}** 篇（{pct(late, total)}），其中应用与系统 **{sum(1 for r in recs if r['year'] >= 2020 and r['track'] == 'applications')}** 篇；"
              f"1954 年 McLeod 的轴锥是器件前身，1987 年 Durnin 的两篇论文奠定无衍射理论，1988–1993 年出现轴锥 / 全息产生的早期工作。"
              f"**频段**：光学 {band_c.get('optical', 0)} 篇、太赫兹/亚太赫兹 {band_c.get('thz', 0)} 篇、毫米波 {band_c.get('mmwave', 0)} 篇（太赫兹与毫米波合计占 {pct(thz_mm, total)}）。"
              f"**实现手段**（多标签）：超表面 {dict(meth_c).get('metasurface', 0)} 篇、透镜/相位变换面 {dict(meth_c).get('lens_pss', 0)} 篇、"
              f"漏波结构 {dict(meth_c).get('leakywave', 0)} 篇、天线阵列 {dict(meth_c).get('array', 0)} 篇、轴锥/超轴锥 {dict(meth_c).get('axicon', 0)} 篇。\n")
            A("---\n")
            A("## 目录\n")
            A("- [概览](#概览)")
            A("- [分布](#分布)")
            A(f"- [无衍射理论（{track_c.get('theory', 0)}）](#无衍射理论{track_c.get('theory', 0)})")
            A(f"- [产生与器件（{track_c.get('generation', 0)}）](#产生与器件{track_c.get('generation', 0)})")
            A(f"- [应用与系统（{track_c.get('applications', 0)}）](#应用与系统{track_c.get('applications', 0)})")
            A("- [术语与缩写](#术语与缩写)")
            A("- [收录说明](#收录说明)")
            A("- [数据与复现](#数据与复现)")
            A("- [引用](#引用)")
            A("- [许可](#许可)\n")
            A("---\n")
            A("## 概览\n")
            A("| 轨道 | 条目数 | 占比 | 时间跨度 | 主要内容 |")
            A("|---|---|---|---|---|")
            track_desc = {
                "theory": "无衍射光束的严格解、自愈机制、时空无衍射波包与综述",
                "generation": "轴锥、超表面、漏波结构、天线阵列、透镜 / 相位变换面等发射器与器件",
                "applications": "近场 / 太赫兹通信、无线传能、通感一体化、定位与信道测量，以及自由空间光通信、光操控、成像与激光加工",
            }
            for t in TRACK_ORDER:
                rs = [r for r in recs if r["track"] == t]
                if not rs:
                    continue
                ys = sorted(r["date"] for r in rs)
                span = ys[0][:4] if ys[0][:4] == ys[-1][:4] else f"{ys[0][:4]}–{ys[-1][:4]}"
                A(f"| {L('track', t)} | {len(rs)} | {pct(len(rs), total)} | {span} | {track_desc[t]} |")
            A(f"| **合计** | **{total}** | **100%** | **{meta['first_year']}–{meta['last_year']}** | 编号 B001–B{total:03d} 按发表时间从旧到新连续编排 |\n")
            A("### 分布\n")
            A("单值维度按条目计数；多值维度（手段 / 特性 / 应用）按标签出现次数计数，同一条目可计入多个取值。\n")

            def dist_table(head_a, head_b, pairs, label_fn, n_multi=False):
                A(f"| {head_a} | 条目数 | 占比 |")
                A("|---|---|---|")
                base = sum(v for _, v in pairs) if n_multi else total
                for k, v in pairs:
                    A(f"| {label_fn(k)} | {v} | {pct(v, base)} |")
                A("")

            A("**研究轨道**\n")
            dist_table("轨道", "", [(t, track_c[t]) for t in TRACK_ORDER if track_c.get(t)], lambda k: L("track", k))
            A("**年代**\n")
            dec = Counter(str((r["year"] // 10) * 10) for r in recs)
            dist_table("年代", "", [(k, dec[k]) for k in DECADE_ORDER if dec.get(k)], lambda k: k + "s")
            A("**频段**\n")
            dist_table("频段", "", [(k, band_c[k]) for k in BAND_ORDER if band_c.get(k)], lambda k: L("band", k))
            A("**光束类型**\n")
            btype = Counter(r["beam_type"] for r in recs)
            dist_table("光束类型", "", [(k, btype[k]) for k in BEAM_ORDER if btype.get(k)], lambda k: L("beam_type", k))
            A("**产生 / 研究手段**（多标签）\n")
            dist_table("手段", "", cnt_multi("methods"), lambda k: L("methods", k), n_multi=True)
            A("**关键特性**（多标签）\n")
            dist_table("特性", "", cnt_multi("features"), lambda k: L("features", k), n_multi=True)
            A("**应用方向**（多标签）\n")
            dist_table("应用", "", cnt_multi("apps"), lambda k: L("apps", k), n_multi=True)
            A("**文献类型**\n")
            dtyp = Counter(r["doc_type"] for r in recs)
            dist_table("文献类型", "", [(k, dtyp[k]) for k in DOC_ORDER if dtyp.get(k)], lambda k: L("doc_type", k))
            A("**第一作者单位（≥2 篇）**\n")
            orgc = Counter(r["org"] for r in recs)
            top_orgs = [(k, v) for k, v in orgc.most_common() if v >= 2]
            A("| 单位 | 条目数 |")
            A("|---|---|")
            for k, v in top_orgs:
                A(f"| {ORG(k)} | {v} |")
            A("")
            A("**国家 / 地区**\n")
            ctryc = Counter(r["country"] for r in recs)
            A("| 国家 / 地区 | 条目数 | 占比 |")
            A("|---|---|---|")
            for k, v in ctryc.most_common():
                A(f"| {CTRY(k)} | {v} | {pct(v, total)} |")
            A("")
            A("---\n")
            for t in TRACK_ORDER:
                rs = [r for r in recs if r["track"] == t]
                A(f"## {L('track', t)}（{len(rs)}）\n")
                A(track_desc[t] + "。按发表时间从旧到新排列，与编号顺序一致。\n")
                A("| 编号 | 发布时间 | 第一作者 | 题名 | 出处 | 频段 | 光束类型 | 关联度 | 核心贡献 |")
                A("|---|---|---|---|---|---|---|---|---|")
                for r in rs:
                    ttl = f"**[{esc(r['title'])}]({r['url']})**" if r["url"] else f"**{esc(r['title'])}**"
                    A(f"| {r['code']} | {r['month']} | {esc(r['first_author'])} | {ttl} | {esc(r['venue_short'])} | "
                      f"{L('band', r['band'])} | {L('beam_type', r['beam_type'])} | {L('relevance', r['relevance'])} | {esc(C(r, 'contribution'))} |")
                A("")
            A("---\n")
            A("## 术语与缩写\n")
            A("| 缩写 / 术语 | 英文全称与中文释义 |")
            A("|---|---|")
            for a in abbr:
                A(f"| {esc(a['abbr'])} | {esc(a['zh'] if zh else a['en'])} |")
            A("")
            A("---\n")
            A("## 收录说明\n")
            A(f"1. **收录范围**：以贝塞尔波束 / 无衍射波束为研究对象或关键候选方案的公开文献，来源为 Zotero 分类「Bessel Beam」（含三个子分类：Nondiffracting Beam Theory、Bessel Beam Generation & Devices、Near-Field & THz Applications）及其时间跨度内的补充条目；应用轨除近场 / 太赫兹通信、无线传能与通感定位外，也收录自由空间光通信、光操控、成像与激光加工等代表性工作；另收入少量把贝塞尔光束作为候选方案、对比基线或综述背景的**关联文献**（{rel_c.get('context', 0)} 篇）。")
            A("2. **轨道归属**：每条文献只归入一个轨道（无衍射理论 / 产生与器件 / 应用与系统），按其主要贡献内容判定，而非机械沿用 Zotero 子分类——例如冻结波理论文献归入无衍射理论、面向链路的贝塞尔发射器分析归入应用、经典综述按学科归入理论或应用。")
            A(f"3. **编号规则**：B001–B{total:03d} 按发表时间从旧到新连续编号（同日保留 Zotero 原始顺序）；每条记录的 `zotero_key` 可回查 Zotero 条目，`code` 与编号一一对应。")
            A("4. **频段口径**：微波（<26.5 GHz）、毫米波（26.5–100 GHz）、太赫兹 / 亚太赫兹（≥100 GHz）、光学；论文同时覆盖两个以上频段的器件或综述记为「多频段 / 跨频段」，未指定载频的理论工作记为「不限频段（理论）」。例：Ka 波段 PSS 天线（26.5–30.5 GHz）归入毫米波，90 GHz 轴锥与 100 GHz 阵列实验归入毫米波 / 太赫兹。")
            A("5. **量化结果**：卡片与 README 中的频率、带宽、效率、视场角等数字均摘录自原文摘要或正文；「核心贡献」「关键结果」为整理者归纳，不是原文逐字翻译，英文版为对应意译。")
            A("6. **「—」** 表示原文未注明或不适用，不做补全或推断；仅有年份的条目（部分 2026 年在线发表论文）按年份显示并排在该年最前。\n")
            A("---\n")
            A("## 数据与复现\n")
            A("本仓库为静态站点，数据分两层：`data/zotero_raw.json` 是从 Zotero 分类抓取的原始元数据（题名、作者、出处、卷期页、DOI、摘要、标签），`data/annotations.json` 是人工标注层（轨道、关联度、频段、光束类型、手段、特性、应用、中英文核心贡献与关键结果、第一作者单位）。`tools/build_data.py` 合并并校验为 `data/beams.json`，`tools/build_site.py` 再生成前端数据与两版 README。\n")
            A("```bash")
            A("# 1.（可选，需本机 Zotero 运行并开启本地 API）从 Zotero 分类同步原始元数据")
            A("python tools/fetch_zotero.py            # -> data/zotero_raw.json")
            A("")
            A("# 2. 合并人工标注并校验（枚举取值、i18n 标签、必填字段）")
            A("python tools/build_data.py              # -> data/beams.json")
            A("")
            A("# 3. 生成前端数据与中英文 README")
            A("python tools/build_site.py              # -> assets/data.js + README.md + README.en.md")
            A("```\n")
            A("新增或修订条目的最小路径：在 `data/annotations.json` 中编辑对应 Zotero key 的对象（或新增一条），再依次执行第 2、3 步；若同时在 Zotero 中补充了文献，先执行第 1 步。`data/beams.json` 中每条记录的字段含义见「收录说明」。\n")
            A("---\n")
            A("## 引用\n")
            A("```bibtex")
            A("@misc{mo2026besselindex,")
            A("  author       = {Mo, Jianhua},")
            A("  title        = {Bessel Beam Index: Nondiffracting Theory, Generation and Applications},")
            A("  year         = {2026},")
            A("  howpublished = {\\url{https://github.com/SJTU-WirelessAI-Lab/Bessel-Beam-Index}},")
            A("  note         = {SJTU Wireless AI Lab; data licensed under CC BY 4.0}")
            A("}")
            A("```\n")
            A("建议署名格式：\n")
            A("> 数据来源：Jianhua Mo, SJTU Wireless AI Lab, *Bessel Beam Index: Nondiffracting Theory, Generation and Applications* (2026), https://github.com/SJTU-WirelessAI-Lab/Bessel-Beam-Index ，许可 CC BY 4.0。\n")
            A("---\n")
            A("## 许可\n")
            A("本仓库采用**数据与代码分离**的双许可：\n")
            A("| 范围 | 文件 | 许可 |")
            A("|---|---|---|")
            A("| 数据与文档 | `data/beams.json`、`data/annotations.json`、`data/i18n/*.json`、`assets/data.js`、`README.md`、`README.en.md` | CC BY 4.0 |")
            A("| 站点代码 | `index.html`、`assets/app.js`、`assets/style.css`、`tools/*.py` | MIT |\n")
            A("**CC BY 4.0** 允许复制、再分发、改编，并可用于商业目的，条件是**署名**（给出作者、来源链接与许可链接）并**注明是否作出修改**。**MIT** 允许在保留版权声明与许可声明的前提下自由使用、修改与再分发站点代码。\n")
            A("> 说明：条目中的论文题名、作者、出版信息等事实性内容，其权利仍归各原文作者与出版方；本许可仅覆盖本仓库自行整理的数据结构、字段取值、标注文字与代码；不随仓库分发任何论文原文。\n")
            A("---\n")
            A("© 2026 SJTU-WirelessAI-Lab · 维护者：莫建华（上海交通大学集成电路学院）· 数据截至 2026-12\n")
        else:
            A("> [!IMPORTANT]")
            A("> 🌐 **Browse online**")
            A("> **[sjtu-wirelessai-lab.github.io/Bessel-Beam-Index](https://sjtu-wirelessai-lab.github.io/Bessel-Beam-Index/)**")
            A("> Searchable, filterable and sortable, with a roadmap matrix and distribution charts for the three tracks; switch between Chinese / English at the top right. The Markdown tables below are a static mirror.\n")
            A("[中文](README.md) ｜ **English**\n")
            A("A structured index of research on **Bessel beams and nondiffracting waves**: "
              f"**{total} papers**, from McLeod's axicon (1954) and Durnin's exact nondiffracting solutions (1987) to the latest 2026 results, organised into three tracks — "
              "**nondiffracting theory, generation & devices, and applications & systems** (near-field / THz communications, wireless power transfer, ISAC, localization, free-space optical communications, optical manipulation, imaging and laser machining) — with "
              "**publication year, venue, operating band, beam type, generation method, key features, applications, a one-sentence contribution and a quantitative key result** for every record, plus a paper link (DOI / arXiv) and the first-author affiliation.\n")
            A("> 📦 **Structured data**: [data/beams.json](data/beams.json) (all fields, directly parseable)")
            A("> ⚖️ **License**: data and documentation [CC BY 4.0](LICENSE), site code [MIT](LICENSE-CODE) — keep attribution when reusing.\n")
            A(f"The index currently covers **{total}** papers from **{meta['first_month']} to {meta['last_month']}** ({meta['last_year'] - meta['first_year'] + 1} years), "
              f"**{meta['org_count']}** first-author organizations and **{meta['country_count']}** countries / regions. "
              f"By track: nondiffracting theory **{track_c.get('theory', 0)}**, generation & devices **{track_c.get('generation', 0)}**, applications & systems **{track_c.get('applications', 0)}**. "
              f"By relevance: **{rel_c.get('core', 0)}** core papers and **{rel_c.get('context', 0)}** context papers.\n")
            A(f"**Time and focus**: **{late}** papers ({pct(late, total)}) appeared in 2020 or later, of which "
              f"**{sum(1 for r in recs if r['year'] >= 2020 and r['track'] == 'applications')}** are in applications & systems; McLeod's axicon (1954) is the device precursor, Durnin's two papers (1987) founded nondiffracting theory, and the first axicon / holographic generation work appeared in 1988–1993. "
              f"**Band**: optical {band_c.get('optical', 0)}, THz / sub-THz {band_c.get('thz', 0)}, millimeter wave {band_c.get('mmwave', 0)} (THz and mmWave together {pct(thz_mm, total)}). "
              f"**Methods** (multi-label): metasurfaces {dict(meth_c).get('metasurface', 0)}, lenses / phase-shifting surfaces {dict(meth_c).get('lens_pss', 0)}, "
              f"leaky-wave structures {dict(meth_c).get('leakywave', 0)}, antenna arrays {dict(meth_c).get('array', 0)}, axicons / meta-axicons {dict(meth_c).get('axicon', 0)}.\n")
            A("---\n")
            A("## Contents\n")
            A("- [Overview](#overview)")
            A("- [Distributions](#distributions)")
            A(f"- [Nondiffracting theory ({track_c.get('theory', 0)})](#nondiffracting-theory-{track_c.get('theory', 0)})")
            A(f"- [Generation & devices ({track_c.get('generation', 0)})](#generation--devices-{track_c.get('generation', 0)})")
            A(f"- [Applications & systems ({track_c.get('applications', 0)})](#applications--systems-{track_c.get('applications', 0)})")
            A("- [Abbreviations](#abbreviations)")
            A("- [Scope and conventions](#scope-and-conventions)")
            A("- [Data and reproduction](#data-and-reproduction)")
            A("- [Citation](#citation)")
            A("- [License](#license)\n")
            A("---\n")
            A("## Overview\n")
            A("| Track | Papers | Share | Time span | Focus |")
            A("|---|---|---|---|---|")
            track_desc = {
                "theory": "Exact solutions, self-healing mechanisms, space–time nondiffracting wave packets and reviews",
                "generation": "Axicon, metasurface, leaky-wave, antenna-array, lens / phase-shifting-surface launchers and devices",
                "applications": "Near-field / THz communications, wireless power transfer, ISAC, localization and channel measurements, plus free-space optical communications, optical manipulation, imaging and laser machining",
            }
            for t in TRACK_ORDER:
                rs = [r for r in recs if r["track"] == t]
                if not rs:
                    continue
                ys = sorted(r["date"] for r in rs)
                span = ys[0][:4] if ys[0][:4] == ys[-1][:4] else f"{ys[0][:4]}–{ys[-1][:4]}"
                A(f"| {L('track', t)} | {len(rs)} | {pct(len(rs), total)} | {span} | {track_desc[t]} |")
            A(f"| **Total** | **{total}** | **100%** | **{meta['first_year']}–{meta['last_year']}** | IDs B001–B{total:03d}, chronological |\n")
            A("### Distributions\n")
            A("Single-valued dimensions count records; multi-valued dimensions (methods / features / applications) count label occurrences, so a record may count several times.\n")

            def dist_table(head_a, head_b, pairs, label_fn, n_multi=False):
                A(f"| {head_a} | Papers | Share |")
                A("|---|---|---|")
                base = sum(v for _, v in pairs) if n_multi else total
                for k, v in pairs:
                    A(f"| {label_fn(k)} | {v} | {pct(v, base)} |")
                A("")

            A("**Track**\n")
            dist_table("Track", "", [(t, track_c[t]) for t in TRACK_ORDER if track_c.get(t)], lambda k: L("track", k))
            A("**Decade**\n")
            dec = Counter(str((r["year"] // 10) * 10) for r in recs)
            dist_table("Decade", "", [(k, dec[k]) for k in DECADE_ORDER if dec.get(k)], lambda k: k + "s")
            A("**Band**\n")
            dist_table("Band", "", [(k, band_c[k]) for k in BAND_ORDER if band_c.get(k)], lambda k: L("band", k))
            A("**Beam type**\n")
            btype = Counter(r["beam_type"] for r in recs)
            dist_table("Beam type", "", [(k, btype[k]) for k in BEAM_ORDER if btype.get(k)], lambda k: L("beam_type", k))
            A("**Methods** (multi-label)\n")
            dist_table("Method", "", cnt_multi("methods"), lambda k: L("methods", k), n_multi=True)
            A("**Features** (multi-label)\n")
            dist_table("Feature", "", cnt_multi("features"), lambda k: L("features", k), n_multi=True)
            A("**Applications** (multi-label)\n")
            dist_table("Application", "", cnt_multi("apps"), lambda k: L("apps", k), n_multi=True)
            A("**Document type**\n")
            dtyp = Counter(r["doc_type"] for r in recs)
            dist_table("Document type", "", [(k, dtyp[k]) for k in DOC_ORDER if dtyp.get(k)], lambda k: L("doc_type", k))
            A("**First-author organizations (≥2 papers)**\n")
            orgc = Counter(r["org"] for r in recs)
            top_orgs = [(k, v) for k, v in orgc.most_common() if v >= 2]
            A("| Organization | Papers |")
            A("|---|---|")
            for k, v in top_orgs:
                A(f"| {ORG(k)} | {v} |")
            A("")
            A("**Country / region**\n")
            ctryc = Counter(r["country"] for r in recs)
            A("| Country / region | Papers | Share |")
            A("|---|---|---|")
            for k, v in ctryc.most_common():
                A(f"| {CTRY(k)} | {v} | {pct(v, total)} |")
            A("")
            A("---\n")
            for t in TRACK_ORDER:
                rs = [r for r in recs if r["track"] == t]
                A(f"## {L('track', t)} ({len(rs)})\n")
                A(track_desc[t].split(":")[0].capitalize() + ". Ordered by publication date, oldest first, matching the ID order.\n")
                A("| Code | Published | First author | Title | Venue | Band | Beam type | Relevance | Contribution |")
                A("|---|---|---|---|---|---|---|---|---|")
                for r in rs:
                    ttl = f"**[{esc(r['title'])}]({r['url']})**" if r["url"] else f"**{esc(r['title'])}**"
                    A(f"| {r['code']} | {r['month']} | {esc(r['first_author'])} | {ttl} | {esc(r['venue_short'])} | "
                      f"{L('band', r['band'])} | {L('beam_type', r['beam_type'])} | {L('relevance', r['relevance'])} | {esc(C(r, 'contribution'))} |")
                A("")
            A("---\n")
            A("## Abbreviations\n")
            A("| Abbreviation / term | Full name and explanation |")
            A("|---|---|")
            for a in abbr:
                A(f"| {esc(a['abbr'])} | {esc(a['en'])} |")
            A("")
            A("---\n")
            A("## Scope and conventions\n")
            A(f"1. **Scope**: public papers in which Bessel / nondiffracting beams are the research subject or a key candidate, drawn from the Zotero collection “Bessel Beam” (with three sub-collections: Nondiffracting Beam Theory, Bessel Beam Generation & Devices, Near-Field & THz Applications) and supplementary entries within the time span; the applications track also covers representative work on free-space optical communications, optical manipulation, imaging and laser machining, and {rel_c.get('context', 0)} context papers that use Bessel beams as a candidate, baseline or review background are included and marked as such.")
            A("2. **Track assignment**: each paper is assigned to exactly one track by its main contribution rather than mechanically following the Zotero sub-collection — e.g. Frozen-Wave theory papers go to nondiffracting theory, link-level analyses of Bessel launchers go to applications, and classic reviews go to theory or applications according to their discipline.")
            A(f"3. **Numbering**: B001–B{total:03d} are chronological (ties keep Zotero order); `zotero_key` links each record back to the Zotero item.")
            A("4. **Band convention**: microwave (<26.5 GHz), millimeter wave (26.5–100 GHz), THz / sub-THz (≥100 GHz), optical. Devices or reviews covering two or more bands are labelled multi-band; theory without a carrier frequency is band-agnostic. For example, Ka-band PSS antennas (26.5–30.5 GHz) are counted as millimeter wave; 90 GHz axicons and 100 GHz array experiments are millimeter wave / THz respectively.")
            A("5. **Quantitative results**: frequencies, bandwidths, efficiencies and fields of view are quoted from the abstracts or full texts; the contribution and key-result sentences are the maintainer's summaries, with the Chinese version as the original and English as its faithful paraphrase.")
            A("6. **“—”** means not stated or not applicable; a few 2026 online-first papers carry a year only and are listed first within that year.\n")
            A("---\n")
            A("## Data and reproduction\n")
            A("The repository is a static site with two data layers: `data/zotero_raw.json` holds raw metadata pulled from Zotero (title, authors, venue, volume / issue / pages, DOI, abstract, tags), and `data/annotations.json` is the curated layer (track, relevance, band, beam type, methods, features, applications, bilingual contribution and key result, first-author organization). `tools/build_data.py` merges and validates them into `data/beams.json`; `tools/build_site.py` generates the front-end data and both READMEs.\n")
            A("```bash")
            A("# 1. (optional; requires a running Zotero with the local API enabled) sync raw metadata")
            A("python tools/fetch_zotero.py            # -> data/zotero_raw.json")
            A("")
            A("# 2. merge curated annotations and validate")
            A("python tools/build_data.py              # -> data/beams.json")
            A("")
            A("# 3. regenerate front-end data and both READMEs")
            A("python tools/build_site.py              # -> assets/data.js + README.md + README.en.md")
            A("```\n")
            A("To add or fix an entry, edit its object in `data/annotations.json` (keyed by Zotero item key) and run steps 2 and 3; run step 1 first if the Zotero collection was updated.\n")
            A("---\n")
            A("## Citation\n")
            A("```bibtex")
            A("@misc{mo2026besselindex,")
            A("  author       = {Mo, Jianhua},")
            A("  title        = {Bessel Beam Index: Nondiffracting Theory, Generation and Applications},")
            A("  year         = {2026},")
            A("  howpublished = {\\url{https://github.com/SJTU-WirelessAI-Lab/Bessel-Beam-Index}},")
            A("  note         = {SJTU Wireless AI Lab; data licensed under CC BY 4.0}")
            A("}")
            A("```\n")
            A("> Suggested attribution: Jianhua Mo, SJTU Wireless AI Lab, *Bessel Beam Index: Nondiffracting Theory, Generation and Applications* (2026), https://github.com/SJTU-WirelessAI-Lab/Bessel-Beam-Index , CC BY 4.0.\n")
            A("---\n")
            A("## License\n")
            A("This repository uses a dual license separating data from code:\n")
            A("| Scope | Files | License |")
            A("|---|---|---|")
            A("| Data and documentation | `data/beams.json`, `data/annotations.json`, `data/i18n/*.json`, `assets/data.js`, `README.md`, `README.en.md` | CC BY 4.0 |")
            A("| Site code | `index.html`, `assets/app.js`, `assets/style.css`, `tools/*.py` | MIT |\n")
            A("**CC BY 4.0** permits copying, redistribution, adaptation and commercial use with **attribution** (author, source link and license link) and **an indication of changes**. **MIT** permits free use, modification and redistribution of the site code provided the copyright and permission notices are retained.\n")
            A("> Bibliographic facts (titles, authors, publication details) remain the property of the respective authors and publishers. The licenses cover only the structure, field values, annotations and code created in this repository; no paper PDFs are redistributed.\n")
            A("---\n")
            A("© 2026 SJTU-WirelessAI-Lab · Maintainer: Jianhua Mo (School of Integrated Circuits, Shanghai Jiao Tong University) · Data as of 2026-12\n")
        return "\n".join(out)

    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as f:
        f.write(make_readme("zh"))
    with open(os.path.join(ROOT, "README.en.md"), "w", encoding="utf-8") as f:
        f.write(make_readme("en"))

    print(f"[ok] assets/data.js, README.md, README.en.md generated ({total} records)")


if __name__ == "__main__":
    main()
