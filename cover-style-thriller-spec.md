# 封面風格規格 v2.0：和風歷史懸疑縮圖風（場景化）

> 2026-11-24 v1.0 定案；2026-12-07 v2.0 升級「場景化」。適用 `wiki.sengokus.jp` 所有文章封面。
> 示範稿：`covers/final/rice-price-hoarding-timing-scene.webp`（算盤米俵靜物，已逐字核驗）。
> **風格唯一來源**：本檔＋`covers/final/*-scene.webp`（31 張）。排程與主會話一律依此製作，不得自由發揮。

## v2.0 變更摘要（2026-12-07）
- **畫面主體由「武將半身特寫」改為「標題場景化」**：每篇直接畫標題核心物件／場景，一眼看懂文章在講什麼。
  - 例：金米匯率→算盤米俵靜物；城郭圖鑑→城郭剖面圖；川中島→兩軍隔河全景；姬路城→白鷺城天守實景。
- **不變**：三段繁體文字（主標／副標／懸問）、家紋對照表、紅黑金配色、包圍式構圖、去水印與轉規格流程。
- **場景庫**：`cover-scenes-full.json`（31 篇 scene 描述，唯一來源）；`gen_cover.py` v2.0 自動注入。
- **產能**：31 張全部完成（28 新＋3 樣板），逐張去水印、1280×720 WebP、抽驗 8 張文字無缺字。
- 舊版人物特寫模板保留於 `gen_cover.py` 的 `OLD_PERSON_TMPL`，僅作對照，不再使用。

---

## 一、為什麼換風格（設計邏輯）

| | 舊：水墨繪卷風 | 新：和風懸疑縮圖風（本規格） |
|---|---|---|
| 目標 | 品牌質感、權威 | 點擊率、懸念鉤子 |
| 主戰場 | Google 搜尋縮圖 | FB 動態／影片封面 |
| 主體 | 風景＋題字 | 寫實人物特寫＋包圍式文字 |

**調性底線**：懸念放在結構，不放在形容詞。可用「!?」與疑問句，但**不得**用「震驚」「史上最」等驚嘆式形容詞（G1 違禁詞照樣適用）。

---

## 二、畫面元素（缺一即不合格）

| 元素 | 規格 |
|---|---|
| **主體（v2.0 場景化）** | 畫面主體直接呼應標題：物件特寫（算盤／米俵／卷軸）、場景全景（戰場／城郭／港町）、圖解（城郭剖面／地圖路線／布陣圖）。**不得**出現單一人物半身特寫。每篇专属 scene 見 `cover-scenes-full.json` |
| **背景** | 黃昏夕陽、遠山層巒、日式天守閣剪影、暗紅軍旗、戰場剪影；暖金夕光 |
| **配色** | 深黑為底＋暗紅（赤備）飛白筆刷＋耀眼燙金字；強烈紅黑金高反差，冷暖分離 |
| **書法元素** | 圓相金漆筆觸（圓環）、文字背後紅色飛白筆刷、金色毛筆字帶黑色立體描邊＋外發光 |
| **家紋** | 頂部中央金色家紋，按文章主角家族對照表（見第四節） |
| **構圖** | 包圍式框景＋對角線：右側直排主標、左側直排副標、底部橫排懸問，包住中央人物與背景 |

---

## 三、三段文字模板（固定結構）

| 位置 | 內容 | 字數 | 範例（桶狹間） |
|---|---|---|---|
| **右上→下直排** | 主標：文章核心詞（城名／戰役名／主題） | 4–6 字 | 「桶狹間之戰」 |
| **左側直排** | 副標：人物或身份＋「!?」 | 5–9 字 | 「今川義元的終局!?」 |
| **底部橫排** | 懸問：可查證的數字或反差疑問 | 6–12 字 | 「真的只有三千人？」 |

**文字鐵律**：
- 全部繁體中文（zh-Hant），**不得**出現日文假名、英文、簡體字
- 主標與副標、懸問不得同義重複（例：主標「桶狹間之戰」、懸問就問兵力，不問「是真的嗎」）
- 懸問必須呼應文章「結論段」的數字，不能凭空編（G6 可查證原則）
- 每張出圖後**逐字放大核驗**：缺字、錯字、多筆畫一律重生成，修圖補字視為最後手段

---

## 四、家紋對照表（按文章主角）

| 家族 | 家紋 | 適用文章關鍵字 |
|---|---|---|
| 織田家 | 木瓜紋 | 桶狹間、信長、岐阜、長篠 |
| 武田家 | 武田菱（四菱） | 川中島、信玄、甲州法度、甲府 |
| 上杉家 | 毘（毘沙門） | 謙信、春日山、越後、松代 |
| 德川家 | 三葉葵 | 家康、駿府、江戶、小田原、名古屋 |
| 豐臣家 | 五三桐 | 秀吉、大阪、伏見、和歌山 |
| 真田家 | 六文錢 | 上田、松代、真田昌幸／信之 |
| 島津家 | 島津角 | 九州、薩摩、熊本（島津線） |
| 毛利家 | 一文字三星 | 廣島、岩國、岡山（毛利線） |
| 伊達家 | 竹雀 | 仙台、伊達政宗 |
| 加藤（清正） | 蛇目 | 熊本（加藤線） |
| 井伊家 | 井伊菱 | 彥根、井伊赤備 |
| 前田家 | 前田梅鉢 | 金澤、加賀藩 |
| 無明確主角／路線總覽 | 使用該路線代表家族，或通用「丸に三つ汉中」 | 九州巡禮、東海巡禮等 |

> 家紋只是視覺錨點，**不保證史實精確**（同一家族有多種紋）；讀者不會因家紋退追，但因文字錯字會。

---

## 五、產製流程（標準作業）

### 5.1 生成（ImageGen）
- 尺寸：`1536x1024`（3:2），quality `high`
- Prompt 骨架（`〔〕` 替換為該篇資訊）：

```
日系和风历史悬疑题材封面海报，横向16:9构图，写实场景与CG合成。
画面主题为日本战国「〔主题〕」。画面主体：〔场景描述：直接畫標題核心物件／場景，見 cover-scenes-full.json〕。
背景为黄昏夕阳、远山层峦、日式城郭剪影与暗红色军旗，暖金色夕阳光贯穿。
整体配色为深黑为底＋暗红笔刷飞白底纹＋耀眼烫金质感文字，强烈红黑金高反差，冷暖对比分明。
传统书法元素：右上方有圆形金漆笔触（圆相/月轮意象），文字背后有红色飞白笔刷。
排版采用包围式框景加对角线构图：画面右侧约三分之一以超大直排金色毛笔书法字写繁体中文
「〔主標 4-6字〕」，笔画完整不可缺字不可错字，带黑色立体描边与阴影；
顶部中央有金色〔家紋名稱〕；画面左侧以直排金色书法字写繁体中文「〔副標+!?〕」，笔画完整；
画面底部横跨一条暗红色粗笔刷色块，上面以白字配金字写繁体中文「〔懸問〕」，笔画完整。
所有文字加黑色外发光与立体描边确保在手机上清晰。
画面中不得出现任何水印、签名、英文字母或日文假名，所有文字必须是繁体中文且笔画完整无缺字。
史诗电影级质感，高点击率历史解说缩图风格。
```

### 5.2 去水印（必做）
1. 放大右下角確認水印範圍（通常 x≈1400–1536, y≈930–1024）
2. 從水印左側鄰近暗色區域取同尺寸紋理，鏡像覆蓋
3. 羽化蒙版（14 層遞增 alpha），避免補丁痕跡

### 5.3 轉規格（必做）
- 原圖 3:2 → 目標 16:9：為保住三段文字，**非等比壓縮**至 1280×720（縱向約 15%，可接受）
- 不用裁切（會切掉底部懸問）、不用加邊（會破壞滿版構圖）
- 存 WebP quality 85，檔案 ≤300KB
- 命名：`covers/final/<slug>-cover.webp`

### 5.4 核驗（必做，逐項打勾）
- [ ] 主標、副標、懸問三段文字**逐字放大**檢查，繁體正確、無缺筆錯字
- [ ] 無水印、簽名、英文、日文假名
- [ ] 家紋在頂部畫面內
- [ ] 人物眼神直視、紅黑金配色、夕陽天守閣背景到位
- [ ] 1280×720、WebP、≤300KB
- [ ] 懸問數字在文章結論段可查到

### 5.5 上傳與回填
- `python3 wiki_publisher.py upload-image covers/final/<slug>-cover.webp` 取回 url
- MDX `coverImage` 回填為實際 `/media/articles/<id>-<slug>-cover.webp`
- 封面檔同時放入任務包 `covers/ready/<slug>.webp`，供排程直接取用

---

## 六、排程取用規則（預生成模式）

排程沙箱**不現場生成圖片**，改用預生成封面庫：

```
第〇步 自舉後，檢查 /workspace/covers/ready/<slug>.webp 是否存在
  → 存在：直接 upload-image，填入 coverImage
  → 不存在：降級——在報告註明「封面待補」，coverImage 留空，不阻斷產稿
```

主會話職責：新選題進入隊列前，先按本規格產出封面並放入 `covers/ready/`，
推送到 GitHub 任務包 repo，排程即可取用。

**每周固定成本**：0 生成點數（封面已預產）。僅新選題補充時才需生成。

---

## 七、已產出封面清單（v2.0 場景化，31 張全完成）

| 群組 | slug | 場景主體 | 檔案 |
|---|---|---|---|
| live | logistics-two-ku-famine | 空米俵＋斷糧告示 | `covers/final/logistics-two-ku-famine-scene.webp` |
| live | battle-of-okehazama | 雨夜奇襲戰場全景 | `covers/final/battle-of-okehazama-scene.webp` |
| live | kasugayama-field-route | 春日山城＋日本海 | `covers/final/kasugayama-field-route-scene.webp` |
| live | rice-price-hoarding-timing | 算盤＋米俵＋銅秤 | `covers/final/rice-price-hoarding-timing-scene.webp` |
| live | beginner-first-week-order | 五件事卷軸清單 | `covers/final/beginner-first-week-order-scene.webp` |
| live | kasugayama-castletown-supply-walk | 直江津港運糧船 | `covers/final/kasugayama-castletown-supply-walk-scene.webp` |
| live | battle-kawanakajima-timeline | 兩軍隔河全景 | `covers/final/battle-kawanakajima-timeline-scene.webp` |
| live | weekly-2026-11-24 | 天下繪卷地圖 | `covers/final/weekly-2026-11-24-scene.webp` |
| live | route-kyushu-castles | 九州地圖＋六城連線 | `covers/final/route-kyushu-castles-scene.webp` |
| live | battle-five-phase-troop-layout | 三段布陣圖 | `covers/final/battle-five-phase-troop-layout-scene.webp` |
| live | weekly-2026-11-30 | 勢力擴張地圖 | `covers/final/weekly-2026-11-30-scene.webp` |
| live | siege-cut-supply-not-assault | 圍城斷補給圖解 | `covers/final/siege-cut-supply-not-assault-scene.webp` |
| next | battle-five-stages | 五階段時序圖 | `covers/final/battle-five-stages-scene.webp` |
| next | video-okehazama-10min-script | 金線奇襲路線圖 | `covers/final/video-okehazama-10min-script-scene.webp` |
| next | winter-campaign-supply-traps | 雪地補給車隊 | `covers/final/winter-campaign-supply-traps-scene.webp` |
| next | uesugi-kenshin-echigo-unification | 毘沙門旗＋越後地圖 | `covers/final/uesugi-kenshin-echigo-unification-scene.webp` |
| next | castle-anatomy-reading-guide | 城郭剖面設計圖 | `covers/final/castle-anatomy-reading-guide-scene.webp` |
| next | takeda-shingen-koshu-hatto | 甲州法度卷軸 | `covers/final/takeda-shingen-koshu-hatto-scene.webp` |
| next | new-year-event-resource-plan | 資源分配清單卷軸 | `covers/final/new-year-event-resource-plan-scene.webp` |
| next | odawara-campaign-supply-limit | 小田原包圍＋補給線 | `covers/final/odawara-campaign-supply-limit-scene.webp` |
| next | Sunpu-castletown-fieldwalk | 駿府街道＋今川館遺構 | `covers/final/Sunpu-castletown-fieldwalk-scene.webp` |
| next | battle-outnumbered-three-cases | 三場以寡擊眾對照 | `covers/final/battle-outnumbered-three-cases-scene.webp` |
| next | faq-top20-beginner-rules | 二十問竹簡 | `covers/final/faq-top20-beginner-rules-scene.webp` |
| next | castle-kumamoto | 熊本城石垣 | `covers/final/castle-kumamoto-scene.webp` |
| next | castle-himeji | 姬路城白鷺天守 | `covers/final/castle-himeji-scene.webp` |
| next | castle-kochi | 高知城天守＋河流 | `covers/final/castle-kochi-scene.webp` |
| next | castle-osaka | 大阪城天守＋軍旗 | `covers/final/castle-osaka-scene.webp` |
| next | castle-gifu | 岐阜城＋長良川 | `covers/final/castle-gifu-scene.webp` |
| next | castle-ueda | 上田城曲輪＋尼淵 | `covers/final/castle-ueda-scene.webp` |
| next | castle-matsumoto | 松本城黑天守 | `covers/final/castle-matsumoto-scene.webp` |
| next | castle-inuyama | 犬山城＋木曾川 | `covers/final/castle-inuyama-scene.webp` |

> 全部 1280×720 WebP ≤300KB，去水印完成，抽驗 8 張文字無缺字。同步任務包 `covers/ready/`。
