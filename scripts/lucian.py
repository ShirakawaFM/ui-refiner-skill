#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lucian UX/UI Prompt (480 interactive UI elements) — offline catalog search + online code fetch.

Zero third-party dependencies. Python 3.7+.

Commands:
  cats                              List all 27 categories (slug / zh / en / count)
  search QUERY [--cat SLUG] [--limit N]
                                    Search the bundled catalog. QUERY may be Chinese or English.
  show ID [--code]                  Show one element's metadata; --code also prints full source.
  get ID [--out PATH]               Download one element's standalone code.
  tokens [--out PATH]               Download tokens.css (required by every element).
  fetch ID [ID ...] --out DIR       Download multiple elements + tokens.css into a directory.

Examples:
  python lucian.py search 按钮 --limit 8
  python lucian.py search "glass button" --cat buttons
  python lucian.py show 401 --code
  python lucian.py get 401 --out ./liquid-glass-button.html
  python lucian.py tokens --out ./ux-tokens.css
  python lucian.py fetch 401 402 403 --out ./components

Data source: https://lucianlabs.dev/uxui-prompt/api/v1/  (MIT, (c) 2026 Seokwoooo)
Licensing: keep the one-line credit comment at the top of every copied element.
"""

import argparse
import os
import sys
import urllib.error
import urllib.request

API = "https://lucianlabs.dev/uxui-prompt/api/v1/en"
HERE = os.path.dirname(os.path.abspath(__file__))
CATALOG = os.path.join(HERE, "..", "assets", "catalog-en.tsv")

# Chinese query -> English terms. Search expands BOTH the raw query and mapped terms.
ZH_MAP = {
    "按钮": "button", "按键": "button", "登录": "sign-in login", "注册": "sign-up",
    "退出": "logout", "第三方登录": "social sign-in", "表单": "form input",
    "输入": "input search", "搜索": "search", "复选框": "checkbox todo",
    "开关": "toggle switch", "滑块": "slider range", "评分": "rating stars",
    "菜单": "menu", "标签页": "tabs", "下拉": "dropdown select",
    "卡片": "card content", "产品卡": "product card", "价格": "pricing commerce",
    "定价": "pricing", "结账": "checkout cart", "购物车": "cart mini-cart",
    "优惠券": "coupon", "支付": "payment", "弹窗": "modal dialog confirm",
    "对话框": "modal dialog", "提示": "toast alert feedback", "通知": "notification toast",
    "加载": "loading progress spinner", "进度": "progress", "骨架屏": "skeleton loading",
    "空状态": "empty state", "错误": "error empty", "上传": "file upload",
    "文件": "file upload", "日期": "date picker calendar", "时间": "schedule calendar",
    "图表": "chart analytics data", "数据": "data analytics chart",
    "导航": "navigation nav", "页头": "header", "页脚": "footer",
    "英雄区": "hero backgrounds", "首屏": "hero", "横幅": "promo banner",
    "背景": "background", "文字动效": "text motion", "滚动": "scroll motion",
    "悬停": "hover cursor", "鼠标": "cursor hover", "动画": "motion animation",
    "动效": "motion animation", "社交媒体": "social proof testimonial",
    "评价": "testimonial review social-proof", "常见问题": "faq",
    "表单验证": "form validation", "复制": "copy clipboard", "代码": "code",
    "聊天": "chat prompt message", "AI": "AI prompt agent thinking",
    "智能体": "agent steps tool approval", "签名": "signature pad",
    "表情": "emoji picker", "颜色": "color picker", "筛选": "filter tabs",
    "设置": "settings", "仪表盘": "dashboard analytics", "工作台": "workflow system",
    "时间线": "timeline", "步骤": "steps workflow", "轮播": "carousel",
}

CATS_ZH = {
    "buttons": "按钮", "toggles-pickers": "开关·选择器", "inputs-search": "输入·搜索",
    "menus-tabs": "菜单·标签页", "cards-content": "卡片·内容", "sign-in-sign-up": "登录·注册",
    "alerts-feedback": "提示·反馈", "loading-progress": "加载·进度",
    "empty-error-states": "空·错误状态", "widgets-charts": "组件·图表",
    "layout-schedule-design": "布局·日程·设计", "document-data-editing": "文档·数据编辑",
    "analytics-data": "分析·数据", "workflow-systems": "工作流·系统",
    "sections-content": "区块·内容", "data-motion": "数据动效",
    "commerce-pricing": "电商·定价", "text-motion": "文字动效",
    "social-proof": "社会证明", "navigation": "导航", "forms-input": "表单·输入",
    "hero-backgrounds": "首屏·背景", "app-screens": "应用界面",
    "scroll-motion": "滚动动效", "cursor-hover": "光标·悬停",
    "site-builder-tools": "建站工具", "promos-rewards": "促销·奖励",
}


def _out(text):
    try:
        sys.stdout.write(text + "\n")
    except UnicodeEncodeError:
        sys.stdout.buffer.write((text + "\n").encode("utf-8"))


def load_catalog():
    if not os.path.exists(CATALOG):
        _out("ERROR: bundled catalog not found: " + CATALOG)
        sys.exit(2)
    rows = []
    with open(CATALOG, "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 8 or parts[:2] == ["id", "cat"]:
                continue
            rows.append({
                "id": parts[0], "cat": parts[1], "category": parts[2],
                "title": parts[3], "tags": parts[4], "shape": parts[5],
                "hash": parts[6], "summary": parts[7],
            })
    return rows


def fetch_url(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "ui-refiner/1.0"})
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        _out("ERROR: HTTP %s for %s" % (e.code, url))
        sys.exit(3)
    except Exception as e:
        _out("ERROR: network unavailable (%s). Search works offline; code fetch needs network." % e)
        sys.exit(3)


def cmd_cats(_args):
    counts = {}
    for r in load_catalog():
        counts[r["cat"]] = counts.get(r["cat"], 0) + 1
    _out("slug\t中文\tEnglish\tcount")
    for slug, n in sorted(counts.items(), key=lambda kv: -kv[1]):
        _out("%s\t%s\t%s\t%d" % (slug, CATS_ZH.get(slug, ""), slug, n))
    _out("\nTotal: %d elements in %d categories" % (sum(counts.values()), len(counts)))


def _terms(query):
    words = set(query.lower().split())
    for zh, en in ZH_MAP.items():
        if zh in query or (zh == "AI" and "ai" in words):
            words.update(en.lower().split())
    return {word for word in words if len(word) >= 2}


def cmd_search(args):
    rows = load_catalog()
    if args.cat:
        rows = [r for r in rows if r["cat"] == args.cat]
    terms = _terms(args.query)
    scored = []
    for r in rows:
        title = r["title"].lower()
        tags = r["tags"].lower()
        summary = r["summary"].lower()
        score = 0
        for word in terms:
            if word in title:
                score += 3
            if word in tags:
                score += 2
            if word in summary:
                score += 1
        if score > 0:
            scored.append((score, r))
    scored.sort(key=lambda x: (-x[0], x[1]["id"]))
    limit = args.limit or 10
    _out("# %d hits for '%s'%s" % (len(scored), args.query, (" in " + args.cat) if args.cat else ""))
    _out("id\tcategory\ttitle\ttags\tsummary")
    for score, r in scored[:limit]:
        summary = r["summary"].replace("\t", " ")
        _out("%s\t%s\t%s\t%s\t%s" % (r["id"], r["category"], r["title"], r["tags"], summary[:160]))
    if not scored:
        _out("(no hits) Try: python lucian.py cats   or broader keywords.")


def _find(rows, ident):
    ident = ident.lstrip("#")
    if ident.isdigit():
        ident = ident.zfill(3)
    for r in rows:
        if r["id"] == ident:
            return r
    return None


def cmd_show(args):
    r = _find(load_catalog(), args.id)
    if not r:
        _out("ERROR: element '%s' not found." % args.id)
        sys.exit(1)
    _out("ID: %s | %s (%s) | shape: %s" % (r["id"], r["title"], r["category"], r["shape"]))
    _out("Tags: %s" % r["tags"])
    _out("Summary: %s" % r["summary"])
    _out("Live: https://lucianlabs.dev/uxui-prompt/#%s" % r["id"])
    if args.code:
        _out("\n--- CODE ---")
        _out(fetch_url("%s/e/%s.txt" % (API, r["id"])))


def _save_or_print(text, out):
    if out:
        path = os.path.abspath(out)
        parent = os.path.dirname(path)
        if parent and not os.path.isdir(parent):
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        _out("Saved: %s (%d chars)" % (path, len(text)))
    else:
        _out(text)


def cmd_get(args):
    r = _find(load_catalog(), args.id)
    if not r:
        _out("ERROR: element '%s' not found." % args.id)
        sys.exit(1)
    code = fetch_url("%s/e/%s.txt" % (API, r["id"]))
    _save_or_print(code, args.out)


def cmd_tokens(args):
    _save_or_print(fetch_url("%s/tokens.css" % API), args.out)


def cmd_fetch(args):
    rows = load_catalog()
    outdir = os.path.abspath(args.out)
    os.makedirs(outdir, exist_ok=True)
    ok = []
    seen = set()
    for ident in args.ids:
        r = _find(rows, ident)
        if not r:
            _out("SKIP: '%s' not found" % ident)
            continue
        if r["id"] in seen:
            continue
        seen.add(r["id"])
        code = fetch_url("%s/e/%s.txt" % (API, r["id"]))
        path = os.path.join(outdir, "%s-%s.html" % (r["id"], r["title"].lower().replace(" ", "-").replace("/", "-")))
        with open(path, "w", encoding="utf-8") as f:
            f.write(code)
        ok.append(path)
        _out("Saved: %s" % path)
    tok = fetch_url("%s/tokens.css" % API)
    tokpath = os.path.join(outdir, "tokens.css")
    with open(tokpath, "w", encoding="utf-8") as f:
        f.write(tok)
    _out("Saved: %s" % tokpath)
    _out("\n%d elements + tokens.css ready in %s" % (len(ok), outdir))


def main():
    p = argparse.ArgumentParser(description="Lucian UX/UI Prompt 480-element search & fetch tool")
    sub = p.add_subparsers(dest="cmd")

    sub.add_parser("cats", help="list 27 categories").set_defaults(func=cmd_cats)

    s = sub.add_parser("search", help="search catalog (Chinese/English)")
    s.add_argument("query")
    s.add_argument("--cat", help="filter by category slug (see: cats)")
    s.add_argument("--limit", type=int, default=10)
    s.set_defaults(func=cmd_search)

    s = sub.add_parser("show", help="show element metadata")
    s.add_argument("id")
    s.add_argument("--code", action="store_true", help="also print full source")
    s.set_defaults(func=cmd_show)

    s = sub.add_parser("get", help="download one element's code")
    s.add_argument("id")
    s.add_argument("--out", help="output file path (default: stdout)")
    s.set_defaults(func=cmd_get)

    s = sub.add_parser("tokens", help="download tokens.css")
    s.add_argument("--out", help="output file path (default: stdout)")
    s.set_defaults(func=cmd_tokens)

    s = sub.add_parser("fetch", help="download multiple elements + tokens.css")
    s.add_argument("ids", nargs="+")
    s.add_argument("--out", required=True, help="output directory")
    s.set_defaults(func=cmd_fetch)

    args = p.parse_args()
    if not args.cmd:
        p.print_help()
        return
    args.func(args)


if __name__ == "__main__":
    main()
