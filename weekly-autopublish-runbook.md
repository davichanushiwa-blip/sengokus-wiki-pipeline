# 戰國魂 wiki 週更 Runbook（每週兩篇）

> 版本 v2.1 · 2026-12-11 · 適用於 `wiki.sengokus.jp` 自動發文管線
> v2.1 變更：週報封面通用化——新增 `covers/ready/weekly-current.webp`（1 張，無日期文字），
> `digest_publish.py resolve_cover()` 在週報專屬圖缺失時自動改用該檔上傳，永久複用、零後續額度消耗，
> 任務 B 不再因缺圖中止。歷史 3 張週報專屬封面保留，優先級＝專屬圖 > 通用封面。
> v2.0 變更：37 篇巡禮 backlog 補上 publish_date 轉 pending，接在 45 篇之後由週四檔單更消化至 2028-08-10；
> 110 篇 pending 無同日衝突、缺封面 0。兩個排程任務的可粘貼 prompt 見 `scheduler-task-prompts.md`。
> 目標：每週穩定產出 **2 篇**符合品牌規格的文章，且**不失控上線**。
> v1.1 變更：新增「戰國名城巡禮」長期系列（`castle-pilgrimage-queue.csv`，48 城／32 篇排程），
> 週四固定出巡禮篇，結構依 `castle-article-spec.md`（四幕＋三種解讀＋懸念收尾）。
> v1.2 變更：新增 Facebook 半自動同步（決策：半自動＋wiki 上線 30 分鐘後發），
> 規格見 `facebook-post-spec.md`，文案由 `fb_post.py` 產生，你貼進 Meta Business Suite 排程。
> v1.3 變更：升級全自動——v0 已部署 `/api/wiki/facebook`（含校驗與刪文端點，PR #109），
> 首貼 201 驗證通過（2026-11-23）。主會話在 wiki 上線後直接呼叫 route 發 FB，不再走 Business Suite。
> v1.4 變更：新增週報系列——v0 提供 `GET /api/wiki/digest?days=7` 週報 API 與 `/battles/` 合戰公開頁（60 場，
> 已進 sitemap）；`digest_publish.py` 把週報包裝進全站統一規格（結論＋FAQ＋推薦＋三問區，閘門全過），
> 封面原為 `13-weekly-cover.webp` 每週復用；**v2.0（2026-12-10）已改為每篇獨立場景化封面**，
> 週報系列封面：`covers/ready/weekly-2026-11-24.webp`、`weekly-2026-11-30.webp`、`weekly-2026-12-07.webp`
> 均已 upsert 上線，舊固定圖 `13-weekly-cover.webp` 已全部被取代，排程第四步行 `covers/ready/<slug>.webp` 取用。
> 排程任務 **16278605**（週一 11:00）產週報草稿；
> 兩個排程任務的第〇步均已注入 `WIKI_API_TOKEN`（存於任務配置，建議日後在 Vercel 輪換同步）。
> v1.5 變更：封面風格全面換成「和風歷史懸疑縮圖風」（紅黑金＋寫實人物＋包圍式書法字），
> 規格 `cover-style-thriller-spec.md`，示範 `covers/final/okehazama-thriller-style.webp`。
> 已上線 12 篇＋首批待產封面共 12 張已完成（逐字核驗通過、去水印、1280×720 WebP），
> 排程第四步改為「從 `covers/ready/<slug>.webp` 取用」，不現場生成。
> 封面回填：3 篇有本地 MDX 者已 upsert 生效；其餘 9 篇待 v0 補 `PATCH /api/wiki/articles/[slug]`（見 `vercel/FIX-cover-update-endpoint.md`）。
> v1.6 變更（2026-12-10）：封面全面升級 **v3.2 版式**——左上角標準白 logo（使用者標準圖去背反白，
> 由 `compose_logo.py` 程式合成，禁止 AI 畫）、中間按選角鐵律放該城／該戰役／該事件出名武將 1–2 位、
> 右側城景、週報改多位武將群像。規格 `cover-style-v3-spec.md`，選角 `cover-v32-casting.json`。
> 排程第四步改為「取用 `covers/ready/<slug>.webp`」，不現場生成、不消耗額度。全站 32 篇陸續換版上線。
> v1.7 變更（2026-12-10）：封面入口全部收斂，舊版式已無任何生產路徑——
> ① `digest_publish.py` 移除 `13-weekly-cover.webp` 預設值，改為自動上傳 `covers/ready/<slug>.webp` 取 URL，
> 找不到即中止並提示補圖（不回退舊固定圖）；② `gen_cover.py` 移除 v2.0 模板，prompt 只讀 `cover-v32-prompts.json`，
> `finish` 直接去水印→1280×720→合成標準白 logo→寫入 `covers/ready/<slug>.webp`；
> ③ 線上 15 篇＋`castle-ueda`（draft）封面均已為 v3.2，逐篇 MD5 核對一致。
> v1.8 變更（2026-12-10）：**文字版式升級 v3.3**——主標改「兩行短句、每行 4–5 字」、摘要 ≤14 字、左下兩行 ≤11 字，
> 全面禁止直排與雙列重疊（v3.2 整句主標被 AI 排成兩列重疊，已全量重產 32 張）。
> 文案表 `cover-v33-copy.json`、prompt 表 `cover-v33-prompts.json`；線上 15 篇已重新上傳（64–95 號圖）並
> 逐篇驗證 og:image 與本地 MD5 一致、正文完整；列表頁 15 張縮圖全部切換為新版。
> v1.9 變更（2026-12-10）：**週一雙系列開線**——「合戰復盤」（`category: battle`）與「人物列傳」（`category: figures`）
> 各 7 篇、隔週交替，2027-01-18 起排到 2027-04-19，寫入 `content-queue.csv`（欄位相容，排程免改）。
> 取題規則同步改為**兩表合併按 `publish_date` 競爭**（原本 content-queue 優先會讓巡禮篇永遠取不到），
> 同日衝突時週四讓巡禮、週一讓合戰／人物。

---

## 一、分層原則：自動化做到「草稿」，上線永遠留一道人工閘門

| 層級 | 誰做 | 做什麼 | 為什麼不能全自動 |
|---|---|---|---|
| **L1 自動** | 排程任務（每週一／四 09:00） | 取題 → 起草 MDX → G1–G10 → **取用預產封面並上傳圖** → **送 `draft`** → 產出審核報告 | 這層無風險：`draft` 不上線、不進 sitemap、搜尋引擎看不到；封面由主會話預先產好，排程不現場生圖 |
| **L2 人工** | 老闆（5–10 分鐘） | 看審核報告＋後台目視 → 說「發」 | 廣告法與品牌是法律責任，`brand_gate.py` 的 G8 明文規定「不允許無人值守全自動發布」 |
| **L3 自動** | 排程任務／技術方 | 上線後 sitemap 更新、`llms.txt` 更新、百度推送、GA4 | 只做事後收錄，不改內容 |

**一句話**：產能自動化，責任不自動化。

---

## 二、每週節奏

| 時間 | 動作 | 耗時 |
|---|---|---|
| 週一 09:00 | 自動產出第 1 篇 `draft`（含封面、閘門報告） | 0（背景執行） |
| 週一 10:00 | 老闆審核 → 回「發第 1 篇」 | 5 分鐘 |
| 週一 10:05 | 執行 `publish --confirm --publish`，上線 | 1 分鐘 |
| 週四 09:00 | 自動產出第 2 篇 `draft` | 0 |
| 週四 10:00 | 老闆審核 → 上線 | 5 分鐘 |
| 週一／週四 10:10 | `python3 fb_post.py articles/<slug>.mdx` 產 FB 文案 | 0 |
| 週一／週四 10:15 | 貼進 Meta Business Suite → 排程 10:35 發佈 | 1 分鐘 |
| 週五 | 檢查 GA4／Search Console 收錄狀況 | 5 分鐘 |

> 若某一篇審核不通過：退回修改，隔天重送 `draft`，**該週就只發一篇**——寧可少發，不要發錯。

---

## 三、自動化任務做什麼（逐字指令）

排程任務的 prompt 必須包含以下六步，缺一不可：

1. **取題**：合併讀取 `/workspace/content-queue.csv` 與 `/workspace/castle-pilgrimage-queue.csv`，取 `status=pending` 且 `publish_date` 最早的一行（**不再有表別優先級**，兩表按日期競爭）。同一天有兩筆時，週四優先名城巡禮（長期系列要穩定節奏，斷更影響整條路線內鏈），週一優先合戰復盤／人物列傳。兩表皆空才停止並報告「隊列已空，請補選題」。
2. **起草**：依隊列決定骨架——
   - 遊戲攻略／新手／遊戲規則 → `/workspace/article-template.mdx`
   - 合戰復盤（`category: battle`）→ `/workspace/article-template.mdx`，四幕＝戰前形勢→布陣與兵力→關鍵時刻→戰後清算，必附兵力／日期對照表與「通說 vs 史料」辨正段
   - 人物列傳（`category: figures`）→ `/workspace/article-template.mdx`，四幕＝出身→崛起→關鍵決斷→結局，必附年表與「同時代人評價」段
   - 名城巡禮（`category: fieldtrip`）→ `/workspace/article-castle-template.mdx`，並逐項對照 `castle-article-spec.md`
   存為 `/workspace/articles/<slug>.mdx`。必須包含：frontmatter 全欄位、三問區（由 `BRAND_TRUST_SPEC` 注入，不可自寫）、FAQ 段、CTA。
3. **閘門**：`python3 brand_gate.py <file>`，必須 G1–G10 全 PASS。有 BLOCK 就改到過，最多改 3 輪；3 輪不過就停，輸出問題清單。
4. **封面（v3.3 版式鎖死）**：直接取用 `/workspace/covers/ready/<slug>.webp`（已由主會話按 v3.3 規格產好：
   左上角標準白 logo＋左側三段文字＋中間該城／該戰役／該事件出名武將 1–2 位＋右側城景；
   週報為多位武將群像），`upload-image` 上傳取 `url`。**不得現場呼叫生圖模型、不得讓 AI 畫 logo**
   （logo 走樣＋消耗額度）。週報專屬圖不存在時由 `digest_publish.py` 自動改用通用封面
   `weekly-current.webp`（永久複用，不算異常）；其他 slug 缺圖才降級報告「封面待補」，不阻斷產稿。
5. **發草稿**：`publish <file> --confirm`（**不加 `--publish`**）。確認回 200/201 且 `status: draft`。
6. **報告**：輸出「標題／slug／字數／閘門結果／封面網址／後台連結／待你簽核」，並把**所在隊列檔**（`content-queue.csv` 或 `castle-pilgrimage-queue.csv`）該行 `status` 改為 `drafted`。

**禁止事項（寫進 prompt）**：不加 `--publish`、不加 `--upsert`、不改 `brand_gate.py`、不改 `BRAND_TRUST_SPEC`、不自行新增 category、不在閘門未過時送出。

### 名城巡禮篇的額外三條

| 要求 | 具體做法 | 為什麼 |
|---|---|---|
| **四幕骨架不可省** | 結論→背景→矛盾→事件→三種解讀→個人觀點→下一次，缺一幕算未完成 | 這是「有深度又能留住普通觀眾」的唯一解：結論先給答案、矛盾段吊住、事件段給畫面 |
| **史料分級必標** | `［史料］`／`［軍記］`／`［通說］`／`［推論］`，每篇至少 3 處 | 歷史讀者退追的主因是把軍記物當正史；標了反而加分 |
| **兵力數字給區間** | 寫「約 7,000–8,000」而非「七千」，並在三種解讀段說明為何有區間 | 城郭研究的數字本就有爭議，寫死等於給自己埋雷 |

**證據不足時**：寫「目前可查到的說法有兩種」，不要補一個看起來合理的數字。寧可留白，不要編。

### Facebook 全自動同步（v1.3 升級，2026-11-23 首貼驗證通過）

文章在 wiki 上線後，`fb_post.py` 會自動組出 FB 貼文文案（反差句＋摘要＋帶 UTM 的文章連結＋標籤），
存到 `facebook/<slug>.txt`，並對文案做 G1／G2 迷你掃描。你的動作只有一個：
把文案貼進 Meta Business Suite、排程在 wiki 上線＋30 分鐘發佈。

| 邊界 | 規則 |
|---|---|
| 誰發佈 | 主會話在 wiki 上線後呼叫 `POST /api/wiki/facebook`（Bearer `WIKI_API_TOKEN`） |
| 校驗 | 服務端已做：連結白名單（sengokus.jp 系）、message/link 必填、長度上限（PR #109） |
| 文案來源 | 排程產 `facebook/<slug>.txt`；首行反差句仍建議人工改寫後再發 |
| 時點 | wiki 上線後即刻（原 30 分鐘錯開規則保留為手動補發時的建議） |
| 刪文 | `DELETE /api/wiki/facebook?postId=<id>`（僅限本專頁貼文） |
| 合規 | 貼文同樣禁絕對化用語與簡體；Meta 廣告政策對「最／第一」也敏感 |
| 失敗處置 | 401＝Token 問題；400＝payload 問題（查文案格式）；502/504＝FB 端，重試不超過一次；失敗不影響 wiki 上線 |

---

## 四、人工審核清單（5 分鐘版）

打開後台該篇草稿，只看六項：

- [ ] 標題是否講清楚「讀者能得到什麼」
- [ ] 首段有沒有具體數字（兵力／旬數／點數）
- [ ] 表格與問答有沒有正常渲染（不是 `[object Object]`）
- [ ] 三問區與 CTA 是否出現且文案與其他篇一致
- [ ] 有沒有絕對化用語（最／第一／唯一／零風險）沒被 G1 抓到
- [ ] 封面圖與內容是否對得上
- [ ]（巡禮篇加驗）四幕齊、三種解讀有三個不同立場、結尾懸念指向排程上的下一座城

全過 → 回「**發**」，我執行 `publish --confirm --publish`。
有任何一項不過 → 指出來，我改 MDX 後重送草稿。

---

## 五、失敗處理

| 現象 | 原因 | 處置 |
|---|---|---|
| `env` 讀不到 Token | 自動化環境無憑證 | 只產出 MDX + 報告，**不發文**，通知補憑證 |
| `list` 回 503 | Token < 32 字元（API 視為未設定） | 換 ≥32 字元的 Token，兩端同值 |
| `list` 回 401 | 兩端 Token 不一致 | 對齊 Vercel 與客戶端 |
| `publish` 回 400「請選擇文章分類」 | category 不在允許清單 | 只用 `history/mechanics/beginner/video/fieldtrip` |
| `publish` 回 409 | slug 已存在 | 改 slug，不自動 `--upsert` |
| 閘門 BLOCK | 內容違規 | 修正後重跑，不繞過 |
| 後台顯示 `[object Object]` | body 送了物件 | 確認 `--body-format markdown`（預設） |
| 巡禮篇「三種解讀」寫成同一立場 | 起草時只找到一種史料 | 退回重寫：補軍記物說法＋學界質疑，或改寫成「目前只有一種記載」並在標題降低承諾 |
| 該城查不到可靠兵力 | 小城史料少 | 不硬寫數字，改用距離、標高、正面寬度等現場可驗證的數據撐首段 |
| 公開頁 404 但 API 顯示 published | MDX 的 `publishedAt` 填了未來時間（誤用隊列排期日）——公開頁只渲染 `publishedAt ≤ 現在` 的文章 | `publishedAt` 一律填執行當下時間（`date -Iseconds` 去掉時區秒後＋08:00）；排期日只進隊列表，不進 frontmatter |
| Token 401 但指紋與 Vercel 一致 | 讀到舊 token（舊 env.txt 是 12／20／40 字元，皆已失效）；或提取時用 `tr -d '"'` 誤刪了合法 `"` 字元 | 提取規則：`sed -n 's/^WIKI_API_TOKEN=//p' | sed 's/^"//; s/"$//' | tr -d ' \r\n'`——只去首尾引號，保留內部字元；**有效 token 是 64 字元**（前綴 73、後綴 8e），`python3 wiki_publisher.py env` 必須顯示長度 64，顯示 40 即為舊值須在 App 任務配置重新注入 |
| 封面圖沒更新（FB/後台仍是舊圖） | 雲端任務跑舊沙箱快照，讀到 `covers/final/weekly-cover.webp` 舊路徑，沒重新 clone main | 第〇步強制 `rm -rf /tmp/taskpack` 重新 clone + 封面庫自檢（120 張、含 `weekly-current.webp`）；自檢不過即中止，嚴禁續用舊封面 |

---

## 六、月度複盤（每月最後一個週五）

- 產出篇數 vs 計畫（應為 8 篇）
- 閘門攔截率（攔截數／總數）—— 太高表示起草品質差，需改 prompt
- 收錄率（Search Console 已收錄／已發布）
- AI 引用數（豆包／DeepSeek 搜品牌詞是否出現 wiki 條目）
- 加入轉換（wiki → 遊戲註冊的點擊數）
- 名城巡禮進度（已發／32 篇）、路線篇的內部連結點擊占比
- 巡禮篇的「下一站」點擊率（懸念收尾有沒有效，看這個數字）

依結果調整下一季 `content-queue.csv` 的選題方向。

---

## 七、紅線（任何情況都不破）

1. 不無人值守 `--publish`
2. 不跳過 G1–G10
3. 不改 `BRAND_TRUST_SPEC`（三問文案已定案）
4. 不用 Emoji、不用簡體、不用絕對化用語
5. POST 失敗不自動重試，先 `list` 確認是否已寫入
6. 文章上線前必須有人看過
