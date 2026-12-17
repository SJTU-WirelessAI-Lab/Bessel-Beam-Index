#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/fetch_zotero.py
=====================
从本机 Zotero 桌面端（本地 HTTP API）抓取 "Bessel Beam" 分类（含全部子分类）的文献元数据，
写入 data/zotero_raw.json，作为 data/annotations.json 人工标注的原始底稿。

前置条件
--------
- Zotero 7/8 正在运行，且已在 设置 → 高级 中启用「允许其他应用程序与本机 Zotero 通信」
  （extensions.zotero.httpServer.localAPI.enabled = true，默认端口 23119）。
- 仅只读访问，不修改 Zotero 库。

用法
----
    python tools/fetch_zotero.py                 # 默认抓取 JDBYH68J（Bessel Beam）
    python tools/fetch_zotero.py --root JDBYH68J --out data/zotero_raw.json
"""
import argparse
import json
import os
import sys
import urllib.request

API = "http://127.0.0.1:23119/api/users/0"
DEFAULT_ROOT = "JDBYH68J"  # Zotero 分类 "Bessel Beam"


def get(path):
    req = urllib.request.Request(API + path, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def walk_collections(root):
    """返回 (key -> name, children map)"""
    cols, start, page_size = [], 0, 100
    while True:
        page = get(f"/collections?limit={page_size}&start={start}&format=json")
        cols.extend(page)
        if len(page) < page_size:
            break
        start += page_size
    names, children = {}, {}
    for c in cols:
        d = c["data"]
        names[c["key"]] = d.get("name", "")
        children.setdefault(d.get("parentCollection") or "", []).append(c["key"])
    # 只保留 root 及其后代
    out_names, out_children = {}, {}
    stack = [root]
    seen = set()
    while stack:
        k = stack.pop()
        if k in seen:
            continue
        seen.add(k)
        out_names[k] = names.get(k, "")
        for ch in children.get(k, []):
            out_children.setdefault(k, []).append(ch)
            stack.append(ch)
    return out_names, out_children


def fetch_items(root):
    names, children = walk_collections(root)
    rows = {}
    for ck in names:
        # 分页抓取：单次最多返回 100 条（PAGE），集合超过 100 条时继续翻页
        items, start, page_size = [], 0, 100
        try:
            while True:
                page = get(f"/collections/{ck}/items?limit={page_size}&start={start}&format=json")
                items.extend(page)
                if len(page) < page_size:
                    break
                start += page_size
        except Exception as e:  # noqa: BLE001
            print(f"[warn] collection {ck}: {e}", file=sys.stderr)
            continue
        for it in items:
            d = it["data"]
            if d["itemType"] in ("attachment", "note", "annotation"):
                continue
            key = it["key"]
            if key not in rows:
                rows[key] = {
                    "key": key,
                    "itemType": d.get("itemType", ""),
                    "title": d.get("title", ""),
                    "creators": [
                        (c.get("firstName", "") + " " + c.get("lastName", "")).strip()
                        or c.get("name", "")
                        for c in d.get("creators", [])
                    ],
                    "date": d.get("date", ""),
                    "publication": d.get("publicationTitle")
                    or d.get("proceedingsTitle")
                    or d.get("repository")
                    or d.get("publisher")
                    or "",
                    "volume": d.get("volume"),
                    "issue": d.get("issue"),
                    "pages": d.get("pages"),
                    "doi": d.get("DOI"),
                    "url": d.get("url"),
                    "abstract": d.get("abstractNote", ""),
                    "tags": [t.get("tag", "") for t in d.get("tags", [])],
                    "zotero_collection": names[ck],
                }
    return rows, names


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=DEFAULT_ROOT)
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..", "data", "zotero_raw.json"))
    args = ap.parse_args()

    rows, names = fetch_items(args.root)
    out = {
        "source": "Zotero local API (http://127.0.0.1:23119)",
        "root_collection": {"key": args.root, "name": names.get(args.root, "")},
        "collections": names,
        "count": len(rows),
        "items": sorted(rows.values(), key=lambda r: (r["date"] or "9999", r["key"])),
    }
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(f"[ok] {len(rows)} items -> {os.path.normpath(args.out)}")


if __name__ == "__main__":
    main()
