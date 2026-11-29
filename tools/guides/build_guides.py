"""解説ページ（guide-*.html）を作り直す。文章を直すときはこのファイルを直して実行する。

    python3 tools/guides/build_guides.py .

ページの見た目はヘルプセンターと同じ（assets/tailwind.css・assets/subpage.css）。
構造化データ（Article・FAQPage・BreadcrumbList）も一緒に作る。
"""
import json, pathlib, sys
ROOT = pathlib.Path(sys.argv[1])
SITE = "https://tumugi-capital.github.io/torudakekeiri/"
LINE = "https://lin.ee/8zc0VBd"

HEAD = """<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8" />
  <meta name="color-scheme" content="only light" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} | 撮るだけ経理</title>
  <link rel="canonical" href="{url}" />
  <meta name="description" content="{desc}" />
  <meta property="og:title" content="{title} | 撮るだけ経理" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:type" content="article" />
  <meta property="og:url" content="{url}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta property="og:image" content="https://tumugi-capital.github.io/torudakekeiri/og-image.png?v=2" />
  <meta name="twitter:image" content="https://tumugi-capital.github.io/torudakekeiri/og-image.png?v=2" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&family=Noto+Serif+JP:wght@600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="./assets/tailwind.css" />
  <style>
    body {{
      font-family: 'Noto Sans JP', 'Hiragino Sans', 'Hiragino Kaku Gothic ProN', sans-serif;
      -webkit-font-smoothing: antialiased; line-break: strict; word-break: normal; overflow-wrap: anywhere;
    }}
    h1, h2 {{ font-family: 'Noto Serif JP', 'Hiragino Mincho ProN', 'Yu Mincho', serif; letter-spacing: 0.04em; }}
    p, li, h1, h2, h3 {{ text-wrap: pretty; }}
    .dot-bg {{ background-image: radial-gradient(rgba(63, 98, 82, 0.14) 1.2px, transparent 1.2px); background-size: 18px 18px; }}
    .cmd {{ display: inline-block; border-radius: 9999px; background: #eee9df; padding: 1px 10px; font-weight: 700; color: #263f35; font-size: 0.85em; }}
    table.guide-table {{ width: 100%; border-collapse: collapse; font-size: 0.875rem; }}
    table.guide-table th, table.guide-table td {{ border-bottom: 1px solid #efe6d6; padding: 8px 6px; text-align: left; vertical-align: top; }}
    table.guide-table th {{ color: #1f3a2f; white-space: nowrap; }}
  </style>
  <link rel="stylesheet" href="assets/subpage.css" />
  <script type="application/ld+json">
{jsonld}
  </script>
</head>
<body class="bg-brand-50 text-stone-700 leading-relaxed tracking-wide">

  <nav class="sticky top-0 z-50 border-b border-brand-100 bg-white/95 px-4 py-3 backdrop-blur">
    <div class="mx-auto flex max-w-2xl items-center justify-between gap-3">
      <a href="./" class="flex items-center gap-2 text-sm font-extrabold text-stone-800"><i class="brand-mark" aria-hidden="true">⌁</i>撮るだけ経理</a>
      <a href="./" class="rounded-full bg-brand-100 px-4 py-1.5 text-xs font-bold text-brand-700 transition hover:bg-brand-200">← サービス紹介へ戻る</a>
    </div>
  </nav>

  <header class="relative overflow-hidden page-hero px-4 pb-10 pt-10 text-center shadow-sm dot-bg">
    <div class="relative mx-auto max-w-2xl">
      <span class="page-eyebrow">{eyebrow}</span>
      <h1 class="text-2xl font-extrabold text-stone-800 sm:text-3xl">{title}</h1>
      <p class="mt-3 text-sm leading-7 text-stone-600">{lead}</p>
    </div>
  </header>

  <main class="mx-auto max-w-2xl px-4 pb-16 pt-4">
{body}
    <section class="pt-10">
      <div class="rounded-3xl border border-brand-100 bg-white p-5 text-sm leading-8 text-stone-600 shadow-sm">
        <h2 class="text-lg font-extrabold text-stone-800">撮るだけ経理を試してみる</h2>
        <p class="mt-3">撮るだけ経理は、LINEにレシート・領収書の写真やPDFの請求書を送るだけで、AIが仕訳の候補を作り、確認したうえでMoney Forward クラウド会計・freee会計へ記帳できる経理アシスタントです。月20回まで無料で試せます（クレジットカード登録不要）。</p>
        <p class="mt-3"><a href="{line}" class="font-bold text-brand-600 underline">LINEで友だち追加して試す</a>　／　<a href="./help.html" class="font-bold text-brand-600 underline">ヘルプセンター</a>　／　<a href="./#pricing" class="font-bold text-brand-600 underline">料金プラン</a></p>
      </div>
{disclaimer}
{others}
    </section>
  </main>
</body>
</html>
"""

def section(h2, inner):
    return f"""    <section class="pt-10">
      <h2 class="text-lg font-extrabold text-stone-800">{h2}</h2>
      <div class="mt-4 rounded-3xl border border-brand-100 bg-white p-5 text-sm leading-8 text-stone-600 shadow-sm">
{inner}
      </div>
    </section>
"""

def ul(items): return '        <ul class="list-disc space-y-1 pl-5">\n' + "".join(f"          <li>{i}</li>\n" for i in items) + "        </ul>"
def ol(items): return '        <ol class="list-decimal space-y-2 pl-5">\n' + "".join(f"          <li>{i}</li>\n" for i in items) + "        </ol>"
MT3 = ' class="mt-3"'
def p(t, first=False): return f'        <p{"" if first else MT3}>{t}</p>'
def stack(rows):
    """スマホで読みやすいよう、表ではなく「見出し＋箇条書き」で並べる（各行の2列目は「／」区切り）。"""
    out = []
    for i, (name, items) in enumerate(rows):
        cls = "font-bold text-stone-800" + ("" if i == 0 else " mt-6")
        out.append(f'        <h3 class="{cls}">{name}</h3>')
        out.append(ul([x.strip() for x in items.split("／")]))
    return "\n".join(out)


def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'        <table class="guide-table"><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table>'

GUIDES = []

GUIDES.append(dict(
    file="guide-line-receipt.html",
    title="個人事業主がLINEでレシートを整理する方法",
    desc="個人事業主・フリーランスが、たまりがちなレシート・領収書をLINEで整理し、会計ソフトへ記帳するまでの流れと、月末に困らないためのコツをまとめました。",
    lead="レシートは「その日のうちに撮って送る」だけ。<br />月末にまとめて入力する手間を減らす方法をまとめました。",
    faq=[
        ("レシートを整理するいちばん簡単な方法は？", "受け取ったその日のうちにスマホで撮り、記録に残すことです。撮るだけ経理なら、LINEに写真を送るだけで、AIが日付・金額・支払先・勘定科目・税区分を読み取って仕訳の候補にします。"),
        ("専用のアプリは必要ですか？", "撮るだけ経理は、いつものLINEで使えます。アプリのインストールは不要で、友だち追加するだけで始められます。"),
        ("会計ソフトへの入力も自動になりますか？", "PREMIUMプランでは、読み取った内容を確認したうえで、Money Forward クラウド会計・freee会計へ記帳できます。弥生会計向けにはCSVを出力できます。AIが勝手に記帳することはありません。"),
    ],
    sections=[
        ("レシートがたまる原因", "\n".join([
            p("個人事業主・フリーランスの経理で多い悩みは、レシートが財布や引き出しにたまり、月末や確定申告の前にまとめて入力することになる、というものです。時間がたつほど、次のようなことが起きやすくなります。", True),
            ul(["何の支払いだったか（用途・相手）を思い出せない", "感熱紙の文字が薄くなって読めない", "入力の量が多く、本業の時間が削られる", "同じレシートを二重に入力してしまう"]),
        ])),
        ("LINEで整理する流れ", "\n".join([
            p("撮るだけ経理を使うと、次の流れでレシートを整理できます。", True),
            ol([
                f'<a href="{LINE}" class="font-bold text-brand-600 underline">LINEで友だち追加</a>する（アプリのインストールは不要）。',
                "レシートを受け取ったら、その場でスマホの標準カメラで撮る。",
                "LINEのメニューの「写真を送る」から送る（何枚かまとめて選べます）。PDFの請求書は、ファイルのまま送れます。",
                "AIが日付・金額・支払先・勘定科目・税区分を読み取り、確認のカードを返します。違うところは「科目を変更」などのボタンで直します。",
                "支払方法（現金・事業用カード・個人カードなど）を選び、Money Forward・freee へ記帳します（PREMIUM）。弥生会計を使っている方は、月ごとにCSVを出力して取り込みます。",
            ]),
        ])),
        ("月末に困らないためのコツ", "\n".join([
            ul([
                "<strong>その日のうちに送る：</strong>用途を覚えているうちなら、科目の判断も正確になります。",
                "<strong>用途はメモで添える：</strong>「メモ: A社との打ち合わせ」のように先に送っておくと、科目の判断に生かせます。",
                "<strong>飲食は相手と人数を残す：</strong>会議費・交際費の判断の根拠になります。撮るだけ経理では、LINEで送った参加者を摘要に残せます。",
                "<strong>私用の買い物は外す：</strong>「経費にしない」で除外しておけば、帳簿に混ざりません。",
                "<strong>月末に残りを確認する：</strong>LINEで<span class=\"cmd\">未処理</span>と送ると、まだ記帳していないレシートを確認できます。",
            ]),
        ])),
        ("紙のレシートの保管について", "\n".join([
            p("写真で記録しても、紙の原本をいつ捨ててよいかは、電子帳簿保存法の要件（スキャナ保存の要件など）によって変わります。原本の扱いに迷うときは、ヘルプセンターの説明や、税理士等の専門家の案内を確認してください。", True),
        ])),
    ],
))

GUIDES.append(dict(
    file="guide-industry-accounts.html",
    title="業種別・よくある経費と勘定科目の考え方",
    desc="飲食店・小売・建設・美容・IT・運送・士業・医療介護・農業・教室など、個人事業主の業種ごとに、よくある経費と勘定科目の考え方をまとめました。飲食店の食材は仕入高？といった疑問にも答えます。",
    lead="同じような買い物でも、業種によって合う科目は変わります。<br />業種ごとのよくある経費と、科目の考え方の目安です。",
    faq=[
        ("飲食店が買った食材は、どの勘定科目ですか？", "料理の材料として使う肉・魚・野菜・調味料などは「仕入高」にするのが一般的です。社内の差し入れなら福利厚生費、取引先への贈答なら交際費、私用なら経費にしません。"),
        ("ネットショップの梱包材や送料は、どの勘定科目ですか？", "段ボール・緩衝材などの梱包材や、商品を発送した送料は「荷造運賃」にするのが一般的です。"),
        ("運送業のガソリン代は、どの勘定科目ですか？", "仕事で使う車のガソリン・軽油・オイル交換・洗車・車検などは「車両費」、高速道路の料金・駐車場代は「旅費交通費」にするのが一般的です。"),
        ("農業の種や肥料は、どの勘定科目ですか？", "青色申告決算書（農業所得用）では、種・苗は「種苗費」、肥料は「肥料費」、農薬は「農薬衛生費」、家畜のえさは「飼料費」などの科目があります。"),
    ],
    sections=[
        ("業種で科目が変わる理由", p("たとえば「ホームセンターで木材を買った」場合、建設業の方なら工事に使う材料（仕入高）ですが、ほかの業種の方なら備品や消耗品かもしれません。勘定科目は、何を買ったかだけでなく、事業の中で何に使うかで決まります。下の一覧は、業種ごとによくある経費と科目の目安です。", True)),
        ("業種別の早見表", stack([
            ["飲食店", "料理の材料（肉・魚・野菜・調味料）→ 仕入高／割り箸・洗剤・ラップ → 消耗品費／ガス・電気・水道 → 水道光熱費／グルメサイトの掲載料 → 広告宣伝費"],
            ["小売・ネットショップ", "販売する商品 → 仕入高／梱包材・発送の送料 → 荷造運賃／販売手数料・決済手数料 → 支払手数料／広告 → 広告宣伝費"],
            ["建設・工事・職人", "工事に使う資材・部材・塗料 → 仕入高／10万円未満の工具・作業着 → 消耗品費／仕事の車のガソリン → 車両費／資材置き場の賃料 → 地代家賃"],
            ["美容・理容・サロン", "施術に使うカラー剤・パーマ液・ネイル材料 → 仕入高／タオル・清掃用品 → 消耗品費／店舗の賃料 → 地代家賃／掲載サイトの料金 → 広告宣伝費"],
            ["IT・Web・デザイン・ライター", "クラウド・ソフトの月額 → 通信費または支払手数料／仕事の本・資料 → 新聞図書費／コワーキングの利用料 → 地代家賃／10万円未満の周辺機器 → 消耗品費"],
            ["運送・配達・ドライバー", "ガソリン・オイル・洗車・車検 → 車両費／高速代・駐車場 → 旅費交通費／梱包材 → 荷造運賃"],
            ["士業・コンサル・講師", "専門書・法令集 → 新聞図書費／セミナー参加費 → 研修費／打ち合わせの飲食 → 会議費／貸会議室 → 会議費または地代家賃"],
            ["医療・介護", "手袋・マスク・消毒液など → 消耗品費／提供・販売する医薬品や介護用品 → 仕入高／施設の賃料 → 地代家賃／電気・水道 → 水道光熱費"],
            ["農業", "種・苗 → 種苗費／肥料 → 肥料費／農薬 → 農薬衛生費／家畜のえさ → 飼料費／10万円未満の農具 → 消耗品費／出荷の段ボール・送料 → 荷造運賃"],
            ["教室・スクール", "生徒に配る教材 → 仕入高／教室の文房具・備品 → 消耗品費／教室の賃料 → 地代家賃／生徒募集のチラシ → 広告宣伝費"],
        ])),
        ("迷いやすいポイント", ul([
            "<strong>10万円以上の物：</strong>工具・パソコンなどは、金額によって消耗品費ではなく資産（減価償却）になることがあります。",
            "<strong>私用との共用：</strong>自宅兼事務所の家賃・電気代などは、事業で使う割合だけを経費にします（家事按分）。",
            "<strong>食べ物：</strong>同じ食べ物でも、材料なら仕入高、会議なら会議費、取引先との飲食なら交際費、社内なら福利厚生費と、使い道で変わります。",
            "<strong>会計ソフトの科目名：</strong>会計ソフトや事業所によって、科目の名前が少し違うことがあります（例：地代家賃と賃借料）。",
        ])),
        ("撮るだけ経理での使い方", "\n".join([
            p("撮るだけ経理では、はじめに業種（11業種）を選んでおくと、上のような業種ごとの考え方をAIの判断材料にします。業種と関係のない私用の買い物は、業種に寄せずに内容どおりに判断します。", True),
            p("業種を変えるときは、LINEで<span class=\"cmd\">業種</span>と送ってください。読み取った科目は、記帳の前に「科目を変更」でいつでも直せます。"),
        ])),
    ],
))

GUIDES.append(dict(
    file="guide-accounting-software.html",
    title="freee・Money Forward・弥生へレシートを取り込む方法",
    desc="レシート・領収書を freee会計・Money Forward クラウド会計・弥生会計へ取り込む方法を、撮るだけ経理（LINE）を使う手順で説明します。連携のしかた、記帳の流れ、弥生会計へのCSVの取り込みまでまとめました。",
    lead="LINEに送ったレシートを、お使いの会計ソフトへ。<br />freee・Money Forward・弥生それぞれの取り込み方です。",
    faq=[
        ("LINEからfreee会計に記帳できますか？", "撮るだけ経理のPREMIUMプランで、LINEで「freee連携」と送って連携すると、読み取ったレシートを確認したうえでfreee会計へ取引として登録できます。領収書の画像はファイルボックスへアップロードします。"),
        ("LINEからMoney Forward クラウド会計に記帳できますか？", "撮るだけ経理のPREMIUMプランで、LINEで「連携」と送って連携すると、読み取ったレシートを確認したうえでMoney Forward クラウド会計へ仕訳を登録できます。レシートの画像は証憑として仕訳に添付します。"),
        ("弥生会計にも取り込めますか？", "撮るだけ経理のPREMIUMプランで、LINEで「CSV出力」と送ると、その月の確定済みの仕訳を弥生会計の仕訳日記帳のインポート形式のCSVで出力できます。"),
    ],
    sections=[
        ("3つの会計ソフトの取り込み方の違い", stack([
            ["Money Forward クラウド会計", "連携して、仕訳を直接登録します／レシートの画像は、証憑として仕訳に添付します"],
            ["freee会計", "連携して、取引を直接登録します／レシートの画像は、ファイルボックスへアップロードします"],
            ["弥生会計", "月ごとにCSVを出力して、弥生会計で取り込みます／レシートの画像はCSVには含まれません"],
        ])),
        ("Money Forward クラウド会計の場合", ol([
            "LINEで<span class=\"cmd\">連携</span>と送り、表示されるボタンから Money Forward にログインして、連携を許可します。",
            "レシートの写真を送り、読み取り結果を確かめます。違うところはボタンで直します。",
            "支払方法を選び、「MFに記帳する」を押します。仕訳が登録され、レシートの画像が添付されます。",
            "間違えたときは、LINEで<span class=\"cmd\">取り消し</span>と送ると、直前の記帳を Money Forward から削除して未処理に戻せます。",
        ])),
        ("freee会計の場合", ol([
            "LINEで<span class=\"cmd\">freee連携</span>と送り、表示されるボタンから freee にログインして、連携を許可します。",
            "レシートの写真を送り、読み取り結果を確かめます。",
            "支払方法を選び、freee への登録ボタンを押します。取引が登録され、領収書の画像がファイルボックスにアップロードされます。",
        ])),
        ("弥生会計の場合", "\n".join([
            ol([
                "レシートの写真を送り、読み取り結果を確かめて確定します。",
                "LINEで<span class=\"cmd\">CSV出力</span>と送ると、その月の確定済みの仕訳のCSVが届きます。「CSV出力 2026-11」のように月を指定することもできます。",
                "弥生会計の仕訳日記帳のインポート機能で、そのCSVを取り込みます。",
            ]),
            p("取り込む前に、弥生会計に同じ名前の勘定科目・税区分があるかを確かめてください。"),
        ])),
        ("記帳の前に確認できるので安心", ul([
            "AIが勝手に記帳することはありません。必ず内容を確かめてから記帳します。",
            "同じレシートを二重に記帳しないよう確認をはさみます。記帳の途中で通信が途切れたときも、会計ソフトに記帳済みかを確かめてからお知らせします。",
            "8%と10%が混ざったレシートは、税率ごとに分けて記帳します。",
            "インボイスの登録番号は、LINEの画面に表示しません。",
        ])),
    ],
))

GUIDES.append(dict(
    file="guide-household-split.html",
    title="家事按分のやり方（自宅の家賃・電気代・スマホ代）",
    desc="自宅兼事務所の家賃や電気代、スマホ代など、事業と私用が混ざる支出を経費にする「家事按分」のやり方を、割合の決め方の例と一緒にまとめました。LINEで按分して記帳する方法も紹介します。",
    lead="事業と私用が混ざる支出は、事業で使った分だけを経費に。<br />割合の決め方と、記帳のしかたをまとめました。",
    faq=[
        ("家事按分とは何ですか？", "自宅の家賃・電気代・スマホ代など、事業と私用の両方に使う支出のうち、事業で使った割合の分だけを経費にすることです。"),
        ("按分の割合はどう決めればよいですか？", "家賃なら仕事に使う部屋の面積、電気代なら仕事で使う時間、スマホ代なら仕事で使う時間や通話の割合など、説明できる基準で決めます。決めた根拠はメモに残しておきます。"),
        ("撮るだけ経理で按分できますか？", "できます。読み取り結果の「家事按分する」ボタンで、事業で使う割合（10%〜90%、または数字の入力）を選ぶと、その割合の金額で記帳します。同じ支払先の2回目からは、前回の割合をワンタップで使えます。"),
    ],
    sections=[
        ("家事按分が必要な支出の例", ul([
            "<strong>自宅兼事務所の家賃：</strong>仕事に使う部屋の面積の割合など",
            "<strong>電気代：</strong>仕事で使う時間や、使う部屋の割合など",
            "<strong>インターネット・スマホ代：</strong>仕事で使う時間の割合など",
            "<strong>車の費用（ガソリン・保険など）：</strong>仕事で走った距離や日数の割合など",
        ])),
        ("割合の決め方のポイント", ul([
            "<strong>説明できる基準で決める：</strong>面積・時間・距離・日数など、数字で説明できる基準にします。",
            "<strong>根拠をメモに残す：</strong>「8畳のうち仕事部屋が4畳で50%」のように、決めた理由を残しておきます。",
            "<strong>毎回同じ割合で：</strong>同じ支出は、基本的に毎月同じ割合で按分します。使い方が変わったら見直します。",
            "<strong>私用の割合が大きいものは慎重に：</strong>事業で使っていることを説明しにくい支出は、無理に経費にしないようにします。",
        ])),
        ("撮るだけ経理で按分する方法", "\n".join([
            ol([
                "電気代の領収書や、家賃の請求書をLINEに送ります（PDFの請求書もそのまま送れます）。",
                "読み取り結果の「家事按分する」ボタンを押します。",
                "事業で使う割合（10%〜90%）を選びます。ほかの割合は数字で送れます。",
                "按分した金額で記帳します。摘要には「家事按分50%（全額12,000円）」のように、全額と割合が残ります。",
            ]),
            p("同じ支払先の2回目からは、前回と同じ割合をワンタップで使えます。割合を変えたいときは、もう一度選び直してください。"),
        ])),
    ],
))

GUIDES.append(dict(
    file="guide-invoice-basics.html",
    title="インボイス制度とレシートの見方（登録番号・経過措置）",
    desc="インボイス制度で、レシートや領収書のどこを見ればよいか、登録番号（T＋13桁）があるときとないときで記帳がどう変わるか、経過措置の割合までをまとめました。",
    lead="レシートに登録番号があるか、ないか。<br />インボイス制度で記帳がどう変わるかの基本です。",
    faq=[
        ("インボイスかどうかは、レシートのどこで分かりますか？", "「T」から始まる13桁の登録番号（適格請求書発行事業者の登録番号）が印字されているかで分かります。あわせて、税率ごとの金額や消費税額が書かれているかも確かめます。"),
        ("登録番号がないレシートは、経費にできないのですか？", "経費（所得税・法人税の必要経費や損金）にはできます。変わるのは消費税の計算で、登録番号がない取引は、仕入税額控除が経過措置の割合（例：70%）に限られます。免税事業者や簡易課税の方は、影響が小さい・ないこともあります。"),
        ("撮るだけ経理では登録番号をどう扱いますか？", "登録番号の有無を読み取り、登録番号がない取引は、取引日に応じた経過措置の割合で記帳できるようにしています。登録番号そのものは、LINEの画面には表示しません。"),
    ],
    sections=[
        ("レシートで見るところ", ul([
            "<strong>登録番号：</strong>「T」＋13桁の数字。適格請求書発行事業者の登録番号です。",
            "<strong>税率ごとの金額：</strong>8%（軽減税率）と10%の対象の金額が分かれているか。",
            "<strong>消費税額：</strong>税率ごとの消費税額が書かれているか。",
            "<strong>日付・お店の名前：</strong>いつ、どこで買ったか。",
        ])),
        ("登録番号があるとき・ないとき", "\n".join([
            stack([
                ["登録番号がある（インボイス）", "消費税の計算で、仕入税額控除を全額受けられます"],
                ["登録番号がない", "経費にはできます／仕入税額控除は経過措置の割合に限られます"],
            ]),
            p("経過措置の割合は、取引日によって変わります。撮るだけ経理では、次の割合で記帳します（令和8年度の税制改正による見直し後の割合）。"),
            ul([
                "2026年9月30日まで：80%",
                "2026年10月1日〜2028年9月30日：70%",
                "2028年10月1日〜2030年9月30日：50%",
                "2030年10月1日から：30%",
            ]),
            p("制度は見直されることがあります。最新の内容は、国税庁の案内でご確認ください。"),
        ])),
        ("免税事業者・簡易課税の方は", p("消費税の免税事業者の方は、消費税の申告がないため、登録番号の有無で納める税額は変わりません。簡易課税の方は、売上から消費税額を計算するため、仕入れの登録番号の有無は計算に影響しません。撮るだけ経理では、最初の設定で課税方式（免税事業者・簡易課税・原則課税）を選べます。", True)),
        ("撮るだけ経理での扱い", ul([
            "レシート・請求書の登録番号の有無を読み取ります。",
            "登録番号がない取引は、取引日に応じた経過措置の割合で記帳できるようにし、その旨をお知らせします。",
            "登録番号から正式な会社名を調べ、店名の読み違いを直します。",
            "登録番号そのものは、LINEの画面に表示しません。会計ソフトにも転記しません。",
        ])),
    ],
))

GUIDES.append(dict(
    file="guide-tax-return-checklist.html",
    title="確定申告前のレシート整理チェックリスト",
    desc="個人事業主・フリーランスが確定申告の前に確認したい、レシート・領収書の整理のチェックリストです。記帳もれ、私用の混在、科目の確認、按分、年間の集計までを順に確かめられます。",
    lead="確定申告の前に、レシートの整理で確かめたいこと。<br />上から順に確認できるチェックリストです。",
    faq=[
        ("確定申告の前に、レシートで何を確認すればよいですか？", "記帳していないレシートが残っていないか、私用の支出が混ざっていないか、科目や税率が正しいか、家事按分の割合が妥当か、1年分の合計に違和感がないかを確かめます。"),
        ("記帳していないレシートを探す方法は？", "撮るだけ経理では、LINEで「未処理」と送ると、まだ記帳していないレシートを確認できます。年末には、未記帳のレシートが残っていればお知らせします。"),
        ("1年分の経費を科目ごとに確認できますか？", "撮るだけ経理では、LINEで「年間集計」と送ると、1年分の経費を勘定科目ごとの合計で確認できます。法人の方は決算月を設定すると、決算期で集計します。"),
    ],
    sections=[
        ("チェックリスト", ol([
            "<strong>記帳もれはないか：</strong>財布・引き出し・メールに、まだ記帳していないレシートや請求書が残っていないか。撮るだけ経理なら<span class=\"cmd\">未処理</span>で確認できます。",
            "<strong>私用の支出が混ざっていないか：</strong>家族の買い物や、私用の飲食が経費に入っていないか。",
            "<strong>二重に記帳していないか：</strong>レシートとカードの控えの両方を記帳していないか。",
            "<strong>科目は合っているか：</strong>10万円以上の物（資産になることがある）、飲食（会議費・交際費・福利厚生費）、食材（仕入高）などを確かめる。",
            "<strong>税率は合っているか：</strong>8%と10%が混ざったレシートが、税率ごとに分かれているか。",
            "<strong>家事按分の割合は妥当か：</strong>家賃・電気代・スマホ代などの割合と、その根拠のメモがあるか。",
            "<strong>1年分の合計に違和感はないか：</strong>科目ごとの合計を、前の年や感覚と比べる。撮るだけ経理なら<span class=\"cmd\">年間集計</span>で確認できます。",
            "<strong>会計ソフトと見比べる：</strong>会計ソフトの帳簿と、レシートの合計が合っているか。弥生会計の方は、月ごとの<span class=\"cmd\">CSV出力</span>の取り込みもれがないか。",
        ])),
        ("間違いを見つけたら", ul([
            "記帳の前なら、読み取り結果の「科目を変更」「税区分を変更」「金額を変更」などで直せます。",
            "Money Forward・freee へ記帳した直後なら、LINEで<span class=\"cmd\">取り消し</span>と送ると、記帳を取り消して未処理に戻せます。",
            "月締めをした期間など、会計ソフト側で消せない記帳は、会計ソフトの画面で直してください。",
        ])),
        ("年の途中からの習慣にする", p("確定申告の前にまとめて整理するのは大変です。レシートは受け取った日に撮って送り、月末に<span class=\"cmd\">未処理</span>で残りを確認する習慣にすると、申告の前の作業がぐっと減ります。", True)),
    ],
))


GUIDES.append(dict(
    file="about.html",
    group="about",
    page_type="AboutPage",
    title="運営者とデータの扱いについて",
    desc="撮るだけ経理の運営会社、サービスの目的、レシート・会計ソフトの連携情報などのデータの扱い、お問い合わせ先をまとめています。",
    lead="撮るだけ経理を運営している会社と、<br />お預かりするデータの扱いについてのご案内です。",
    faq=[
        ("撮るだけ経理は誰が運営していますか？", "紬キャピタル合同会社が運営しています。会社の情報は運営会社サイト、販売条件は特定商取引法に基づく表記でご確認いただけます。"),
        ("送ったレシートの画像は公開されますか？", "公開されません。お預かりしたレシート・請求書の画像は外部に公開されない場所に保管し、閲覧は有効期限つきのURLからに限っています。"),
        ("AIが勝手に会計ソフトへ記帳することはありますか？", "ありません。読み取った内容は、利用者が確認したうえで記帳します。確認せずに会計ソフトへ書き込むことはありません。"),
        ("問い合わせはどこからできますか？", "LINEで「お問い合わせ」と送ってください。エラーが出たときは、表示されたエラーIDを送っていただくと、確認が早くなります。"),
    ],
    sections=[
        ("運営会社", "\n".join([
            p('撮るだけ経理は、<a href="https://tumugi-capital.github.io/homepage/" class="font-bold text-brand-600 underline">紬キャピタル合同会社</a>が運営しています。', True),
            p('販売事業者・料金・解約などの条件は、<a href="./tokushoho.html" class="font-bold text-brand-600 underline">特定商取引法に基づく表記</a>をご覧ください。'),
        ])),
        ("サービスの目的", "\n".join([
            p("個人事業主・フリーランス・小規模事業者の方が、いつものLINEだけで、レシート・領収書・請求書の入力を済ませられるようにすることです。専用のアプリや難しい設定は使わず、写真を送って、確かめて、記帳するまでを短くすることを目指しています。", True),
            p("本サービスは会計入力を補助するサービスです。税務申告、税務代理、税務相談、会計監査、法的助言は提供していません。"),
        ])),
        ("データの扱い", ul([
            "<strong>レシート・請求書の画像：</strong>外部に公開されない場所に保管し、閲覧は有効期限つきのURLからに限っています。",
            "<strong>会計ソフトとの連携：</strong>Money Forward・freee とは、利用者ご本人の許可（OAuth）を得て連携します。連携の鍵（トークン）は暗号化して保管しています。",
            "<strong>記帳：</strong>読み取った内容は、利用者が確認してから記帳します。AIが勝手に記帳することはありません。",
            "<strong>インボイス登録番号：</strong>LINEの画面には表示せず、会計ソフトにも転記しません。",
            "<strong>AIの利用：</strong>読み取りには、OpenAI などのAIサービスを利用しています。",
            "<strong>データの削除：</strong>LINEで「データ削除」と送ると、お預かりしたデータを削除できます。",
        ])),
        ("お問い合わせ", "\n".join([
            p("LINEで<span class=\"cmd\">お問い合わせ</span>と送ってください。エラーが出たときは、表示されたエラーIDをそのまま送っていただくと、確認が早くなります。", True),
            p('詳しくは、<a href="./privacy.html" class="font-bold text-brand-600 underline">プライバシーポリシー</a>・<a href="./terms.html" class="font-bold text-brand-600 underline">利用規約</a>もご覧ください。'),
        ])),
    ],
))

GUIDES.append(dict(
    file="for-restaurants.html",
    group="industry",
    title="飲食店の経理を、LINEで",
    desc="飲食店のオーナー・個人経営の方向け。食材の仕入れ、割り箸や洗剤などの消耗品、打ち合わせの飲食まで、レシートをLINEに送るだけで仕訳の候補にし、Money Forward・freee へ記帳できます。",
    lead="食材の仕入れのレシートも、LINEに送るだけ。<br />飲食店の経理でよくある手間を減らします。",
    faq=[
        ("食材のレシートは仕入高になりますか？", "業種を「飲食店」に設定すると、精肉店・青果店・業務スーパーなどの食材のレシートを、最初から仕入高にします。違うときは「科目を変更」で直せます。"),
        ("お店で使う消耗品と食材が一緒のレシートは？", "税率ごと（8%と10%）に分けて読み取ります。科目は、読み取り結果を確かめて必要なら直してから記帳します。"),
        ("毎日のように同じお店で仕入れます。毎回操作が必要ですか？", "一度「仕入」にしたお店や、選んだ支払方法を覚えるため、2回目からは確認するだけで記帳できます。"),
    ],
    sections=[
        ("飲食店の経理でよくある悩み", ul([
            "毎日の仕入れのレシートがたまり、月末にまとめて入力している",
            "食材（8%）と消耗品・お酒（10%）が1枚のレシートに混ざっている",
            "食材が仕入なのか、差し入れなのか、私用なのか、後から分からなくなる",
        ])),
        ("撮るだけ経理でできること", ul([
            "<strong>食材は用途を聞いて仕入高に：</strong>精肉店・青果店などのレシートは「お店の材料・仕入／社内の差し入れ／取引先への贈答／私用」から選べます。業種を「飲食店」にすると、最初から仕入高にします。",
            "<strong>お店を覚える：</strong>一度「仕入」にしたお店は、次から質問せずに仕入高にします。支払方法も覚えます。",
            "<strong>8%と10%を分けて記帳：</strong>税率ごとの内訳を読み取り、印字の消費税額と照らし合わせて確かめます。",
            "<strong>打ち合わせの飲食：</strong>参加者をLINEで送ると摘要に残せます。1人あたりの金額の目安も出します。",
            "<strong>そのほかの経費：</strong>ガス・電気・水道は水道光熱費、グルメサイトの掲載料は広告宣伝費など、飲食店でよくある科目にも対応しています。",
        ])),
        ("始め方", ol([
            f'<a href="{LINE}" class="font-bold text-brand-600 underline">LINEで友だち追加</a>します（月20回まで無料、クレジットカード登録不要）。',
            "最初の設定で、業種に「飲食店」を選びます（あとから「業種」と送っても変えられます）。",
            "仕入れのレシートを撮って送ります。Money Forward・freee への記帳は PREMIUM プランで使えます。",
        ])),
    ],
))

GUIDES.append(dict(
    file="for-beauty-salons.html",
    group="industry",
    title="美容室・サロンの経費管理を、LINEで",
    desc="美容室・理容室・ネイル・エステなどのサロン向け。カラー剤やシャンプーなどの材料、店舗の家賃・光熱費、掲載サイトの料金まで、レシートをLINEに送るだけで仕訳の候補にし、会計ソフトへ記帳できます。",
    lead="材料の仕入れも、店舗の固定費も、LINEに送るだけ。<br />サロンの経費管理の手間を減らします。",
    faq=[
        ("カラー剤やシャンプーなど、施術に使う材料の科目は？", "業種を「美容・理容・サロン」にすると、施術に使う材料は仕入高、タオルや清掃用品は消耗品費、という考え方を読み取りに生かします。"),
        ("自宅サロンの家賃や電気代はどうしますか？", "「家事按分する」ボタンで、事業で使う割合を選ぶと、その割合の金額で記帳します。同じ支払先の2回目からは、前回の割合をワンタップで使えます。"),
        ("スタッフへの差し入れは？", "従業員がいる設定なら、社内向けの差し入れは福利厚生費の候補を出します。従業員の有無は「従業員設定」で変えられます。"),
    ],
    sections=[
        ("サロンの経費でよくある悩み", ul([
            "材料・備品・店舗の費用など、種類の違うレシートが多い",
            "ディーラーからの請求書（PDF）と、店頭で買ったレシートが混ざる",
            "自宅サロンで、家賃や電気代のどこまでを経費にするか迷う",
        ])),
        ("撮るだけ経理でできること", ul([
            "<strong>業種に合わせた科目：</strong>施術に使う材料は仕入高、タオル・清掃用品は消耗品費、店舗の賃料は地代家賃、電気・水道は水道光熱費、掲載サイトの料金は広告宣伝費、という考え方を読み取りに生かします。",
            "<strong>PDFの請求書もそのまま：</strong>ディーラーからメールで届いた請求書PDFを、LINEにそのまま送れます。",
            "<strong>家事按分：</strong>自宅サロンの家賃・電気代は、事業で使う割合を選んで記帳できます。",
            "<strong>支払方法を覚える：</strong>同じお店の2回目からは、前回の支払方法で記帳の確認へ進めます。",
        ])),
        ("始め方", ol([
            f'<a href="{LINE}" class="font-bold text-brand-600 underline">LINEで友だち追加</a>します（月20回まで無料、クレジットカード登録不要）。',
            "最初の設定で、業種に「美容・サロン」を選びます。",
            "レシート・請求書を送ります。Money Forward・freee への記帳は PREMIUM プランで使えます。",
        ])),
    ],
))

GUIDES.append(dict(
    file="for-construction.html",
    group="industry",
    title="建設業・職人の経費処理を、LINEで",
    desc="工務店・大工・電気工事・設備などの職人・一人親方向け。ホームセンターの資材、工具、現場への移動の燃料代まで、レシートをLINEに送るだけで仕訳の候補にし、会計ソフトへ記帳できます。",
    lead="現場の合間に、レシートを撮って送るだけ。<br />資材・工具・燃料代の処理を短くします。",
    faq=[
        ("ホームセンターで買った資材の科目は？", "業種を「建設・工事・職人」にすると、工事に使う資材・部材・塗料は仕入高、10万円未満の工具や作業着は消耗品費、という考え方を読み取りに生かします。"),
        ("高い工具や機械を買ったときは？", "金額によっては、消耗品費ではなく資産として扱うことがあります。判断に迷うときは、税理士等の専門家にご確認ください。"),
        ("個人のカードで立て替えた分は？", "支払方法で「個人カード」を選ぶと、個人事業主なら事業主借（LINEの画面では「個人立替」）、法人なら短期借入金で記帳します。"),
    ],
    sections=[
        ("建設業・職人の経理でよくある悩み", ul([
            "現場ごとにホームセンターのレシートが増え、ポケットや車にたまる",
            "資材・工具・燃料・駐車場など、科目の違うレシートが混ざる",
            "個人のカードで立て替えた分の処理が分かりにくい",
        ])),
        ("撮るだけ経理でできること", ul([
            "<strong>業種に合わせた科目：</strong>工事に使う資材は仕入高、10万円未満の工具・作業着は消耗品費、仕事の車のガソリンは車両費、資材置き場の賃料は地代家賃、という考え方を読み取りに生かします。",
            "<strong>その場で撮って送る：</strong>現場の合間にLINEで送れば、レシートをなくす心配が減ります。何枚かまとめて送ることもできます。",
            "<strong>立替の処理：</strong>支払方法を選ぶだけで、個人事業主・法人に合わせた貸方科目にします。",
            "<strong>月末の確認：</strong>LINEで<span class=\"cmd\">未処理</span>と送ると、まだ記帳していないレシートを確認できます。",
        ])),
        ("始め方", ol([
            f'<a href="{LINE}" class="font-bold text-brand-600 underline">LINEで友だち追加</a>します（月20回まで無料、クレジットカード登録不要）。',
            "最初の設定で、業種に「建設・職人」を選びます。",
            "レシートを撮って送ります。Money Forward・freee への記帳は PREMIUM プランで使えます。",
        ])),
    ],
))

GUIDES.append(dict(
    file="for-freelancers.html",
    group="industry",
    title="フリーランス（IT・デザイン・ライター）の経費管理を、LINEで",
    desc="エンジニア・デザイナー・ライターなどのフリーランス向け。クラウドサービスの月額、海外サービスの外貨の請求、書籍、コワーキング、自宅の家賃の按分まで、LINEに送るだけで仕訳の候補にし、会計ソフトへ記帳できます。",
    lead="サブスクの請求書も、外貨のレシートも、LINEに送るだけ。<br />フリーランスの経費管理を短くします。",
    faq=[
        ("海外のクラウドサービスの外貨の請求は？", "外貨のレシート・請求書と分かったときは、円の金額を入力していただいてから記帳します。"),
        ("メールで届く請求書PDFは？", "PDFのままLINEに送れます。文字が入ったPDFは文字から、スキャンしたPDFは画像として読み取ります。"),
        ("自宅で仕事をしています。家賃や電気代は？", "「家事按分する」ボタンで、仕事で使う割合を選ぶと、その割合の金額で記帳します。"),
    ],
    sections=[
        ("フリーランスの経費でよくある悩み", ul([
            "毎月のサブスク・クラウドの請求書がメールに散らばっている",
            "海外サービスの請求がドル建てで、円の金額の入力が面倒",
            "自宅で仕事をしていて、家賃・電気代・通信費の按分に迷う",
        ])),
        ("撮るだけ経理でできること", ul([
            "<strong>業種に合わせた科目：</strong>クラウド・ソフトの月額は通信費または支払手数料、仕事の本は新聞図書費、コワーキングは地代家賃、10万円未満の周辺機器は消耗品費、という考え方を読み取りに生かします。",
            "<strong>PDFの請求書もそのまま：</strong>メールで届いた請求書PDFを、LINEにそのまま送れます。",
            "<strong>外貨の請求：</strong>外貨と分かったときは、円の金額を入力してから記帳します。",
            "<strong>家事按分：</strong>自宅の家賃・電気代・通信費は、仕事で使う割合を選んで記帳できます。",
            "<strong>弥生会計にも：</strong>Money Forward・freee への記帳のほか、弥生会計向けのCSVも出力できます。",
        ])),
        ("始め方", ol([
            f'<a href="{LINE}" class="font-bold text-brand-600 underline">LINEで友だち追加</a>します（月20回まで無料、クレジットカード登録不要）。',
            "最初の設定で、業種に「IT・デザイン」を選びます。",
            "レシートや請求書PDFを送ります。会計ソフトへの記帳・CSV出力は PREMIUM プランで使えます。",
        ])),
    ],
))


def jsonld(g):
    url = SITE + g["file"]
    return json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": g.get("page_type", "Article"), "headline": g["title"], "description": g["desc"], "url": url, "inLanguage": "ja",
         "datePublished": "2026-11-28", "dateModified": "2026-11-28",
         "author": {"@type": "Organization", "name": "紬キャピタル合同会社"},
         "publisher": {"@id": SITE + "#organization"},
         "about": {"@id": SITE + "#app"}, "mainEntityOfPage": url},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "撮るだけ経理", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": g["title"], "item": url}]},
    ]}, ensure_ascii=False, indent=1)

for g in GUIDES:
    body = "".join(section(h, inner) for h, inner in g["sections"])
    faq_inner = "\n".join(
        (f'        <h3 class="font-bold text-stone-800{"" if i == 0 else " mt-6"}">{q}</h3>\n' + p(a)) for i, (q, a) in enumerate(g["faq"]))
    body += section("よくある質問", faq_inner)
    group = g.get("group", "guide")
    related = [o for o in GUIDES if o is not g and o.get("group", "guide") == group]
    label = {"guide": "ほかの解説", "industry": "ほかの業種"}.get(group, "")
    others = ("      <p class=\"mt-3 text-xs leading-6 text-stone-500\">" + label + "："
              + "　／　".join(f'<a href="./{o["file"]}" class="font-bold text-brand-600 underline">{o["title"]}</a>'
                             for o in related) + "</p>") if related and label else ""
    disclaimer = "" if group == "about" else (
        '      <p class="mt-6 text-xs leading-6 text-stone-500">この記事は一般的な考え方をまとめたもので、税務の助言ではありません。'
        '実際の科目・処理は、事業の内容や会計方針によって変わります。判断に迷うときは、税理士等の専門家にご確認ください。</p>')
    eyebrow = {"guide": "GUIDE", "industry": "FOR YOUR BUSINESS", "about": "ABOUT"}.get(group, "GUIDE")
    html = HEAD.format(title=g["title"], url=SITE + g["file"], desc=g["desc"], lead=g["lead"], jsonld=jsonld(g),
                       body=body, line=LINE, others=others, disclaimer=disclaimer, eyebrow=eyebrow)
    (ROOT / g["file"]).write_text(html, encoding="utf-8")
    print("wrote", g["file"])
