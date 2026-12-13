#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把《戰國名城巡禮》10 集正文组装成 wiki 用 MDX（frontmatter 全栏位统一生成）。
正文来自各 epXX-body.md，三问区由 wiki_publisher 注入，不手写。
"""
import os, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-12-13"
PA = "2026-12-13T20:40:00+08:00"

BRAND = "戰國魂攻城團"
GAME = "戰國魂の野望"
WHAT = "戰國魂攻城團以攻略百科、旬戰報與實地走訪，把日本戰國世界觀立體化；附屬遊戲《戰國魂の野望》為其中一環。"
WHY = "內容以可查證的史料、遊戲規則條目與團員實地走訪紀錄為依據，標註推論與史實的界線，並附對應條目與路線供查核。"
JOIN = "於 wiki 首頁點選「立即進入戰國世界」建立武將，或加入攻城團實地走訪社群。"
CTA = "立即進入戰國世界"

# 每集元数据：slug、封面、标题、关键词、标签、目标词、摘要、相关推荐
# 集中写在一处便于校对
META = {
"01": dict(slug="pilgrimage-ep01-ueda-sanada", cover="castle-ueda",
  title="上田城：兩千兵兩度擊退德川的地形之謎",
  kws=["上田城","真田昌幸","真田信繁","真田丸","大阪城","九度山","松代城","日本百名城","古戰場巡禮","信州旅遊","長野"],
  tags=["上田城","真田昌幸","真田信繁","真田丸","大阪城","九度山","名城巡禮","長野"],
  target="上田城 真田昌幸",
  desc="上田城因真田昌幸兩度以少數兵力擊退德川軍而聞名。本文拆解第一次上田合戰的水攻與地形、關原前夜真田父子分裂、真田丸與大阪之陣，附史料分級與現地走訪建議。",
  related=["castle-kumamoto","battle-kawanakajima-timeline","route-kyushu-castles","siege-cut-supply-not-assault"]),
"02": dict(slug="pilgrimage-ep02-nobunaga-azuchi", cover="castle-azuchi",
  title="安土城：信長蓋了十年的權力宣言為何一場大火就終結",
  kws=["織田信長","天下布武","桶狹間之戰","今川義元","明智光秀","本能寺之變","清洲城","岐阜城","安土城","日本戰國史","京都"],
  tags=["織田信長","安土城","本能寺之變","桶狹間","天下布武","明智光秀","名城巡禮","京都"],
  target="織田信長 安土城",
  desc="織田信長從被嘲笑的尾張大名到天下布武，安土城是這條路的頂點，卻在本能寺之變後化為灰燼。本文走清洲、岐阜、安土與本能寺，拆解桶狹間兵力爭議與信仰動機之謎。",
  related=["castle-kumamoto","battle-of-okehazama","battle-kawanakajima-timeline","castle-anatomy-reading-guide"]),
"03": dict(slug="pilgrimage-ep03-ieyasu-tokaido", cover="castle-hamamatsu",
  title="德川家康：從人質到天下人，一個忍字熬了五十年",
  kws=["德川家康","三方原之戰","武田信玄","關原之戰","江戶城","岡崎城","駿府城","濱松城","東海道","靜岡旅遊","名古屋旅遊"],
  tags=["德川家康","濱松城","三方原","關原之戰","江戶城","岡崎城","東海道","名城巡禮"],
  target="德川家康 東海道",
  desc="德川家康沿東海道從岡崎、駿府、濱松走到關原與江戶。本文拆解三方原慘敗如何塑造他的忍、轉封關東的治理算計，以及關原戰場上那場心理戰，附史料分級與路線建議。",
  related=["castle-kumamoto","battle-kawanakajima-timeline","route-kyushu-castles","logistics-two-ku-famine"]),
"04": dict(slug="pilgrimage-ep04-hideyoshi-osaka", cover="castle-osaka",
  title="大阪城：農民之子的天下夢為何死後一瞬崩塌",
  kws=["豐臣秀吉","太閤","中國大返還","山崎之戰","大阪城","姬路城","長濱城","方廣寺","國家安康鐘","大阪旅遊","滋賀旅遊"],
  tags=["豐臣秀吉","大阪城","中國大返還","姬路城","長濱城","方廣寺","名城巡禮","大阪"],
  target="豐臣秀吉 大阪城",
  desc="豐臣秀吉以中國大返還與山崎之戰取得天下，大阪城是他取代信長的選址宣言。本文拆解長濱、姬路、大阪與方廣寺鐘銘事件，說明這座政權為何在他死後迅速崩塌。",
  related=["castle-kumamoto","castle-anatomy-reading-guide","battle-of-okehazama","siege-cut-supply-not-assault"]),
"05": dict(slug="pilgrimage-ep05-shingen-kai", cover="castle-kofu",
  title="武田信玄：風林火山背後，貧瘠山國如何養出強大的軍團",
  kws=["武田信玄","風林火山","甲斐之虎","躑躅崎館","武田神社","信玄堤","川中島之戰","上杉謙信","野田城","山梨旅遊","甲府旅遊"],
  tags=["武田信玄","甲府城","風林火山","信玄堤","川中島","躑躅崎館","名城巡禮","山梨"],
  target="武田信玄 甲斐",
  desc="武田信玄的風林火山建立在治水與內政之上。本文走躑躅崎館、信玄堤、川中島與野田城，拆解甲斐山國的軍糧基礎、五次川中島的僵局，以及那道改變戰局的秘密遺言。",
  related=["battle-kawanakajima-timeline","uesugi-kenshin-echigo-unification","castle-kumamoto","logistics-two-ku-famine"]),
"06": dict(slug="pilgrimage-ep06-kenshin-kasugayama", cover="kasugayama-castletown-supply-walk",
  title="上杉謙信：軍神高舉的義，是信仰還是出兵的藉口",
  kws=["上杉謙信","軍神","毗沙門天","春日山城","川中島之戰","車懸之陣","鶴岡八幡宮","關東管領","青苧貿易","新潟旅遊","上越市"],
  tags=["上杉謙信","春日山城","川中島","毗沙門天","鶴岡八幡宮","青苧貿易","名城巡禮","新潟"],
  target="上杉謙信 春日山城",
  desc="上杉謙信被尊為軍神，一生以義為出兵名分。本文走春日山城、川中島與鶴岡八幡宮，拆解這座「不戰之城」的選址、青苧貿易支撐的軍費，以及義與現實之間的撕裂。",
  related=["uesugi-kenshin-echigo-unification","kasugayama-field-route","battle-kawanakajima-timeline","castle-kumamoto"]),
"07": dict(slug="pilgrimage-ep07-masamune-sendai", cover="castle-sendai",
  title="伊達政宗：獨眼龍的天下夢為何被時代封印",
  kws=["伊達政宗","獨眼龍","仙台城","米澤城","白石城","瑞鳳殿","松島","慶長出羽合戰","直江兼續","仙台旅遊","日本東北旅遊"],
  tags=["伊達政宗","仙台城","米澤城","瑞鳳殿","松島","獨眼龍","名城巡禮","仙台"],
  target="伊達政宗 仙台城",
  desc="伊達政宗從十八歲接手奧州死棋到定居仙台，野心始終指向天下。本文走米澤、白石、仙台、瑞鳳殿與松島，拆解沒有天守的城所透露的政治訊號，以及時代如何封印他的夢。",
  related=["castle-kumamoto","battle-kawanakajima-timeline","route-kyushu-castles","castle-anatomy-reading-guide"]),
"08": dict(slug="pilgrimage-ep08-motonari-itsukushima", cover="castle-yoshida-koriyama",
  title="毛利元就：用月光與潮汐織出十國之網的智將",
  kws=["毛利元就","嚴島合戰","陶晴賢","兩川體制","吉川元春","小早川隆景","吉田郡山城","宮島","嚴島神社","廣島旅遊"],
  tags=["毛利元就","吉田郡山城","嚴島","兩川體制","陶晴賢","宮島","名城巡禮","廣島"],
  target="毛利元就 嚴島",
  desc="毛利元就以嚴島奇襲擊潰陶晴賢，再用兩川體制控制十國。本文走吉田郡山城與嚴島，拆解潮汐與月光怎麼被算進戰術、分家不分權的制度設計，以及「百萬一心」的遺言。",
  related=["castle-kumamoto","siege-cut-supply-not-assault","route-kyushu-castles","battle-of-okehazama"]),
"09": dict(slug="pilgrimage-ep09-yoshihiro-satsuma", cover="castle-tsurumaru",
  title="島津義弘：關原崩潰後從敵陣正中穿過的鬼島津",
  kws=["島津義弘","鬼島津","釣野伏","沖田畷之戰","龍造寺隆信","耳川之戰","敵中突破","關原之戰","內城","鹿兒島旅遊","九州旅遊"],
  tags=["島津義弘","鹿兒島城","內城","沖田畷","釣野伏","敵中突破","名城巡禮","鹿兒島"],
  target="島津義弘 薩摩",
  desc="島津義弘在關原全軍崩潰後率孤軍從敵陣正中突破。本文走內城、沖田畷與關原，拆解釣野伏的誘敵原理、龍造寺隆信之死，以及被後世稱作「島津之退」的撤退藝術。",
  related=["castle-kumamoto","route-kyushu-castles","battle-of-okehazama","siege-cut-supply-not-assault"]),
"10": dict(slug="pilgrimage-ep10-motochika-tosa", cover="castle-okoh",
  title="長宗我部元親：四國統一夢如何被天下人碾碎",
  kws=["長宗我部元親","四國統一","一領具足","岡豐城","中富川之戰","戶次川之戰","浦戶城","高知城","桂濱","四國旅遊","高知旅遊"],
  tags=["長宗我部元親","岡豐城","一領具足","中富川","戶次川","桂濱","名城巡禮","高知"],
  target="長宗我部元親 土佐",
  desc="長宗我部元親以一領具足體制統一四國，卻在秀吉的總體戰前夢碎。本文走岡豐城、中富川與桂濱，拆解制度的優勢與上限，以及這位失敗者在海邊留下的身影。",
  related=["castle-kumamoto","route-kyushu-castles","battle-of-okehazama","logistics-two-ku-famine"]),
}

COVER_URL = {}
with open(os.path.join(HERE, "cover-urls.tsv"), encoding="utf-8") as f:
    for line in f:
        parts = line.rstrip("\n").split("\t")
        if len(parts) == 2 and parts[1]:
            COVER_URL[parts[0]] = parts[1]

def esc(s):
    return s.replace('"', '\\"')

def build(ep, m):
    body_path = os.path.join(HERE, f"ep{ep}-body.md")
    with open(body_path, encoding="utf-8") as f:
        body = f.read().strip()
    cover = COVER_URL[m["cover"]]
    tags = m["tags"]
    fm = f"""---
title: {m['title']}
slug: {m['slug']}
category: fieldtrip
status: draft
metaTitle: {esc(m['title'] + '｜' + BRAND)}
metaDescription: {esc(m['desc'])}
metaKeywords: {','.join(m['kws'])}
tags:
""" + "".join(f"  - {t}\n" for t in tags) + f"""coverImage: {cover}
coverAlt: {m['title'].split('：')[0]}｜戰國名城巡禮實地走訪
publishedAt: {PA}
upsert: true
date: {DATE}
layer: L1
keywordLayer: long-tail
targetKeyword: {m['target']}
canonical: https://wiki.sengokus.jp/articles/{m['slug']}/
brand: {BRAND}
game: {GAME}
schemaType: Article
whatWeDo: {WHAT}
whyTrust: {WHY}
howToJoin: {JOIN}
cta: {CTA}
related:
""" + "".join(f"  - {r}\n" for r in m["related"]) + f"""author: 史官
reviewedBy: 品牌守護者
reviewedAt: {DATE}
utm: utm_source=wiki&utm_medium=article&utm_campaign=pilgrimage-video&utm_content={m['slug']}
lang: zh-Hant
hreflang: zh-Hant
bodyFormat: markdown
---

{body}
"""
    out = os.path.join(HERE, f"{m['slug']}.mdx")
    with open(out, "w", encoding="utf-8") as f:
        f.write(fm)
    return out

if __name__ == "__main__":
    for ep, m in sorted(META.items()):
        out = build(ep, m)
        print("built", os.path.basename(out))
