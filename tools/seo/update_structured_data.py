"""index.html の構造化データ（JSON-LD）を、ページの内容から作り直す。

AI検索（ChatGPT・Perplexity・Gemini・Google の AI による概要）や検索エンジンが、サービスの内容と
よくある質問を正しく読み取れるようにする。よくある質問はページの #faq から自動で集めるため、
FAQ を足したり直したりしたら、このスクリプトを実行し直す。

    python3 tools/seo/update_structured_data.py

ヘルプセンター（help.html）の「はじめに」の手順も、HowTo として同じスクリプトで作り直す。
"""
from __future__ import annotations

import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
INDEX = ROOT / "index.html"
SITE = "https://tumugi-capital.github.io/torudakekeiri/"
LINE_ADD_URL = "https://lin.ee/8zc0VBd"

# AI がそのまま引用できる、サービスの定義（ページ上部の「撮るだけ経理とは」と同じ内容）。
# 似た名前のサービス（人が記帳を代行する外注・飲食店向けの日報など）と AI が取り違えないよう、
# 運営会社・使う場所（LINE）・対象・「外注ではなくツール」であることを、定義の中に必ず入れる。
DEFINITION = (
    "撮るだけ経理は、紬キャピタル合同会社が運営する、LINEで使うAIの経理アシスタントです。LINEにレシート・領収書の"
    "写真やPDFの請求書を送るだけで、AIが日付・金額・支払先・勘定科目・税区分を読み取って仕訳の候補にし、"
    "確認したうえでMoney Forward クラウド会計・freee会計へ記帳できる、個人事業主・小規模事業者向けのサービスです。"
    "弥生会計向けのCSV出力にも対応し、月20回まで無料で試せます。人が記帳を代行する外注（BPO）サービスではなく、"
    "利用者がLINEで確かめて記帳するツールです。"
)

FEATURES = [
    "LINEに送ったレシート・領収書・PDF請求書をAIが読み取り、仕訳の候補を作成",
    "Money Forward クラウド会計・freee会計への記帳（PREMIUM）",
    "弥生会計の仕訳日記帳インポート形式のCSV出力（PREMIUM）",
    "8%と10%が混ざったレシートの税率ごとの内訳の読み取りと検算",
    "業種（11業種）に合わせた勘定科目の判断",
    "支払方法に応じた貸方科目（現金・事業用カード・個人カードの立替など）",
    "家事按分・外貨のレシート・複数枚のまとめて記帳・記帳の取り消し",
    "二重記帳の防止（通信が途切れたときも記帳済みかを確認）",
    "証憑の月ごと・年ごとのZIP保存と、日付・金額・取引先での検索",
    "税理士への資料の共有（証憑・一覧・仕訳CSVを1つのZIPにしてLINEで送る）",
    "領収書の無い支払い（電車代・慶弔費など）の出金伝票PDF",
    "売上・入金の記録と、会計ソフトへの記帳・入金の消し込み（PREMIUM）",
    "法人の受取配当金：配当金のお知らせ（PDF・写真）から、源泉所得税を分けて記帳（PREMIUM）",
    "受取配当等の益金不算入額の目安（銘柄ごとの区分）を入れた配当の集計表",
    "法人の株の売買：取引報告書（PDF）から、移動平均法の帳簿価額と売却損益まで計算して記帳（PREMIUM）",
    "決算用の株の売買の一覧と期末の持ち株の一覧（CSV）",
    "期末の決算整理の仕訳の提案：法人住民税の均等割（都道府県分・市町村分）、法人税等の計上（中間納付・源泉所得税の振替）",
    "インボイス登録番号は画面に表示しない",
]

OFFERS = [
    ("FREE（月20回まで無料）", "0", None),
    ("ENTRY（月額）", "550", "MON"),
    ("ENTRY（年払い）", "5500", "ANN"),
    ("PREMIUM（月額）", "1100", "MON"),
    ("PREMIUM（年払い）", "11000", "ANN"),
]


def _text(fragment: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", fragment))).strip()


def faq_items(page: str) -> list[tuple[str, str]]:
    section = re.search(r'<section\b[^>]*\bid="faq"[^>]*>(.*?)</section>', page, re.S)
    if not section:
        raise SystemExit("index.html に #faq が見つかりません")
    pairs = re.findall(r"<details\b[^>]*><summary\b[^>]*>((?:(?!</summary>).)*)</summary>\s*<p\b[^>]*>(.*?)</p>\s*</details>", section.group(1), re.S)
    return [(_text(q), _text(a)) for q, a in pairs]


def build(page: str) -> dict:
    org_id = SITE + "#organization"
    offers = []
    for name, price, unit in OFFERS:
        offer = {"@type": "Offer", "name": name, "price": price, "priceCurrency": "JPY"}
        if unit:
            offer["priceSpecification"] = {
                "@type": "UnitPriceSpecification", "price": price, "priceCurrency": "JPY",
                "referenceQuantity": {"@type": "QuantitativeValue", "value": 1, "unitCode": unit},
            }
        offers.append(offer)
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Organization",
                "@id": org_id,
                "name": "紬キャピタル合同会社",
                "url": "https://tumugi-capital.github.io/homepage/",
                "legalName": "紬キャピタル合同会社",
                "brand": {"@type": "Brand", "name": "撮るだけ経理", "url": SITE},
                "publishingPrinciples": SITE + "about.html",
                "sameAs": [LINE_ADD_URL],
                "knowsAbout": ["個人事業主の経理", "勘定科目", "インボイス制度", "家事按分", "受取配当金の仕訳",
                               "法人の株の売買の仕訳", "法人住民税の均等割", "会計ソフト（Money Forward・freee・弥生）への記帳"],
            },
            {
                "@type": "WebSite",
                "@id": SITE + "#website",
                "name": "撮るだけ経理",
                "url": SITE,
                "inLanguage": "ja",
                "publisher": {"@id": org_id},
            },
            {
                "@type": "SoftwareApplication",
                "@id": SITE + "#app",
                "name": "撮るだけ経理",
                "alternateName": ["とるだけけいり", "撮るだけ経理（LINEの経理アシスタント）", "撮るだけ経理 LINE"],
                "disambiguatingDescription": (
                    "LINE公式アカウントで使う、個人事業主・小規模事業者向けのAIの経理アシスタント（紬キャピタル合同会社）。"
                    "人が記帳を代行する外注サービスや、飲食店向けの日報サービスとは別のサービス。"
                ),
                "keywords": "撮るだけ経理, LINE, レシート, 領収書, 仕訳, AI, 個人事業主, 小規模法人, 資産管理会社, 受取配当金, 株の売買, 均等割, freee, Money Forward, 弥生会計",
                "provider": {"@id": org_id},
                "isAccessibleForFree": True,
                "applicationCategory": "BusinessApplication",
                "applicationSubCategory": "会計・経理（レシート読み取り・仕訳）",
                "operatingSystem": "LINE (iOS / Android / PC)",
                "url": SITE,
                "installUrl": LINE_ADD_URL,
                "description": DEFINITION,
                "featureList": FEATURES,
                "audience": {"@type": "BusinessAudience", "audienceType": "個人事業主・フリーランス・小規模事業者・資産管理会社などの小さな法人"},
                "inLanguage": "ja",
                "publisher": {"@id": org_id},
                "offers": offers,
            },
            {
                "@type": "FAQPage",
                "@id": SITE + "#faq",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in faq_items(page)
                ],
            },
        ],
    }


HELP = ROOT / "help.html"
HOWTO_ARTICLES = ("登録と初期設定（友だち追加〜プラン申込）", "まずは1枚送ってみる（基本の流れ）")


def help_howtos(page: str) -> list[dict]:
    """ヘルプの「はじめに」の手順（番号つきの記事）を HowTo にする（AIが「使い方は？」に手順で答えられるように）。"""
    howtos = []
    for title in HOWTO_ARTICLES:
        block = re.search(r"<span>" + re.escape(title) + r"</span>.*?<ol\b[^>]*>(.*?)</ol>", page, re.S)
        if not block:
            raise SystemExit(f"help.html に「{title}」の手順が見つかりません")
        steps = [_text(li) for li in re.findall(r"<li>(.*?)</li>", block.group(1), re.S)]
        howtos.append({
            "@type": "HowTo", "name": f"撮るだけ経理：{title}", "inLanguage": "ja",
            "step": [{"@type": "HowToStep", "position": i, "text": t} for i, t in enumerate(steps, start=1)],
        })
    return howtos


def build_help(page: str) -> dict:
    url = SITE + "help.html"
    return {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebPage", "@id": url, "name": "ヘルプセンター | 撮るだけ経理", "url": url, "inLanguage": "ja",
             "about": {"@id": SITE + "#app"}, "publisher": {"@id": SITE + "#organization"}},
            *help_howtos(page),
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "撮るだけ経理", "item": SITE},
                {"@type": "ListItem", "position": 2, "name": "ヘルプセンター", "item": url}]},
        ],
    }


def update_help() -> None:
    page = HELP.read_text(encoding="utf-8")
    block = '<script type="application/ld+json">\n' + json.dumps(build_help(page), ensure_ascii=False, indent=1) + "\n</script>"
    if '<script type="application/ld+json">' in page:
        page = re.sub(r'<script type="application/ld\+json">\n.*?\n</script>', lambda m: block, page, count=1, flags=re.S)
    else:
        page = page.replace("</head>", "  " + block + "\n</head>", 1)
    HELP.write_text(page, encoding="utf-8")
    print("updated: help.html HowTo")


def main() -> None:
    update_help()
    page = INDEX.read_text(encoding="utf-8")
    data = json.dumps(build(page), ensure_ascii=False, indent=1)
    new, n = re.subn(r'(<script type="application/ld\+json">\n).*?(\n</script>)',
                     lambda m: m.group(1) + data + m.group(2), page, count=1, flags=re.S)
    if n != 1:
        raise SystemExit("JSON-LD の場所が見つかりません")
    INDEX.write_text(new, encoding="utf-8")
    print(f"updated: FAQ {len(build(page)['@graph'][3]['mainEntity'])} 件")


if __name__ == "__main__":
    main()
