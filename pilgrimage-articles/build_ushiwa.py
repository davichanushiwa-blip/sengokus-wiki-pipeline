#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 10 篇 wiki MDX 转成 ushiwa.jp 手动上传用文件：
  - ushiwa-html/<slug>.html   独立文章页（完整 meta + JSON-LD + 正文）
  - ushiwa-md/<slug>.md       纯 Markdown 正文（含 frontmatter，贴 CMS 用）
  - 上传清单.md
"""
import os, re, glob, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "ushiwa-package")
os.makedirs(os.path.join(OUT, "html"), exist_ok=True)
os.makedirs(os.path.join(OUT, "md"), exist_ok=True)
os.makedirs(os.path.join(OUT, "covers"), exist_ok=True)

import markdown

# 封面本地副本（covers/ready 对应 slug 来自 build_pilgrimage META.cover）
COVER_MAP = {
 "pilgrimage-ep01-ueda-sanada":"castle-ueda",
 "pilgrimage-ep02-nobunaga-azuchi":"castle-azuchi",
 "pilgrimage-ep03-ieyasu-tokaido":"castle-hamamatsu",
 "pilgrimage-ep04-hideyoshi-osaka":"castle-osaka",
 "pilgrimage-ep05-shingen-kai":"castle-kofu",
 "pilgrimage-ep06-kenshin-kasugayama":"kasugayama-castletown-supply-walk",
 "pilgrimage-ep07-masamune-sendai":"castle-sendai",
 "pilgrimage-ep08-motonari-itsukushima":"castle-yoshida-koriyama",
 "pilgrimage-ep09-yoshihiro-satsuma":"castle-tsurumaru",
 "pilgrimage-ep10-motochika-tosa":"castle-okoh",
}

def parse_mdx(path):
    s = open(path, encoding="utf-8").read()
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", s, re.S)
    fm, body = {}, m.group(2)
    key = None
    for line in m.group(1).splitlines():
        item = re.match(r"^\s+-\s+(.*)$", line)
        if item and key:
            fm.setdefault(key, [])
            if isinstance(fm[key], list): fm[key].append(item.group(1).strip())
            continue
        kv = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$", line)
        if kv:
            key, val = kv.group(1), kv.group(2).strip()
            fm[key] = [] if val == "" else val.strip('"').strip("'")
    return fm, body.strip()

def build_html(fm, body, slug):
    title = fm.get("title", "")
    desc = fm.get("metaDescription", "")
    kws = fm.get("metaKeywords", "")
    cover = COVER_MAP.get(slug, "")
    cover_file = f"covers/{cover}.webp" if cover else ""
    # 封面优先用 wiki 已上传的绝对 URL（跨站可用），本地相对路径作备用
    cover_abs = fm.get("coverImage", "")
    cover_url = (f"https://wiki.sengokus.jp{cover_abs}" if cover_abs.startswith("/") else cover_abs) or (f"https://ushiwa.jp/articles/{slug}/{cover_file}" if cover_file else "")
    canonical = f"https://ushiwa.jp/articles/{slug}/"
    md_html = markdown.markdown(body, extensions=["tables", "fenced_code"])
    # JSON-LD Article
    ld = {
      "@context":"https://schema.org","@type":"Article",
      "headline":title,"description":desc,"inLanguage":"zh-Hant",
      "datePublished":fm.get("publishedAt",""),"dateModified":fm.get("publishedAt",""),
      "author":{"@type":"Organization","name":"戰國魂攻城團"},
      "publisher":{"@type":"Organization","name":"戰國魂攻城團","url":"https://ushiwa.jp/"},
      "mainEntityOfPage":{"@type":"WebPage","@id":canonical},
      "keywords":kws,
      "image":cover_url,
    }
    ld_script = json.dumps(ld, ensure_ascii=False, indent=2)
    return f"""<!doctype html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(fm.get('metaTitle', title))}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="keywords" content="{html.escape(kws)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="戰國魂攻城団">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="zh_TW">
{"<meta property='og:image' content='"+cover_url+"'>" if cover_url else ""}
<script type="application/ld+json">
{ld_script}
</script>
<style>
body{{max-width:820px;margin:0 auto;padding:32px 20px 64px;font-family:"Noto Sans TC","PingFang TC",system-ui,sans-serif;color:#161616;line-height:1.85}}
h1{{font-size:30px;line-height:1.4}}h2{{font-size:21px;margin-top:36px;padding-left:12px;border-left:4px solid #CC0033}}
table{{border-collapse:collapse;width:100%;margin:16px 0}}th,td{{border:1px solid #DDD;padding:8px 12px;text-align:left}}th{{background:#F6F6F6}}
img{{max-width:100%;height:auto}}a{{color:#CC0033}}blockquote{{margin:16px 0;padding:12px 18px;background:#FAFAFA;border-left:4px solid #CC0033}}
.meta{{color:#717171;font-size:14px}}
</style>
</head>
<body>
<p class="meta">戰國魂攻城団・戰國名城巡禮 ｜ {html.escape(fm.get('date',''))}</p>
<h1>{html.escape(title)}</h1>
{"<img src='"+cover_url+"' alt='"+html.escape(fm.get('coverAlt',''))+"'>" if cover_url else ""}
{md_html}
<hr>
<p class="meta">來源：戰國魂攻城団（ushiwa.jp）・影片《戰國名城巡禮》文字整理。推測與史實分開表述，傳說不寫成定論。</p>
</body>
</html>
"""

def build_md(fm, body, slug):
    keep = ["title","slug","metaTitle","metaDescription","metaKeywords","tags","coverImage","coverAlt","publishedAt","canonical","lang","bodyFormat"]
    lines = ["---"]
    for k in keep:
        if k not in fm: continue
        v = fm[k]
        if isinstance(v, list):
            lines.append(f"{k}:")
            lines += [f"  - {i}" for i in v]
        else:
            lines.append(f"{k}: {v}")
    lines += ["---", "", body, ""]
    return "\n".join(lines)

def main():
    import shutil
    files = sorted(glob.glob(os.path.join(HERE, "pilgrimage-ep*.mdx")))
    rows = []
    for f in files:
        fm, body = parse_mdx(f)
        slug = fm["slug"]
        open(os.path.join(OUT,"html",slug+".html"),"w",encoding="utf-8").write(build_html(fm,body,slug))
        open(os.path.join(OUT,"md",slug+".md"),"w",encoding="utf-8").write(build_md(fm,body,slug))
        cover = COVER_MAP.get(slug,"")
        if cover:
            src=f"/workspace/covers/ready/{cover}.webp"
            if os.path.exists(src): shutil.copy(src, os.path.join(OUT,"covers",cover+".webp"))
        rows.append((slug, fm.get("title",""), cover))
    # 上传清单
    L = ["# ushiwa.jp 手动上传清单 · 戰國名城巡禮 10 篇","",
         "> ushiwa.jp 为自建 Vite 静态站，工作区无其源码/API，本包由人工上传。",
         "> 每个 slug 提供两种格式：`html/<slug>.html`（完整页面，可直接作静态页或贴后台编辑器）、`md/<slug>.md`（纯 Markdown，贴 CMS 用）。",
         "> 封面在 `covers/`，HTML 中已按相对路径引用，上传时请保持 `articles/<slug>/` 与 `covers/` 的相对关系，或改回 ushiwa 的图片 URL。","",
         "| # | 建议路径 | 标题 | 封面文件 |","|---|---|---|---|"]
    for i,(slug,title,cover) in enumerate(rows,1):
        L.append(f"| {i:02d} | `/articles/{slug}/` | {title} | `{cover}.webp` |")
    L += ["","## 上传后检查","- [ ] canonical 指向 `https://ushiwa.jp/articles/<slug>/`（已写在 HTML，若 CMS 自动改 canonical 请确认）",
          "- [ ] meta description / og:title 正确显示","- [ ] JSON-LD Article 可被结构化数据测试工具读取","- [ ] 正文表格、引用区渲染正常","- [ ] 封面图 url 可访问","- [ ] 繁体、无简体字","- [ ] 10 篇皆在 `/articles` 列表页可见"]
    open(os.path.join(OUT,"上传清单.md"),"w",encoding="utf-8").write("\n".join(L)+"\n")
    print("生成:", len(rows), "篇 | html/md/covers 各目录已就绪")

if __name__ == "__main__":
    main()
