# 需求：`PATCH /api/wiki/articles/[slug]` 單篇欄位更新（封面批量換圖用）

> **【已結案 · 2026-12-10】** 全站 15 篇已透過「有本地 MDX 直接 upsert／無本地 MDX 從公開頁 DOM 重建全文後 upsert」
> 完成 v3.2 封面替換，逐篇驗證 og:image 與本地檔 MD5 一致；`castle-ueda`（draft）亦已換圖。
> 本文僅保留為歷史決策紀錄，**不需要再新增 PATCH 端點**，後續換封面沿用 upsert 流程（見 runbook v1.7）。

> 2026-11-24 提出。目前 v0 的 wiki API 只能整篇 POST upsert，
> 列表 GET 又不回傳 `body`，導致「只換封面、不動內文」無法安全完成。

## 2026-12-07 最新進展（務必先看）

- **有本地 MDX 的文章已能用 upsert 成功換圖**：`rice-price-hoarding-timing` 用
  `POST upsert:true` 整篇重發（本地有完整 body）→ 200 updated，公開頁封面已換、正文完整。
- **仍卡住的是「無本地 MDX」的文章**：API 不回 body，無法重建完整 payload，
  只送 coverImage 會清空正文，因此**不能**用 upsert。必須有 PATCH 端點。
- **再次探測確認端點仍不存在**（2026-12-07）：
  - `PATCH /api/wiki/articles/[slug]` → 404（HTML）
  - `PUT /api/wiki/articles/[slug]` → 404
  - `GET /api/wiki/articles/[slug]?format=json` → 404
  - `GET /api/wiki/articles?slug=xxx` → 200 但忽略 slug 參數、回全部 14 篇、仍不含 body
  - `PATCH/PUT /api/wiki/images/[id]` → 404（無法覆蓋圖片檔）
- **用戶截圖那張「攻城戰補給攻防 / 為什麼斷糧勝過硬攻」**是 `siege-cut-supply-not-assault`
  （draft）的舊封面，目前 coverImage=`/media/articles/22-siege-cut-supply-not-assault-cover-v2.webp`。
  場景化新圖已備妥於 repo `covers/ready/siege-cut-supply-not-assault.webp`，只差 PATCH 端點即可替換。

### 待換封面清單（均無本地 MDX，需 PATCH）

| slug | 狀態 | 目前 coverImage（看不清的舊圖） | 場景化新圖（repo 已備） |
|---|---|---|---|
| siege-cut-supply-not-assault | draft | `/media/articles/22-...-cover-v2.webp` | `covers/ready/siege-cut-supply-not-assault.webp` |
| logistics-two-ku-famine | published | `/media/articles/7-...-cover.webp` | `covers/ready/logistics-two-ku-famine.webp` |
| battle-of-okehazama | published | `/media/articles/6-...-cover.webp` | `covers/ready/battle-of-okehazama.webp` |
| battle-kawanakajima-timeline | published | `/media/articles/14-...-cover.webp` | `covers/ready/battle-kawanakajima-timeline.webp` |
| battle-five-phase-troop-layout | published | `/media/articles/19-...-cover.webp` | `covers/ready/battle-five-phase-troop-layout.webp` |
| route-kyushu-castles | published | `/media/articles/18-...-cover.webp` | `covers/ready/route-kyushu-castles.webp` |
| kasugayama-field-route | published | `/media/articles/8-...-cover.webp` | `covers/ready/kasugayama-field-route.webp` |
| kasugayama-castletown-supply-walk | published | `/media/articles/12-...-cover.webp` | `covers/ready/kasugayama-castletown-supply-walk.webp` |
| uesugi-kenshin-echigo-unification | published | `/media/articles/35-...-cover.webp` | `covers/ready/uesugi-kenshin-echigo-unification.webp` |
| weekly-2026-11-30 | published | `/media/articles/13-weekly-cover.webp` | `covers/ready/weekly-2026-11-30.webp` |
| weekly-2026-12-07 | published | `/media/articles/13-weekly-cover.webp` | `covers/ready/weekly-2026-12-07.webp`（待產） |

> 另有 2 篇有 MDX 可直接 upsert 換圖（不需 PATCH）：`beginner-first-week-order`、
> `weekly-2026-11-24`。若要立即換，主會話可用本地 MDX 走 upsert；目前仍為 thriller 舊圖。

## 問題

要把已上線 12 篇文章的封面從水墨繪卷風換成和風懸疑縮圖風，
必須能只改 `coverImage` 一個欄位。現況：

| 路徑 | 能力 | 障礙 |
|---|---|---|
| `GET /api/wiki/articles` | 回列表 | **不含 `body`**，無法重建完整 payload |
| `GET /api/wiki/articles/[slug]` | — | 送到的是前端頁面 HTML，不是 JSON |
| `POST /api/wiki/articles` | 整篇 upsert | 只送 coverImage 會清空 body／meta |
| `PATCH /api/wiki/articles/[slug]` | 不存在 | 回 404/HTML |

結果：8 篇沒有本地 MDX 的文章（route-kyushu、weekly-11-30、
battle-five-phase、siege-cut-supply、logistics、okehazama、
kasugayama-field-route、kasugayama-castletown、kawanakajima）
無法安全換封面。已上傳的 12 張新圖閒置中。

## 請求：新增 PATCH 端點

```
PATCH /api/wiki/articles/[slug]
Authorization: Bearer <WIKI_API_TOKEN>
Content-Type: application/json

{ "coverImage": "/media/articles/28-logistics-...-thriller.webp",
  "coverAlt":  "..." }        // 只送要改的欄位
```

### 行為要求
1. 只更新 payload 中出現的欄位，其餘（**特別是 `body`**）原樣保留
2. 允許欄位白名單：`coverImage`、`coverAlt`、`metaTitle`、`metaDescription`、`metaKeywords`、`tags`、`status`
3. `body` 即使送出也忽略（防止誤清空）；要改內文走既有 POST upsert
4. 鑑權沿用 `WIKI_API_TOKEN`，與其他 wiki API 一致
5. 回傳更新後的完整文章物件（含 body 可選），HTTP 200
6. slug 不存在回 404；欄位非法回 400

### 可選加成（一併做更省事）
- `GET /api/wiki/articles/[slug]` 加 `?format=json`，回傳含 `body` 的完整物件
  —— 日後任何「讀出→修改→寫回」流程都受用，不再需要本地 MDX

## 驗收（WorkBuddy 會跑）

| 用例 | 預期 |
|---|---|
| 無 Token PATCH | 401 |
| 錯 Token PATCH | 401 |
| 合法 PATCH 只改 coverImage | 200，且 body 長度不變 |
| PATCH 帶 body 欄位 | body 被忽略、原文保留 |
| 不存在 slug | 404 |
| 非法欄位 | 400 |

部署完成後回「修好了」，我立即把剩餘 9 篇封面回填並逐篇驗證公開頁。

## 已上傳待回填的 12 張圖

| slug | 新封面 url |
|---|---|
| battle-five-phase-troop-layout | /media/articles/23-battle-five-phase-troop-layout-thriller.webp |
| battle-kawanakajima-timeline | /media/articles/24-battle-kawanakajima-timeline-thriller.webp |
| beginner-first-week-order | /media/articles/25-beginner-first-week-order-thriller.webp ✅已回填 |
| kasugayama-castletown-supply-walk | /media/articles/26-kasugayama-castletown-supply-walk-thriller.webp |
| kasugayama-field-route | /media/articles/27-kasugayama-field-route-thriller.webp |
| logistics-two-ku-famine | /media/articles/28-logistics-two-ku-famine-thriller.webp |
| rice-price-hoarding-timing | /media/articles/29-rice-price-hoarding-timing-thriller.webp ✅已回填 |
| route-kyushu-castles | /media/articles/30-route-kyushu-castles-thriller.webp |
| siege-cut-supply-not-assault | /media/articles/31-siege-cut-supply-not-assault-thriller.webp |
| weekly-2026-11-24 | /media/articles/32-weekly-2026-11-24-thriller.webp ✅已回填 |
| weekly-2026-11-30 | /media/articles/33-weekly-2026-11-30-thriller.webp |
| battle-of-okehazama | /media/articles/34-okehazama-thriller-style.webp |
