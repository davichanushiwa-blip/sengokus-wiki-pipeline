# BOOTSTRAP：排程沙箱啟動程序（每此執行的第〇步）

> 本 repo 是「戰國魂 wiki 週更自動化」的唯一任務包來源。
> 排程沙箱每次都是全新環境，`/workspace` 是空的——**先完成本步，才准進入第七步流程**。

## 第〇步 自舉（在排程任務 prompt 中已內建）

```bash
# 1) 若 /workspace 已有任務檔（持續沙箱），跳過本步
if [ -f /workspace/wiki_publisher.py ]; then echo "已就緒，跳過自舉"; else

# 2) 淺克隆任務包到臨時目錄（公開 repo，無需憑證）
git clone --depth 1 https://github.com/davichanushiwa-blip/sengokus-wiki-pipeline.git /tmp/taskpack
#    若日後改為私有 repo：改用 WorkBuddy 自訂連接器注入 GITHUB_TOKEN，
#    clone URL 換成 https://oauth2:${GITHUB_TOKEN}@github.com/davichanushiwa-blip/sengokus-wiki-pipeline.git

# 3) 展開到 /workspace（含腳本／模板／雙隊列 CSV／封面風格基準／規格文件）
cp -r /tmp/taskpack/{*.py,*.md,*.mdx,*.csv,articles,covers,backups,facebook,vercel,seo,.env.example} /workspace/ 2>/dev/null
mkdir -p /workspace/facebook /workspace/backups /workspace/covers/gen

# 4) 自檢：缺任一關鍵檔即停止並報告
for f in wiki_publisher.py brand_gate.py fb_post.py article-template.mdx \
         article-castle-template.mdx content-queue.csv castle-pilgrimage-queue.csv \
         castle-article-spec.md; do
  [ -f /workspace/$f ] || { echo "自舉失敗：缺 $f"; exit 1; }
done
echo "自舉完成"
fi
```

## 憑證（絕不入 repo）

| 憑證 | 來源 | 拿不到時 |
|---|---|---|
| `WIKI_API_TOKEN` | WorkBuddy 自訂連接器／任務環境變數注入 | 只做第一至四步（取題→起草→閘門→FB 文案），輸出 MDX 路徑與報告，不發文 |
| `GITHUB_TOKEN` | 目前 repo 公開，自舉 clone 不需憑證；若日後轉私有才由 WorkBuddy 連接器注入 | 公開 repo 下不需要 |
| FB 憑證 | 不需要（fb_post.py 離線；自動發 FB 走 Vercel route，見 `vercel/FB-AUTO-SETUP.md`） | — |

## 內容清單

```
wiki_publisher.py          發文管線（env/check/publish/upload-image）
brand_gate.py              品牌閘門 G1–G10（紅線：不得修改）
fb_post.py                 FB 文案產生器（離線）
fb_token_setup.py          FB Page Token 換取工具（在你電腦跑，非沙箱）
article-template.mdx       攻略／歷史／新手骨架
article-castle-template.mdx 名城巡禮骨架（四幕＋三種解讀＋懸念）
castle-article-spec.md     巡禮寫作規格（寫前必讀）
content-queue.csv          週一檔選題（28 篇 pending：機制／新手／合戰復盤／人物列傳，排至 2027-04-19）
castle-pilgrimage-queue.csv 名城巡禮（82 篇全部 pending，45 篇原有＋37 篇 backlog 已補日期，排至 2028-08-10）
articles/                  既有 MDX（含示範稿與待簽核草稿）
covers/final/              封面風格基準 v3.3（人物特寫＋標準白 logo＋右側城景，1280×720 WebP）
                           └─ LOGO-white-transparent.png＝標準 logo 唯一來源（去背反白）
covers/ready/              排程取用封面庫（120 張，全隊列缺圖 0；<slug>.webp，直接 upload-image 用；
                           其中 weekly-current.webp＝通用週報封面，週報專屬圖缺失時自動複用）
cover-v32-casting.json     每篇選角配置（slug→主標/摘要/武將1-2位/場景，選角唯一來源）
cover-style-v3-spec.md     封面規格 v3.3（選角鐵律＋標準 logo＋週報群像＋產製流程）
gen_cover.py               封面產製工具 v3.3（prompt 只讀 cover-v32-prompts.json，已併入 v33–v37 共 69 條；去水印＋合成標準 logo＋入 ready）
covers-gallery.html        封面庫總覽（120 張，六大分組；gen_gallery.py 重建）
compose_logo.py            標準白 logo 合成工具（抹掉 AI 舊 logo＋貼標準版，確保像素級一致）
facebook/                  FB 文案範例
weekly-autopublish-runbook.md  七步流程＋失敗處置＋紅線（v2.1）
vercel/                    FB 全自動發文 route 與啟用清單
```

## 封面取用規則（v3.3 人物＋標準 logo，第四步產稿時執行）

```
選題 slug 確定後 → 檢查 /workspace/covers/ready/<slug>.webp
  → 存在：python3 wiki_publisher.py upload-image covers/ready/<slug>.webp
          取回 url 填入 MDX 的 coverImage，再發文
  → 不存在且 slug 以 weekly- 開頭：**自動改用 covers/ready/weekly-current.webp（通用週報封面，永久複用）**
            （digest_publish.py resolve_cover() 已內建此回退，不算異常；不回退舊固定圖 13-weekly-cover.webp）
  → 其他 slug 不存在：**不得改用任何舊固定圖**——報告紅字標註「封面待補」，coverImage 留空，不阻斷產稿
            （主會話依 cover-v32-casting.json ＋ cover-style-v3-spec.md v3.3 補產）
```

**鐵律**：
- 排程**只取用不現場生成**，不消耗生成點數。封面由主會話事先做好放入 `covers/ready/` 並 push
- **版式鎖死 v3.2**：左上角標準白 logo（由 compose_logo.py 合成，嚴禁 AI 畫）、左側三段文字、
  中間按選角鐵律放該城／該戰役／該事件出名武將 1–2 位、右側城景；週報改多位武將群像
- **舊版式已無生產路徑**：`gen_cover.py` 只讀 `cover-v32-prompts.json`（無條目即報錯，不回退 v2.0）；
  `digest_publish.py` 無 `DEFAULT_COVER`，一律上傳 `covers/ready/<slug>.webp`；唯週報專屬圖缺失時
  自動改用 `weekly-current.webp`（通用封面），其餘 slug 缺圖即中止
- 新選題進入隊列前，主會話先按 v3.2 規格產封面放入 `covers/ready/` 並 push，排程下次執行即可取用
- 封面檔名規則：`covers/ready/<slug>.webp`（slug 與 content-queue.csv／castle-pilgrimage-queue.csv 一致）
- 視覺核驗四件事：①人物是指定武將（非參考圖鎖死）②主標兩行橫排不重疊（每行 4–5 字）③繁體字無缺字
  ④標準白 logo 無 AI 走樣残影（README 環節：`cover-v33-copy.json` 定文案、`cover-v33-prompts.json` 定 prompt）

## 版本規則

- repo 是**單一來源**：本會話改了任何檔案 → push 到 repo → 排程下次執行自動拿到新版
- 排程沙箱**只讀**：產出的新 MDX／文案／快照在報告裡回傳路徑，由主會話審核後併回 repo
- 紅線沿用：不修改 brand_gate.py／wiki_publisher.py／BRAND_TRUST_SPEC，不新增 category
