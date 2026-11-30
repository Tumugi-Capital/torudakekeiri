// 共有用の画像（og-image.png）・ホーム画面用アイコン・LINE公式アカウントのアイコンを作る。
// 使い方（リポジトリのルートで）: node tools/brand/render.js
// Playwright が必要（npm i -g playwright など）。日本語は端末の日本語フォント（ヒラギノ・Noto Sans CJK JP）で描く。
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const dir = __dirname;
const root = path.join(dir, '..', '..');
const mascot = fs.readFileSync(path.join(dir, 'mascot.svg'), 'utf8');
const favicon = fs.readFileSync(path.join(dir, 'favicon.svg'), 'utf8');
const FONT = `"Hiragino Sans","Hiragino Kaku Gothic ProN","Noto Sans CJK JP","Noto Sans JP",sans-serif`;

const og = `<!doctype html><meta charset="utf-8"><style>
*{margin:0;box-sizing:border-box}
body{width:1200px;height:630px;font-family:${FONT};color:#17231E;background:linear-gradient(135deg,#FAF9F5 0%,#FFFFFF 55%,#E6F4EC 100%);position:relative;overflow:hidden}
.blob{position:absolute;right:-80px;top:-60px;width:620px;height:620px;border-radius:50%;background:#E6F4EC}
.wrap{position:absolute;left:80px;top:122px;width:640px}
.tag{display:inline-flex;align-items:center;gap:12px;background:#fff;border:2px solid #C6E3D2;color:#14452F;font-weight:700;font-size:26px;padding:10px 24px;border-radius:999px}
.tag i{width:14px;height:14px;border-radius:50%;background:#2E8B57;display:block}
h1{font-size:70px;line-height:1.25;font-weight:800;letter-spacing:-1px;margin:28px 0 18px}
p{font-size:29px;line-height:1.6;color:#53625C;font-weight:500}
.chips{display:flex;gap:14px;margin-top:24px}
.chips span{background:#14452F;color:#fff;font-weight:700;font-size:24px;padding:10px 22px;border-radius:12px}
.brand{position:absolute;left:80px;top:44px;display:flex;align-items:center;gap:14px;font-weight:800;font-size:28px}
.brand svg{width:46px;height:46px}
.m{position:absolute;right:70px;top:95px;width:440px;height:440px}
</style><div class="blob"></div>
<div class="wrap"><div class="tag"><i></i>LINEで使える経理アシスタント</div>
<h1>経理の入力は、<br>LINEに送るだけ。</h1>
<p>レシートの写真もPDFの請求書も、<br>AIが読み取って仕訳の候補にします。</p>
<div class="chips"><span>月20回まで無料</span><span>カード登録不要</span></div></div>
<div class="brand">${favicon}撮るだけ経理</div>
<div class="m">${mascot}</div>`;

const icon = (size, pad) => `<!doctype html><style>*{margin:0}body{width:${size}px;height:${size}px;background:#E6F4EC;display:flex;align-items:center;justify-content:center}svg{width:${size - pad * 2}px;height:${size - pad * 2}px}</style>${mascot}`;

(async () => {
  const browser = await chromium.launch();
  const jobs = [
    [og, 1200, 630, path.join(root, 'og-image.png')],
    // ホーム画面に追加したときのアイコン
    [icon(180, 8), 180, 180, path.join(root, 'assets', 'apple-touch-icon.png')],
    // LINE公式アカウントのプロフィール画像（丸く切り抜かれるので、余白を広めに取る）
    [icon(640, 70), 640, 640, path.join(dir, 'line-profile-icon.png')],
  ];
  for (const [html, w, h, out] of jobs) {
    const page = await browser.newPage({ viewport: { width: w, height: h } });
    await page.setContent(html);
    await page.screenshot({ path: out });
    await page.close();
    console.log('作成:', path.relative(root, out));
  }
  await browser.close();
})();
