# poteto

個人の **pstack 運用基地**。

製品コードは置かない。Cursor に入れた [pstack](https://github.com/cursor/plugins/tree/main/pstack) の上に載せる、自分用のメモ・skill 下書き・練習課題をここに集める。

```
Cursor プラグイン: pstack（共通）
        ↓
  このリポ（自分の流儀・メモ・実験）
        ↓
  各プロダクトリポ（verify skill / Feature Map / Benny）
```

## いまやること

1. Cursor で `/add-plugin pstack`
2. `/setup-pstack` でモデルを選ぶ（設定は `~/.cursor/rules/` 側。ここにはコミットしない）
3. 普段のプロダクトリポで `/poteto-mode` を回す
4. 効いた促し・失敗をこのリポの `docs/` と `prompts/` に残す

## ディレクトリ

| パス | 用途 |
|------|------|
| [`docs/`](docs/) | 運用ノート（playbook・原則・落とし穴） |
| [`prompts/`](prompts/) | コピペ用プロンプト |
| [`skills/`](skills/) | `/automate-me` や自作 skill の下書き |
| [`sandbox/`](sandbox/) | `/poteto-mode` 練習用のミニ課題 |

## 置かないもの

- pstack 本体のフォーク（公式は `cursor/plugins`）
- プロダクトのアプリコード
- アプリ固有の verification skill（各アプリ側へ）
- モデル設定ファイル（マシンローカル）

## 公式リンク

- [pstack README](https://github.com/cursor/plugins/blob/main/pstack/README.md)
- [pstack guide](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/README.md)
- [pstack explained](https://hustlecoding.github.io/pstack-explained/)（非公式の読み方ガイド）

詰まったら Cursor で `/poteto-help`。
