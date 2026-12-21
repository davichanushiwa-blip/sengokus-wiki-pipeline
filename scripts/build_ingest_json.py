#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 10 篇 wiki MDX 转成 ushiwa.jp ingest API 的 JSON payload。
输出：scripts/ingest-batch.json  与  scripts/ingest-articles/<slug>.json
"""
import os, re, glob, json

import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "pilgrimage-articles")
OUTDIR = os.path.join(ROOT, "scripts", "ingest-articles")
os.makedirs(OUTDIR, exist_ok=True)

# 实地走访=6；若想改到「名城・城郭」=3，改这里
CATEGORY_ID = 6
WIKI = "https://wiki.sengokus.jp"


def parse_mdx(path):
    s = open(path, encoding="utf-8").read()
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", s, re.S)
    fm, body = {}, m.group(2)
    key = None
    for line in m.group(1).splitlines():
        item = re.match(r"^\s+-\s+(.*)$", line)
        if item and key:
            fm.setdefault(key, [])
            if isinstance(fm[key], list):
                fm[key].append(item.group(1).strip())
            continue
        kv = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$", line)
        if kv:
            key, val = kv.group(1), kv.group(2).strip()
            fm[key] = [] if val == "" else val.strip('"').strip("'")
    return fm, body.strip()


def build(fm, body):
    cover = fm.get("coverImage", "")
    cover_url = (WIKI + cover) if cover.startswith("/") else cover
    tags = fm.get("tags", [])
    if isinstance(tags, list):
        tags = ",".join(tags)
    html = markdown.markdown(body, extensions=["tables", "fenced_code"])
    article = {
        "title": fm.get("title", ""),
        "slug": fm.get("slug", ""),
        "summary": fm.get("metaDescription", ""),
        "contentHtml": html,
        "coverUrl": cover_url,
        "categoryId": CATEGORY_ID,
        "tags": tags,
        "seoTitle": fm.get("metaTitle", ""),
        "seoKeywords": fm.get("metaKeywords", ""),
        "seoDesc": fm.get("metaDescription", ""),
        "sourceUrl": "https://ushiwa.jp/",
        "sourceName": "戰國魂攻城団・戰國名城巡禮",
    }
    return {"article": article, "publish": False}


def main():
    files = sorted(glob.glob(os.path.join(SRC, "pilgrimage-ep*.mdx")))
    batch = []
    for f in files:
        fm, body = parse_mdx(f)
        payload = build(fm, body)
        slug = fm.get("slug", os.path.basename(f))
        json.dump(payload, open(os.path.join(OUTDIR, slug + ".json"), "w", encoding="utf-8"),
                  ensure_ascii=False, indent=2)
        batch.append(payload)
        print(f"{slug}: {payload['article']['title']}")
    json.dump(batch, open(os.path.join(ROOT, "scripts", "ingest-batch.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    print(f"\n共 {len(batch)} 篇 -> scripts/ingest-batch.json + scripts/ingest-articles/")


if __name__ == "__main__":
    main()
