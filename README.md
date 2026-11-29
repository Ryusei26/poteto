# poteto

pstack の練習・メモ用リポ。skill 本体は **Cursor プラグイン**で入れる（このリポには載せない）。

## セットアップ（本線）

1. Cursor で `/add-plugin pstack`
2. `/setup-pstack` でモデルを選ぶ
3. 新しいチャットを開く
4. このリポか本物のアプリで:

```text
/poteto-mode sandbox/exercises/01-off-by-one の sum が
末尾要素を落とす。repro first, then fix and verify.
```

本番開発は **本物のアプリリポ**で同じ `/poteto-mode` を使う。検証インフラはアプリ側で `/create-verification-skill`。

## やらないこと

- このリポに `npx skills add backnotprop/pstack` で二重入れしない（プラグインと衝突する）
- モデル設定（`~/.cursor/rules/pstack-models.mdc`）を Git に載せない

## ディレクトリ

| パス | 用途 |
|------|------|
| [`docs/`](docs/) | 運用メモ |
| [`prompts/`](prompts/) | コピペ用プロンプト |
| [`sandbox/`](sandbox/) | プラグイン導入後の練習課題 |

## 公式

- [pstack](https://github.com/cursor/plugins/tree/main/pstack)
- [guide](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/README.md)
