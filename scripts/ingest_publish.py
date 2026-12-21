#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ushiwa.jp WorkBuddy 写入通道客户端（/api/ingest/**）

令牌读取顺序：环境变量 INGEST_API_TOKEN > 本地 .env > /etc/ushiwa-cms.env
用法：
  python3 scripts/ingest_publish.py health
  python3 scripts/ingest_publish.py categories
  python3 scripts/ingest_publish.py list [--status 2] [--page 1] [--size 20]
  python3 scripts/ingest_publish.py get <id>
  python3 scripts/ingest_publish.py upload /path/to/cover.webp
  python3 scripts/ingest_publish.py publish article.json [--live]
  python3 scripts/ingest_publish.py publish-batch batch.json [--live]   # batch.json: [{"article":{},"publish":false}, ...]
  python3 scripts/ingest_publish.py pub <id> | offline <id> | push-social <id> | delete <id>
"""
import os, sys, json, base64, mimetypes, argparse, urllib.request, urllib.error

BASE = "https://ushiwa.jp/api/ingest"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_token():
    if os.environ.get("INGEST_API_TOKEN"):
        return os.environ["INGEST_API_TOKEN"].strip()
    for p in (os.path.join(ROOT, ".env"), "/etc/ushiwa-cms.env"):
        if os.path.exists(p):
            for line in open(p, encoding="utf-8"):
                line = line.strip()
                if line.startswith("export "):
                    line = line[7:]
                if line.startswith("INGEST_API_TOKEN="):
                    return line.split("=", 1)[1].strip().strip('"').strip("'")
    return None


TOKEN = load_token()


def req(method, path, body=None, raw=False):
    url = BASE + path
    data = None
    headers = {
        "X-Ingest-Token": TOKEN or "",
        "Authorization": "Bearer " + (TOKEN or ""),
        "Accept": "application/json",
        # Cloudflare Error 1010 会拦截 Python-urllib 默认 UA，伪装成常规浏览器
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        "Accept-Language": "zh-TW,zh;q=0.9,en;q=0.8",
    }
    if body is not None:
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        headers["Content-Type"] = "application/json"
    r = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(r, timeout=60) as resp:
            text = resp.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        text = e.read().decode("utf-8")
        print(f"[HTTP {e.code}] {text}", file=sys.stderr)
        if raw:
            print(text)
            return None
        return None
    if raw:
        print(text)
        return None
    try:
        obj = json.loads(text)
    except Exception:
        print(text)
        return None
    code = obj.get("code")
    print(f"[code={code}] {obj.get('msg','')}")
    return obj


def show(obj, keys=None):
    if not obj:
        return
    data = obj.get("data")
    if data is None:
        return
    print(json.dumps(data, ensure_ascii=False, indent=2))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("health")
    sub.add_parser("categories")
    lp = sub.add_parser("list")
    lp.add_argument("--status", type=int)
    lp.add_argument("--page", type=int, default=1)
    lp.add_argument("--size", type=int, default=20)
    gp = sub.add_parser("get"); gp.add_argument("id")
    up = sub.add_parser("upload"); up.add_argument("file")
    pp = sub.add_parser("publish"); pp.add_argument("file"); pp.add_argument("--live", action="store_true")
    bp = sub.add_parser("publish-batch"); bp.add_argument("file"); bp.add_argument("--live", action="store_true")
    for c in ("pub", "offline", "push-social", "delete"):
        x = sub.add_parser(c); x.add_argument("id")

    a = ap.parse_args()
    if not a.cmd:
        ap.print_help(); return
    if not TOKEN:
        print("[ERROR] 找不到 INGEST_API_TOKEN：请写入本地 .env 或导出环境变量。", file=sys.stderr)
        sys.exit(2)

    if a.cmd == "health":
        show(req("GET", "/health"))
    elif a.cmd == "categories":
        show(req("GET", "/categories"))
    elif a.cmd == "list":
        q = f"?page={a.page}&size={a.size}"
        if a.status is not None: q += f"&status={a.status}"
        show(req("GET", "/articles" + q))
    elif a.cmd == "get":
        show(req("GET", "/articles/" + str(a.id)))
    elif a.cmd == "upload":
        path = a.file
        if not os.path.exists(path):
            print("[ERROR] 文件不存在:", path, file=sys.stderr); sys.exit(2)
        ctype = mimetypes.guess_type(path)[0] or "application/octet-stream"
        b64 = base64.b64encode(open(path, "rb").read()).decode("ascii")
        obj = req("POST", "/upload", {"fileName": os.path.basename(path), "contentType": ctype, "base64": b64})
        if obj: show(obj)
    elif a.cmd == "publish":
        payload = json.load(open(a.file, encoding="utf-8"))
        payload.setdefault("publish", bool(a.live))
        if a.live: payload["publish"] = True
        show(req("POST", "/articles", payload))
    elif a.cmd == "publish-batch":
        items = json.load(open(a.file, encoding="utf-8"))
        ok = 0
        for i, payload in enumerate(items, 1):
            payload.setdefault("publish", bool(a.live))
            if a.live: payload["publish"] = True
            title = payload.get("article", {}).get("title", f"#{i}")
            print(f"\n--- [{i}/{len(items)}] {title} ---")
            if req("POST", "/articles", payload): ok += 1
        print(f"\n完成：{ok}/{len(items)} 成功")
    elif a.cmd == "pub":
        show(req("POST", f"/articles/{a.id}/publish"))
    elif a.cmd == "offline":
        show(req("POST", f"/articles/{a.id}/offline"))
    elif a.cmd == "push-social":
        show(req("POST", f"/articles/{a.id}/push-social"))
    elif a.cmd == "delete":
        show(req("DELETE", f"/articles/{a.id}"))


if __name__ == "__main__":
    main()
