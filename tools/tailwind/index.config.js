// トップページ（index.html）用のデザイン（assets/index.css）の設定。
// 文字は端末に入っている日本語フォントを使う（Webフォントは読み込まない。表示を速くするため）。
// index.html で新しいクラス名を使ったら、tools/tailwind/README.md の手順で作り直す。
module.exports = {
  content: ['../../index.html'],
  theme: {
    extend: {
      fontFamily: {
        sans: ['"Hiragino Sans"', '"Hiragino Kaku Gothic ProN"', '"Noto Sans JP"', '"Noto Sans CJK JP"', 'Meiryo', 'system-ui', 'sans-serif'],
      },
      colors: {
        forest: { DEFAULT: '#14452F', hover: '#0F3624', mid: '#1B4D3E' },
        mint: { soft: '#E6F4EC', accent: '#2E8B57', border: '#C6E3D2' },
        peach: '#F4A261',
        cream: '#FDF4E7',
        offwhite: '#FAF9F5',
        warmwhite: '#FAF9F5',
        ink: '#17231E',
        muted: '#53625C',
        lineborder: '#E2E8E4',
      },
      boxShadow: {
        soft: '0 12px 32px rgba(20, 69, 47, 0.06)',
        card: '0 4px 18px rgba(20, 69, 47, 0.04)',
      },
    },
  },
};
