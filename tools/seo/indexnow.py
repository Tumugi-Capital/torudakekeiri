"""IndexNow で、サイトのページが更新されたことを検索エンジン（Bing など）へすぐ知らせる。

ChatGPT の検索は Bing を使っているため、Bing への反映が早いほど AI 検索にも早く載る。
sitemap.xml にあるページをまとめて知らせる（ページ数が少ないので毎回全部でよい）。

    python3 tools/seo/indexnow.py

鍵（キー）は公開してよい値で、リポジトリ直下の <キー>.txt に置いてある（IndexNow の仕組み）。
GitHub Actions（.github/workflows/indexnow.yml）が main への push のたびに実行する。
"""
from __future__ import annotations

import json
import pathlib
import re
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[2]
SITE = "https://tumugi-capital.github.io/torudakekeiri/"
ENDPOINT = "https://api.indexnow.org/indexnow"


def find_key() -> str:
    for path in ROOT.glob("*.txt"):
        text = path.read_text(encoding="utf-8").strip()
        if re.fullmatch(r"[0-9a-f]{32}", text) and path.stem == text:
            return text
    raise SystemExit("IndexNow の鍵のファイル（<キー>.txt）が見つかりません")


def sitemap_urls() -> list[str]:
    return re.findall(r"<loc>(.*?)</loc>", (ROOT / "sitemap.xml").read_text(encoding="utf-8"))


def main() -> None:
    key = find_key()
    urls = sitemap_urls()
    body = json.dumps({
        "host": "tumugi-capital.github.io",
        "key": key,
        "keyLocation": f"{SITE}{key}.txt",
        "urlList": urls,
    }).encode("utf-8")
    request = urllib.request.Request(ENDPOINT, data=body, method="POST",
                                     headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:   # noqa: S310（決まったURLにだけ送る）
            print(f"IndexNow: {response.status} ({len(urls)} URLs)")
    except urllib.error.HTTPError as exc:
        # 202=受付、200=成功。それ以外は理由を出して失敗にする（鍵のファイルがまだ公開されていない等）。
        print(f"IndexNow: {exc.code} {exc.read()[:300]!r}")
        sys.exit(1)


if __name__ == "__main__":
    main()
