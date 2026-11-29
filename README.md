# poteto

このリポに **pstack の skills をプロジェクトローカルで入れ済み**。リポを Cursor で開けば `/poteto-mode` が使える。

```
npx skills add backnotprop/pstack  # 済（.agents/skills/ に 59 skill）
```

公式の `/add-plugin pstack` と二重に入れないこと（同名 skill が二重になる）。

## 使い方

1. このリポを Cursor で開く（新しいチャット）
2. （任意）`/setup-pstack` でモデルを選ぶ
3. そのまま:

```text
/poteto-mode sandbox/exercises/01-off-by-one の sum が
末尾要素を落とす。repro first, then fix and verify.
```

本番のアプリ開発は、**そのアプリのリポ**を開いて同じように `/poteto-mode` する。アプリ固有の検証は `/create-verification-skill` でアプリ側に生やす。

## 中身

| パス | 用途 |
|------|------|
| [`.agents/skills/`](.agents/skills/) | pstack skill 一式（`poteto-mode` 含む） |
| [`.cursor/agents/`](.cursor/agents/) | `poteto-agent` / `comment-sicko` |
| [`skills-lock.json`](skills-lock.json) | `npx skills` のロック |
| [`sandbox/`](sandbox/) | 練習用ミニ課題 |
| [`docs/`](docs/) | 運用メモ枠 |
| [`prompts/`](prompts/) | コピペ用プロンプト |

## 更新

```bash
npx skills update -y
```

## 出典

skills は [backnotprop/pstack](https://github.com/backnotprop/pstack)（[cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack) のミラー、MIT）からコピー。
