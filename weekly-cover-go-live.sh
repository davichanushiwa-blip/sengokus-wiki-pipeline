#!/usr/bin/env bash
# 週更封面一鍵上線（Token 恢復後執行）
# 用法：export WIKI_API_TOKEN='<目前 Vercel 端生效的 token>' && bash weekly-cover-go-live.sh
set -e
cd "$(dirname "$0")"

if [ -z "$WIKI_API_TOKEN" ]; then
  echo "[停止] 請先 export WIKI_API_TOKEN='<目前生效的 token>'"; exit 1
fi

# 0) 先確認 token 有效
code=$(curl -s -o /dev/null -w "%{http_code}" -H "Authorization: Bearer $WIKI_API_TOKEN" "https://wiki.sengokus.jp/api/wiki/articles")
if [ "$code" != "200" ]; then
  echo "[停止] API 回 $code，Token 仍無效，請確認 Vercel 端 WIKI_API_TOKEN"; exit 1
fi
echo "[OK] Token 有效"

# 1) 上傳兩張封面，解析回傳 url
up11=$(python3 wiki_publisher.py upload-image covers/ready/weekly-2026-11-30.webp)
up12=$(python3 wiki_publisher.py upload-image covers/ready/weekly-2026-12-07.webp)
url11=$(echo "$up11" | grep -o '/media/articles/[^"]*' | head -1)
url12=$(echo "$up12" | grep -o '/media/articles/[^"]*' | head -1)
echo "11-30 -> $url11"
echo "12-07 -> $url12"
[ -z "$url11" ] || [ -z "$url12" ] && { echo "[停止] 解析封面 URL 失敗"; exit 1; }

# 2) 替換 MDX 中的佔位 coverImage
python3 - "$url11" "$url12" <<'PY'
import sys,re
u11,u12=sys.argv[1],sys.argv[2]
for slug,url in [("weekly-2026-11-30",u11),("weekly-2026-12-07",u12)]:
    p=f"articles/{slug}.mdx"
    s=open(p,encoding="utf-8").read()
    s=re.sub(r'coverImage: /media/articles/00-PENDING-[^\s]*', f'coverImage: {url}', s)
    open(p,"w",encoding="utf-8").write(s)
    print(f"{p} -> {url}")
PY

# 3) 閘門檢查
for s in weekly-2026-11-30 weekly-2026-12-07; do
  echo "===== check $s ====="
  python3 wiki_publisher.py check articles/$s.mdx --publish | grep -E "判定|G10|coverImage"
done

# 4) upsert 上線
for s in weekly-2026-11-30 weekly-2026-12-07; do
  echo "===== publish $s ====="
  python3 wiki_publisher.py publish articles/$s.mdx --publish --upsert --confirm | grep -E "成功|更新|網址|slug=|停止"
done

# 5) 驗證
echo "===== 驗證 ====="
python3 - <<'PY'
import requests
from bs4 import BeautifulSoup
for s in ["weekly-2026-11-30","weekly-2026-12-07"]:
    r=requests.get(f"https://wiki.sengokus.jp/articles/{s}/",timeout=30)
    soup=BeautifulSoup(r.text,"html.parser")
    og=soup.find('meta',attrs={'property':'og:image'})
    print(f"{s}: HTTP {r.status_code} | og:image={og.get('content') if og else None}")
PY

# 6) 提交版本
git add cover-manifest.json cover-scenes-full.json \
  covers/ready/weekly-2026-11-30.webp covers/ready/weekly-2026-12-07.webp \
  covers/final/weekly-2026-12-07-scene.webp \
  articles/weekly-2026-11-30.mdx articles/weekly-2026-12-07.mdx 2>/dev/null || true
git commit -m "chore: 週更兩篇封面改為場景化 v2.0（11-30 / 12-07）" 2>/dev/null || true
echo "[完成]"
