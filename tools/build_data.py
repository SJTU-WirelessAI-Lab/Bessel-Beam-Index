#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/build_data.py
===================
合并两层数据源，生成站点与 README 的唯一数据文件 data/beams.json：

    data/zotero_raw.json    Zotero 原始元数据（tools/fetch_zotero.py 生成，只读）
  + data/annotations.json  人工标注层（轨道、频段、光束类型、方法、特性、应用、核心贡献……）
  + data/i18n/labels.json  枚举字段的中英标签
  -> data/beams.json

同时做一致性校验：标注键必须与 Zotero 条目一一对应；所有枚举取值、单位、国家必须有中英标签；
每条至少 1 个方法标签与 1 个应用标签；编号按时间从旧到新三位补零（B001 最早）。

用法：
    python tools/build_data.py
"""
import json
import os
import re
import sys
from collections import Counter, OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

ENUMS = {
    "track": ["theory", "generation", "applications"],
    "relevance": ["core", "context"],
    "doc_type": ["article", "review", "conference", "preprint"],
    "band": ["optical", "thz", "mmwave", "microwave", "multi", "general"],
    "beam_type": ["bessel0", "bessel_high", "quasi", "frozen", "nondiffracting", "focused", "general"],
}
MULTI = {
    "methods": ["theory", "optimization", "axicon", "metasurface", "leakywave", "array", "lens_pss", "experiment"],
    "features": ["nondiffracting", "selfhealing", "steering", "broadband", "uniform", "multibeam",
                 "polar", "highorder", "tunable", "shaping", "lowcost"],
    "apps": ["comm", "nearfield", "wpt", "isac", "localization", "ris", "imaging", "optical",
             "channel", "devices", "theory"],
}


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def norm_pages(p):
    if not p:
        return ""
    p = str(p).strip().replace("--", "–").replace(" - ", "–")
    p = re.sub(r"\s*[-–]\s*", "–", p)
    return p


def norm_date(raw_date, override):
    """返回 (date, year, month)。优先人工标注的规范化日期。"""
    d = (override or raw_date or "").strip()
    # 兜底解析 Zotero 的 "11/1999" / "1987-4-13" / "1998" 等写法
    m = re.match(r"^(\d{1,2})/(\d{4})$", d)
    if m:
        d = f"{m.group(2)}-{int(m.group(1)):02d}"
    parts = re.split(r"[-/]", d)
    if len(parts) == 3:
        d = f"{int(parts[0]):04d}-{int(parts[1]):02d}-{int(parts[2]):02d}"
    elif len(parts) == 2:
        d = f"{int(parts[0]):04d}-{int(parts[1]):02d}"
    elif len(parts) == 1 and len(parts[0]) == 4:
        d = parts[0]
    year = d[:4]
    month = d[:7] if len(d) >= 7 else year
    return d, year, month


def build_citation(venue, venue_type, volume, issue, pages, year):
    if venue_type == "preprint":
        return f"{venue}, {year}."
    bits = []
    if volume:
        bits.append(f"vol. {volume}")
    if issue:
        bits.append(f"no. {issue}")
    if pages:
        bits.append(f"pp. {pages}")
    tail = ", ".join(bits)
    return f"{venue}, {tail}, {year}." if tail else f"{venue}, {year}."


def main():
    raw = load("zotero_raw.json")
    ann = load("annotations.json")
    labels = load("i18n/labels.json")
    ann = {k: v for k, v in ann.items() if not k.startswith("_")}

    errors = []
    raw_keys = [it["key"] for it in raw["items"]]
    missing = sorted(set(raw_keys) - set(ann))
    extra = sorted(set(ann) - set(raw_keys))
    if missing:
        errors.append(f"Zotero 条目缺少标注: {missing}")
    if extra:
        errors.append(f"标注中存在 Zotero 没有的条目: {extra}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        sys.exit(1)

    # 按日期排序（同日保持 Zotero 原始顺序），再赋编码
    order = {k: i for i, k in enumerate(raw_keys)}
    dated = []
    for it in raw["items"]:
        a = ann[it["key"]]
        date, year, month = norm_date(it.get("date"), a.get("date"))
        dated.append((date, order[it["key"]], it, a, year, month))
    dated.sort(key=lambda t: (t[0], t[1]))

    records = []
    for idx, (date, _, it, a, year, month) in enumerate(dated, 1):
        key = it["key"]
        # ---- 枚举校验
        for field, allowed in ENUMS.items():
            if a.get(field) not in allowed:
                errors.append(f"{key}: {field}={a.get(field)!r} 不在 {allowed}")
            if a.get(field) not in labels.get(field, {}):
                errors.append(f"{key}: {field}={a.get(field)!r} 缺少 i18n 标签")
        for field, allowed in MULTI.items():
            vals = a.get(field) or []
            if not vals and field != "features":
                errors.append(f"{key}: {field} 为空（至少给 1 个标签）")
            for v in vals:
                if v not in allowed:
                    errors.append(f"{key}: {field} 取值 {v!r} 不在 {allowed}")
                if v not in labels.get(field, {}):
                    errors.append(f"{key}: {field}={v!r} 缺少 i18n 标签")
            if len(set(vals)) != len(vals):
                errors.append(f"{key}: {field} 有重复标签")
        org, country = a.get("org", ""), a.get("country", "")
        if org not in labels.get("org", {}):
            errors.append(f"{key}: org={org!r} 缺少英文名（data/i18n/labels.json → org）")
        if country not in labels.get("country", {}):
            errors.append(f"{key}: country={country!r} 缺少英文名（data/i18n/labels.json → country）")
        if not a.get("contribution"):
            errors.append(f"{key}: 缺少 contribution")
        if not a.get("contribution_en"):
            errors.append(f"{key}: 缺少 contribution_en")
        if not a.get("highlight"):
            errors.append(f"{key}: 缺少 highlight")
        if not a.get("highlight_en"):
            errors.append(f"{key}: 缺少 highlight_en")

        # ---- 字段合并（标注层可覆盖 Zotero 原始字段）
        doi = (a["doi"] if "doi" in a else (it.get("doi") or "")).strip()
        if "url" in a:
            url = a["url"]
        elif doi:
            url = "https://doi.org/" + doi
        else:
            url = it.get("url") or ""
        venue = a.get("venue") or it.get("publication") or ""
        venue_short = a.get("venue_short") or venue
        venue_type = a.get("venue_type") or (
            "preprint" if it["itemType"] == "preprint" else
            "conference" if it["itemType"] == "conferencePaper" else "journal"
        )
        volume = a.get("volume", it.get("volume")) or ""
        issue = a.get("issue", it.get("issue")) or ""
        pages = norm_pages(a.get("pages", it.get("pages")))
        creators = it.get("creators") or []
        rec = OrderedDict()
        rec["code"] = f"B{idx:03d}"
        rec["zotero_key"] = key
        rec["title"] = it["title"].strip()
        rec["authors"] = ", ".join(creators)
        rec["first_author"] = creators[0] if creators else ""
        rec["author_count"] = len(creators)
        rec["date"] = date
        rec["year"] = int(year)
        rec["month"] = month
        rec["venue"] = venue
        rec["venue_short"] = venue_short
        rec["venue_type"] = venue_type
        rec["doc_type"] = a["doc_type"]
        rec["volume"] = volume
        rec["issue"] = issue
        rec["pages"] = pages
        rec["doi"] = doi
        rec["url"] = url
        rec["citation"] = build_citation(venue, venue_type, volume, issue, pages, year)
        rec["track"] = a["track"]
        rec["relevance"] = a["relevance"]
        rec["band"] = a["band"]
        rec["beam_type"] = a["beam_type"]
        rec["methods"] = a["methods"]
        rec["features"] = a["features"]
        rec["apps"] = a["apps"]
        rec["contribution"] = a["contribution"].strip()
        rec["contribution_en"] = a["contribution_en"].strip()
        rec["highlight"] = (a.get("highlight") or "").strip()
        rec["highlight_en"] = (a.get("highlight_en") or "").strip()
        rec["org"] = a["org"]
        rec["country"] = a["country"]
        rec["affiliation"] = a["affiliation"]
        records.append(rec)

    if errors:
        print("数据校验失败：", file=sys.stderr)
        print("\n".join("  - " + e for e in errors), file=sys.stderr)
        sys.exit(1)

    track_c = Counter(r["track"] for r in records)
    rel_c = Counter(r["relevance"] for r in records)
    meta = OrderedDict([
        ("title", "贝塞尔波束索引"),
        ("subtitle", "Bessel Beam Index"),
        ("description", "贝塞尔波束（Bessel beam）研究索引：汇编无衍射理论、产生器件与近场/太赫兹应用三条路线，统一给出年份、出处、频段、光束类型、产生方法、关键特性、应用与核心贡献。"),
        ("total", len(records)),
        ("tracks", {k: track_c.get(k, 0) for k in ENUMS["track"]}),
        ("relevance", {k: rel_c.get(k, 0) for k in ENUMS["relevance"]}),
        ("first_year", min(r["year"] for r in records)),
        ("last_year", max(r["year"] for r in records)),
        ("first_month", min(r["date"] for r in records)),
        ("last_month", max(r["date"] for r in records)),
        ("org_count", len({r["org"] for r in records})),
        ("country_count", len({r["country"] for r in records})),
        ("venue_count", len({r["venue_short"] for r in records})),
        ("zotero_collection", raw.get("root_collection", {})),
        ("generated_by", "tools/build_data.py"),
    ])

    out = OrderedDict([("meta", meta), ("records", records)])
    path = os.path.join(DATA, "beams.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"[ok] {len(records)} records -> data/beams.json")
    print(f"     tracks: {dict(track_c)}  relevance: {dict(rel_c)}")
    print(f"     span: {meta['first_month']} – {meta['last_month']}  orgs: {meta['org_count']}  countries: {meta['country_count']}")


if __name__ == "__main__":
    main()
