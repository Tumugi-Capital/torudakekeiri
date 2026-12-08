[README.txt](https://github.com/user-attachments/files/29923996/README.txt)
撮るだけ経理・操作体験デモ 公開手順（GitHub Pages）

1. GitHubで新しいリポジトリを作成します。
   例: torudake-keiri-demo

2. このフォルダ内の index.html を、リポジトリ直下にアップロードします。

3. GitHubのリポジトリ画面で Settings → Pages を開きます。

4. Build and deployment の Source を「Deploy from a branch」にします。

5. Branch を main、フォルダを /(root) にして Save を押します。

6. 数分後、Pages画面に公開URLが表示されます。
   例: https://ユーザー名.github.io/torudake-keiri-demo/

注意:
- このデモは疑似読取です。選んだ画像内容にかかわらずサンプル結果を表示します。
- 選択したファイルはブラウザ内でプレビューするだけで、外部サーバーへ送信しません。

## 広報・販促案の自動生成

`MARKETING_CHANGELOG.md` の前回差分から、@TsumugiCapital向けのX投稿案・15秒デモ台本・開発ストーリー・利用者の声・モニター募集・LP/FAQ文案を毎週月曜9:17（日本時間）に生成します。実装済み／テスト中／構想を分離し、GitHub ActionsのSummaryと成果物でレビューできます。Xへの直接投稿は行いません。外部AI APIキーは不要です。

導入、手動実行、レビュー、変更履歴の書式、基準点の復旧については [広報自動化の運用手順](docs/MARKETING_AUTOMATION.md) を参照してください。
