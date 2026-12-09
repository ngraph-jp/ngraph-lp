#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""sitemap に載せたページに、サイトの中から行けるかの検査（行き止まりの逆＝入口の無いページ）。

なぜ作ったか（2026-12-10）:
  /film-kit/ を新設して sitemap にも入れたが、メニュー・フッター・ほかのページの
  どこからもリンクしていなかった（日英の切り替えで互いを指すだけ）。検索と QR から
  しか来られないページは、作っても見つからない。

決まり:
  sitemap の各 URL に、別のページからのリンクが1本以上あること。
  同じページの日英（/x/ と /en/x/）どうしのリンクは数えない。
  ブログ記事（/blog/<記事>）とアルケー（/cases/<社>）は一覧から行けるので対象外。

使い方:
    python scripts/reach_check.py    # 入口の無いページを列挙して exit 1
"""
import os
import re
import subprocess
import sys
from urllib.parse import unquote, urlparse

sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SKIP_PREFIX = ("scripts/", "_", "figures/", "tools/", "tests/")
SKIP_FILES = {"index-old.html", "ngraph-lp-v3.html"}
LISTED_ELSEWHERE = ("/blog/", "/en/blog/", "/cases/", "/en/cases/")
HREF_RE = re.compile(r'<a\b[^>]*?\bhref="([^"#?]*)', re.I)


def norm(path):
    """URL のパス → 比べる形（末尾の index.html と .html を落とし、ディレクトリは / で終える）。"""
    p = unquote(path)
    if p.endswith("index.html"):
        p = p[: -len("index.html")]
    elif p.endswith(".html"):
        p = p[: -len(".html")]
    return p or "/"


def twin(path):
    """日英を同じページとして扱う鍵。"""
    return path[3:] if path.startswith("/en/") else ("/" if path == "/en" else path)


def page_url(file):
    return norm("/" + file.replace(os.sep, "/"))


def main():
    out = subprocess.run(["git", "ls-files", "*.html"], cwd=ROOT, capture_output=True, encoding="utf-8").stdout
    files = [f for f in out.split() if not f.startswith(SKIP_PREFIX) and f not in SKIP_FILES]
    inbound = {}
    for f in files:
        src = page_url(f)
        text = open(os.path.join(ROOT, f), encoding="utf-8", errors="replace").read()
        for href in HREF_RE.findall(text):
            u = urlparse(href)
            if u.netloc and u.netloc not in ("ngraph.jp", "www.ngraph.jp"):
                continue
            if not u.path.startswith("/"):
                continue
            dst = norm(u.path)
            if twin(dst) != twin(src):
                inbound.setdefault(dst, set()).add(src)
    sitemap = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    locs = [norm(urlparse(u).path) for u in re.findall(r"<loc>([^<]+)</loc>", sitemap)]
    missing = [
        p for p in locs
        if p not in ("/", "/en/")
        and not any(p.startswith(x) and p != x for x in LISTED_ELSEWHERE)
        and not inbound.get(p)
    ]
    for p in missing:
        print(f"NG 入口なし: {p}  （メニュー・フッター scripts/chrome/ か、関係するページからリンクする）")
    if missing:
        print(f"入口の無いページ {len(missing)} 件")
        return 1
    print(f"OK sitemap の {len(locs)} 件すべてに、ほかのページからのリンクがある")
    return 0


if __name__ == "__main__":
    sys.exit(main())
