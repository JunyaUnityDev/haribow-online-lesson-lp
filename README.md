# HARIBOW Online School 募集LP

HARIBOW Online School の **受講者募集用ランディングページ**。Jekyll + GitHub Pages。

## 公開URL

https://online.haribow.com/ （お支払いページ: https://online.haribow.com/payment.html ）

## ローカルプレビュー

```bash
cd ~/projects/haribow/haribow-online-lesson-lp
bundle install   # 初回のみ
bundle exec jekyll serve
```

→ http://localhost:4000/

## ファイル構成

```
haribow-online-lesson-lp/
├── _config.yml              ← Jekyll 設定
├── Gemfile                  ← 依存
├── _layouts/default.html    ← 共通レイアウト
├── _includes/
│   ├── header.html          ← ヘッダー（LP用CTAボタン付き）
│   └── footer.html
├── assets/
│   ├── css/main.scss        ← 既存記事サイトのCSS+LP固有スタイル
│   └── images/              ← ヒーローポスター等
├── index.html               ← LP本体（全セクション）
├── payment.html             ← お支払いとはじめ方（プラン選択→Square、支払い後の流れ）
└── .github/workflows/jekyll.yml ← GitHub Actions デプロイ
```

## セクション構成（MVP）

1. ヒーロー（キャッチコピー + CTA）
2. HARIBOWについて（チームの実績・出演歴。個人を売りにしない）
3. サービス内容（ロードマップ / コレオライブラリ・技辞典 / 練習の記録・LINE質問 / 毎月の記事 / 月一フィードバック＝フィードバックプランのみ）
4. 料金（2プラン：ロードマッププラン ¥2,000/月・フィードバックプラン ¥3,000/月、税込）
5. FAQ
6. 申込の3ステップ（①フォーム ②payment.htmlで支払い ③公式LINEにフルネーム）

## 編集ガイド

### 文言修正
- ヒーローコピー、サービス内容、料金等は `index.html` を直接編集
- 受賞歴・出演歴の追加削除も `index.html` の該当セクション

### デザイン調整
- カラー・サイズ等は `assets/css/main.scss` の末尾 LP 関連セクション
- カラー変数は SCSS 冒頭で定義（既存記事サイトと共通）

### 記事サイトのテーマ一覧チラ見せ
- `index.html` の `.services-articles ul` 内のリスト。本文URLは載せない方針
- 新規記事が増えたら手動で追加

## 申込フォーム

Google Form（https://forms.gle/TSrVRYBXmF4NHcK59）。`index.html` 末尾 `.apply-cta` の `href`。

## Square 決済リンク

`payment.html` のボタンは Square の定期課金リンク（ロードマップ https://square.link/u/F3QD7lyU ／ フィードバック https://square.link/u/ArdgDXEg）。2026/12/01設定済み。

## 親プロジェクトとの連携

- 親 CLAUDE.md: `~/projects/haribow/CLAUDE.md`
- 既存記事サイト（受講者向け）: `~/projects/haribow/haribow-online-lesson-articles/`
- LP は外向き、記事サイトとは独立運用
