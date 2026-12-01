# HARIBOW Online School 募集LP

未受講者向けの **募集用ランディングページ**。2026/05/15 着手。

## 立ち位置

| サイト | 役割 | ターゲット | URL |
|---|---|---|---|
| **このLP** | 募集・申込誘導 | 未受講者（外向き） | https://online.haribow.com/ （+ `/payment.html`） |
| 既存記事サイト | 教材記事配信 | 受講者（内向き） | `/haribow-online-lesson-articles/` |

**意図的に分離**しています。LP から記事サイトへの URL リンクは設置しません（受講者限定価値の保護）。

## 技術スタック

- Jekyll 4.3 + GitHub Pages（既存記事サイトと統一）
- SCSS は既存記事サイトのコピー + LP固有スタイルを末尾 append
- カラー: ダークブラウン + ベージュ + テラコッタ（HARIBOWブランド）
- スマホ優先のレスポンシブ（ブレークポイント 768px）

## デザインコンセプト

- 既存記事サイトと同トーン（同じ CSS 変数・フォント Hannari / Noto Serif JP / Noto Sans JP）
- 「感情論ではなく、構造的に理解する」という既存記事サイトの方針を踏襲
- 習慣化軸のキャッチコピー（続けられる / 孤独ケア）。ロードマップ（順番がある・合格で次へ）を先頭に出す

## ブランドルール（オーナー指示・厳守）

- **個人を売りにしない。** 主語は常に「世界一のダブルダッチチーム HARIBOW」。講師個人名・「世界一のプレイヤー」・講師プロフィールは載せない
- 月一フィードバックは **フィードバックプランのみ**。全員に付くように書かない
- 「練習」（「稽古」NG）、ダブルダッチは「跳ぶ」（「踊る」NG）。煽らない・絵文字なし

## プランと料金（2026/12〜）

| プラン | 月額（税込） | 内容 |
|---|---|---|
| ロードマッププラン | ¥2,000 | ロードマップ（合否判定・合格で次へ）／コレオライブラリ（振付49本）・技辞典／毎月の記事／練習の記録／公式LINEで質問 |
| フィードバックプラン | ¥3,000 | 上記すべて＋毎月1本、動画に個別のアドバイス |

- 支払い：Square定期課金。申し込んだ日を基準に毎月自動決済（「毎月30日」ではない）。日割りなし
- 退会：毎月10日までに公式LINEで「退会希望」→当月末、11日以降→翌月末
- プラン変更：公式LINEで「プラン変更」→次の決済日から
- 申込の流れ：①Googleフォーム ②`payment.html`でプラン選択→Square ③公式LINE（https://page.line.me/578mjivx）にフルネーム→ロードマップURLが届く

## CTA 設計

- ヘッダー右上に小さな「申込はこちら」ボタン（常時表示）
- ヒーロー直下にメインCTAボタン
- 料金カードの「申し込む」→ `#apply`
- 最終セクション `#apply` に3ステップ＋Google Formボタン（https://forms.gle/TSrVRYBXmF4NHcK59）

## 編集パターン

| やりたいこと | 編集箇所 |
|---|---|
| ヒーローコピー変更 | `index.html` の `.hero-catch` `.hero-sub` |
| チーム実績更新 | `index.html` の `.team` セクション（`.team-facts` / `.creds-list` 内 ul） |
| サービス内容変更 | `index.html` の `.services-grid` |
| 料金・プラン変更 | `index.html` の `.plans-grid`（`.pricing-amount` `.pricing-list`）と `.plan-compare`、FAQ、**`payment.html` の `.plans-grid` も同時に** |
| Square決済リンク | `payment.html` のボタン（ロードマップ https://square.link/u/GCoITn4k ／ フィードバック https://square.link/u/MlgQ03Eg。GASの setupRoadmapPlan で作成・スクリプトプロパティ PAYMENT_LINK_*） |
| 支払い・退会・プラン変更の説明 | `payment.html` の各 `.pay-section` |
| 申込の3ステップ | `index.html` 末尾 `#apply` の `.apply-steps` |
| 記事テーマチラ見せ追加 | `index.html` の `.services-articles ul` |
| 申込フォームURL設定 | `index.html` 末尾の `.apply-cta` の href |
| 色・余白調整 | `assets/css/main.scss` 末尾 LP セクション |

## デプロイ

GitHub Actions（`.github/workflows/jekyll.yml`）が main push 時に自動ビルド・公開。

```bash
git add .
git commit -m "..."
git push
```

## 親プロジェクトとの参照

- 親 CLAUDE.md: `~/projects/haribow/CLAUDE.md`
- 兄弟: `haribow-online-lesson-articles/`（記事サイト）、`online_lesson/`（GAS）、`insta_stories/`（ストーリー生成）

## 既存記事サイトの noindex 化（別タスク・推奨）

LP 立ち上げに伴い、既存記事サイトは検索エンジンから隠す方が良い：

- 現状 `_config.yml` に noindex 設定なし、`robots.txt` も存在しない
- 推奨: `_layouts/default.html` に `<meta name="robots" content="noindex">` 追加 or `robots.txt` で全クロール禁止
- URL 直打ち / LINE 配信URL からのアクセスは引き続き可能
