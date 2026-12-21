#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 v3.3 正式封面转成 FB/IG 专用 1200x630 PNG（细字由原图保留，清晰不方框）。
输入: covers/ready/<slug>.webp   输出: fb-covers/<slug>.png
"""
import os, glob
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "covers", "ready")
OUT = os.path.join(ROOT, "fb-covers")
os.makedirs(OUT, exist_ok=True)

# 巡礼 10 篇对应的封面 slug
PILGRIMAGE = {
    "castle-ueda": "pilgrimage-ep01-ueda-sanada",
    "castle-azuchi": "pilgrimage-ep02-nobunaga-azuchi",
    "castle-hamamatsu": "pilgrimage-ep03-ieyasu-tokaido",
    "castle-osaka": "pilgrimage-ep04-hideyoshi-osaka",
    "castle-kofu": "pilgrimage-ep05-shingen-kai",
    "kasugayama-castletown-supply-walk": "pilgrimage-ep06-kenshin-kasugayama",
    "castle-sendai": "pilgrimage-ep07-masamune-sendai",
    "castle-yoshida-koriyama": "pilgrimage-ep08-motonari-itsukushima",
    "castle-tsurumaru": "pilgrimage-ep09-yoshihiro-satsuma",
    "castle-okoh": "pilgrimage-ep10-motochika-tosa",
}


def convert(src, dst):
    im = Image.open(src).convert("RGB")
    # 非等比压到 1200x630，保住三段文字不裁切（与 gen_cover.finish 同策略）
    im = im.resize((1200, 630), Image.LANCZOS)
    im.save(dst, "PNG", optimize=True)
    return os.path.getsize(dst)


def main():
    made = []
    for cover_slug, article_slug in PILGRIMAGE.items():
        src = os.path.join(SRC, cover_slug + ".webp")
        if not os.path.exists(src):
            print(f"[SKIP] 缺封面 {src}")
            continue
        dst = os.path.join(OUT, article_slug + ".png")
        size = convert(src, dst)
        made.append((article_slug, size))
        print(f"{article_slug}.png  {size} bytes")
    print(f"\n共 {len(made)} 张 -> {OUT}")


if __name__ == "__main__":
    main()
