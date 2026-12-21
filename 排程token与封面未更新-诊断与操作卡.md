# 戰國魂 wiki 週更排程：封面沒更新 + token 40 字元 —— 診斷與操作卡

> 更新時間：2026-12-21　結論先說：**兩個問題都出在「雲端排程任務本身」，不在 GitHub、也不在封面圖。**
> 我這邊已把 Prompt 修好（本地 + 提交），但 App 裡的任務 Prompt 和 Token 必須你手動替換／注入——我沒有操作 App 任務設定的接口，也不會在聊天裡收发 Token。

---

## 一、為什麼 token 顯示「40 字元」

### 根因（三個錯誤疊在一起）

| # | 問題 | 證據 |
|---|---|---|
| 1 | Prompt 寫死「`python3 wiki_publisher.py env` 應顯示**長度 40**」 | `task-a-prompt.txt` 第 14 行（舊版）；`scheduler-task-prompts.md` 第 27 行 |
| 2 | Prompt 叫任務從 clone 下來的 `.env` 用 `sed` 提取 token | 同上「`sed -n 's/^WIKI_API_TOKEN=//p' .env`」|
| 3 | 但 repo 是公開的、**不含真實 `.env`**（實測 HTTP 404），只有空值 `.env.example` | `curl raw.githubusercontent.com/.../.env` → 404 |

於是雲端 clone 後，`/workspace/.env` 若存在，就是**舊沙箱殘留的舊 token**。歷史上傳過的 env.txt 是 12／20／39～40 字元，全已失效。任務讀到 40 字元 → Prompt 又說「40 才對」→ 以為沒問題 → 拿去發文 → 伺服器 401「API Token 無效」。

### 真正有效的 token

- **長度 64**，前綴 `73`、後綴 `8e`（本地 `.env` 實測 `python3 wiki_publisher.py env` → `已讀到（長度 64）`，`list` 回 200）
- 發布器 `wiki_publisher.py` **只讀 os.environ**，不接受命令列參數 —— 所以必须由 **App 任務環境變數注入**，不能靠 repo 裡的 .env 檔

### 我改了什麼（已提交 `b4b17d0`）

-| 舊 Prompt | 新 Prompt |
|---|---|
| 从 `.env` 用 sed 提取 | **改為 App 環境變數直接注入，明確禁止从 .env 讀** |
| 「應顯示長度 40」 | **硬校驗：必須「已讀到（長度 64）」，40 或任何非 64 立即中止並報「讀到舊 token」** |
| 任務 B「提取規則同任務 A」 | 補上同樣的 64 字元硬校驗 |

---

## 二、為什麼封面圖沒更新

### 根因

GitHub 上的封面庫**其實早就是最新的**：

- `origin/main` 的 `covers/ready/` = **120 張** v3.3 封面，含 `weekly-current.webp`
- `castle-ueda.webp` 本地與遠端同一 blob、逐位元組一致

但雲端排程任務跑的是**舊沙箱快照**，讀到 `covers/final/weekly-cover.webp`（v2.0 舊路徑）——所以封面看起來没更新。

### 我改了什麼（上一版已加，本次保留）

Prompt 第〇步已強制：

1. `rm -rf /tmp/taskpack` 後重新 `git clone --depth 1`，**不復用 /workspace 舊殘留**
2. 自檢 `covers/ready/*.webp | wc -l` **必須 = 120**、`weekly-current.webp` 必須存在，否則中止
3. 出現 `weekly-cover.webp` / `-thriller` / `13-weekly-cover.webp` 任一舊路徑 → 判為舊快照禁用

---

## 三、你需要做的（App 端，我無法代辦）

> 兩件事都必須在 WorkBuddy 的排程任務設定裡完成，我做不了，也不會在聊天裡收發 Token。

### 步驟 1：注入有效 Token（關鍵）

在「戰國魂 wiki 週更」任務的**環境變數／連接器設定**裡，把 `WIKI_API_TOKEN` 設為**有效的那組 64 字元值**（就是本地 `.env` 裡前綴 `73`、後綴 `8e` 那串）。

- 只填值，不帶 `WIKI_API_TOKEN=` 前綴、不帶引號、去首尾空白
- 是環境變數注入，不是命令列參數
- 不要用任何舊的 40／20／12 字元值

### 步驟 2：替換兩個任務的 Prompt

把任務 A、任務 B 的 Prompt 欄整段換成改好的本地檔案（可直接複製）：

- `/workspace/task-a-prompt.txt`
- `/workspace/task-b-prompt.txt`

（若 App 裡是貼 `scheduler-task-prompts.md` 的彙總版，就換這份。）

### 步驟 3：手動觸發驗證（逐項核對）

任務跑完後看日誌/輸出：

- [ ] 第〇步有重新 `git clone`，不是讀 /workspace 舊殘留
- [ ] 封面庫自檢輸出 `120`，且 `weekly-current.webp` 存在
- [ ] `python3 wiki_publisher.py env` 輸出 **「已讀到（長度 64）」**（不再是 40、不再是「未設定」）
- [ ] 不再出現 `covers/final/weekly-cover.webp` 舊路徑
- [ ] `coverImage` 是 `/media/articles/...webp`
- [ ] `publish --confirm --upsert` 成功（嚴禁 `--publish`），後台草稿可見

任一項不過，把輸出貼給我，我繼續定位。

---

## 四、常見誤區

- ❌「帶 Token 的請求被 401，所以是帶 Token 就被拒」→ 錯。是**舊 token** 被拒；有效 token 帶著是正常的。
- ❌「重Deploy / 改 Vercel 就好」→ 這是 server 端變數，跟本機排程任務讀到的 client 端變數是兩回事。
- ❌「封面圖要重新上傳」→ 不用，GitHub 上就是新的；任務沒重新 clone 才是問題。
- ❌ 在聊天裡貼 Token 給我 → 不要。你自己在 App 任務設定裡注入即可，我這邊不經手。
