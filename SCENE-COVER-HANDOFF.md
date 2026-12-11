# 場景化封面 v2.0 — 推送與排程收尾清單

> 2026-12-07 建立並推送完成。31 張場景化封面已全部產出、推送到任務包 repo，並在遠端驗證通過。
> 唯一剩餘：確認兩個排程任務仍啟用（scheduler 工具本會話未掛載）。

---

## 已完成

### 本機產出
- [x] 31 張場景化封面：`covers/final/*-scene.webp`（28 新＋3 樣板）
- [x] 排程取用庫：`covers/ready/<slug>.webp` × 31
- [x] 場景庫：`cover-scenes-full.json`（31 篇 scene 唯一來源）
- [x] 工具：`gen_cover.py` v2.0（場景化模板＋向後相容）
- [x] 規格：`cover-style-thriller-spec.md` v2.0
- [x] 自舉規則：`BOOTSTRAP.md` 新增封面取用章節
- [x] 品質：逐張去水印、1280×720 WebP ≤300KB、抽驗 8 張文字無缺字

### 已推送遠端（2026-12-07，commit `3a0e137`）
- [x] repo：`davichanushiwa-blip/sengokus-wiki-pipeline`，分支 `main`
- [x] `33b698b..3a0e137 main -> main` 快進推送成功（無強制覆蓋、無業務檔被改）
- [x] Git 作者身份：`pipeline@sengokus.jp` / `sengokus-wiki-pipeline`（仅 repo 層級設定）

### 遠端 API 驗證
- [x] 最新 commit：`3a0e137 design: 封面場景化 v2.0 入任務包...`
- [x] `covers/ready/`：共 43 webp = **31 張新 `<slug>.webp`** ＋ 12 張舊 `-thriller.webp`（舊版保留向後相容）
- [x] `BOOTSTRAP.md`：含「封面取用規則 v2.0」與 `covers/ready/<slug>.webp` 字樣

---

## 唯一剩餘：確認排程任務（需 scheduler 工具）

本會話 `mcp__scheduler` 未掛載，無法直接讀取/修改任務。請在排程工具可用的會話執行下列確認，
或把本清單交給有工具的會話處理。

排程任務 **預期不需改 prompt**——`BOOTSTRAP.md` 已內建「從 `covers/ready/<slug>.webp` 取用」規則，
排程每次自舉 clone repo 會自動拿到新版封面庫。僅需確認任務仍啟用：

| 任務 ID | 頻率 | Cron | 職責 |
|---|---|---|---|
| #16097307 | 週一/四 09:00 | `0 0 9 * * 1,4` | 產 wiki 草稿＋FB 文案，封面取用 `covers/ready/` |
| #16278605 | 週一 11:00 | `0 0 11 * * 1` | 產週報草稿，封面取用 `covers/ready/weekly-*.webp` |

```python
# scheduler 工具恢復後，僅做「讀取確認」，非必要不修改：
list_tasks()  # 確認上面兩個任務 status=active
```

**若任務 prompt 仍寫著舊版「現場生成封面／從 covers/final 取用／-thriller 命名」字樣**，
用 `update_task` 把封面步驟整段替換為下列文字，其餘（自舉、Token 注入、品牌閘門、FB 同步）保持不變：

```
【封面取用（v2.0 場景化，產稿時執行）】
選題 slug 確定後，檢查 /workspace/covers/ready/<slug>.webp：
  - 存在：python3 wiki_publisher.py upload-image covers/ready/<slug>.webp
          取回 url 填入 MDX 的 coverImage，再發文。
  - 不存在：降級——報告註明「封面待補」，coverImage 留空，不阻斷產稿。
封面庫 31 張已全數場景化，排程只取用不現場生成，不消耗生成點數。
檔名規則：covers/ready/<slug>.webp（slug 與 content-queue.csv／castle-pilgrimage-queue.csv 一致）。
```

### 驗證下一輪排程

- 等下一次週一/四 09:00 執行後，檢查產出的 MDX `coverImage` 是否為
  `/media/articles/<id>-<slug>-scene.webp`（或 upload-image 回傳的實際 url）。
- 若報告出現「封面待補」，代表該 slug 不在 `covers/ready/`——對照 `cover-scenes-full.json` 補產。

---

## 新增選題時（長期維護）

1. 在 `cover-manifest.json` 與 `cover-scenes-full.json` 各加一筆（slug／title／main／sub／ask／crest／scene）。
2. `python3 gen_cover.py prompt <slug>` 取 prompt → ImageGen 生成 → `python3 gen_cover.py finish <slug> <png> scene`。
3. 逐字核驗繁體文字 → 複製到 `covers/ready/<slug>.webp` → commit → push。
4. 排程下次執行即自動取用，無需改任務。
