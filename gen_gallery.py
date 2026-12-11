#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 covers/ready + 各批 copy json 重建全量封面画廊（分组、含主标标题）。"""
import json, os, glob, csv, html

copy={}
for f in sorted(glob.glob('cover-v3*-copy.json')):
    try: copy.update({k:v for k,v in json.load(open(f,encoding='utf-8')).items() if k not in copy})
    except Exception: pass

ready=sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob('covers/ready/*.webp'))
# 队列里的顺序（城郭按 region）
order=[]
for f in ['castle-pilgrimage-queue.csv','content-queue.csv']:
    with open(f,encoding='utf-8-sig') as fh:
        for r in csv.DictReader(fh):
            s=(r.get('slug') or '').strip()
            if s and s not in order: order.append(s)

def group(s):
    if s.startswith('castle-'): return '城郭'
    if s.startswith('route-'): return '巡禮路線'
    if s.startswith('battle-'): return '合戰復盤'
    if s.startswith('figure-'): return '人物列傳'
    if s.startswith('weekly-'): return '週報 · 天下大勢'
    return '機制 · 新手 · 其他'

G=['城郭','巡禮路線','合戰復盤','人物列傳','週報 · 天下大勢','機制 · 新手 · 其他']
buckets={g:[] for g in G}
def key(s):
    return order.index(s) if s in order else 9999
allslugs=sorted(ready,key=lambda s:(key(s),s))
for s in allslugs: buckets[group(s)].append(s)

def title(s):
    c=copy.get(s)
    if c: return f"{c['l1']}｜{c['l2']}"
    return s

h=[f'''<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><title>戰國魂封面庫 v3.3 · 全量 {len(ready)} 張</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
:root{{--ink:#0e0d0c;--paper:#f7f4ee;--gold:#b8892f;--line:#d8d0c2}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--paper);color:var(--ink);font-family:"Noto Serif TC","Songti TC",serif}}
header{{padding:36px 40px 20px;border-bottom:2px solid var(--ink)}}
h1{{margin:0 0 8px;font-size:26px;letter-spacing:.04em}}
.meta{{font-family:system-ui,sans-serif;font-size:13px;color:#5d564c;line-height:1.8}}
h2{{margin:36px 40px 14px;font-size:17px;border-left:5px solid var(--gold);padding-left:12px;display:flex;align-items:baseline;gap:10px}}
h2 span{{font-family:system-ui,sans-serif;font-size:12px;color:#8a8175;font-weight:400}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px;padding:0 40px}}
figure{{margin:0;background:#fff;border:1px solid var(--line)}}
figure img{{display:block;width:100%;aspect-ratio:16/9;object-fit:cover}}
figcaption{{padding:9px 11px 11px;font-family:system-ui,sans-serif}}
figcaption b{{display:block;font-size:13.5px;line-height:1.45;font-family:"Noto Serif TC",serif}}
figcaption code{{display:block;margin-top:4px;font-size:11px;color:#8a8175}}
footer{{margin-top:44px;padding:20px 40px 40px;font-family:system-ui,sans-serif;font-size:12px;color:#6b6358;border-top:1px solid var(--line);line-height:1.85}}
</style></head><body>
<header><h1>戰國魂攻城團 · 封面庫 v3.3</h1>
<div class="meta">共 {len(ready)} 張 · 1280×720 WebP · 標準白 logo 程式合成 · 左上殘影掃描 0 張<br>
版式規範：主標兩行橫排上下堆疊（每行 3–5 字）＋摘要一行（≤14 字）＋左下兩行小字（≤12 字）；禁直排、禁雙列重疊、禁簡體與鏡像字<br>
排程直接取用 covers/ready/&lt;slug&gt;.webp，不現場生成</div></header>''']
for g in G:
    if not buckets[g]: continue
    h.append(f'<h2>{g}<span>{len(buckets[g])} 張</span></h2><div class="grid">')
    for s in buckets[g]:
        t=html.escape(title(s)); sl=html.escape(s)
        h.append(f'<figure><img src="covers/ready/{sl}.webp" loading="lazy" alt="{t}"><figcaption><b>{t}</b><code>{sl}</code></figcaption></figure>')
    h.append('</div>')
h.append('</body></html>')
open('covers-gallery.html','w',encoding='utf-8').write("\n".join(h))
print("covers-gallery.html:",len(ready),"張 |", {g:len(v) for g,v in buckets.items()})
