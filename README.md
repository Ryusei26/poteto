# poteto

pstack 練習・メモ用の補助リポ。**`/poteto-mode` 本体ではない。**

## `/poteto-mode` で開発するには（本線）

このリポを用意しただけでは足りない。次が必須。

1. **自分の Cursor（Desktop / Agents）で** `/add-plugin pstack` を実行する  
   → 公式プラグインが入る。ここが playbook / skill / 原則の実体。
2. `/setup-pstack` でモデルを選ぶ（設定は `~/.cursor/rules/`。Git には載せない）
3. **本物のアプリリポ**を開く
4. そのチャットで `/poteto-mode <ゴール>. <完了条件>.` と書く
5. （推奨）同じアプリリポで `/create-verification-skill`  
   → `.cursor/skills/verify-*/` がそのアプリ専用の検証インフラになる

```
① 公式プラグイン pstack（Cursor にインストール）
② 本物のアプリリポで /poteto-mode
③ アプリリポ内に verify skill / Feature Map / 自分用 mode
```

自作の「プラグイン専用リポ」は、複数アプリで同じ自作 skill を配りたくなったときの発展形。導入の本線ではない。

## このリポの役割

| パス | 用途 |
|------|------|
| [`docs/`](docs/) | 自分が回したあとの運用メモ |
| [`prompts/`](prompts/) | コピペ用プロンプト |
| [`skills/`](skills/) | `/automate-me` などの下書き（本番はアプリ側 `.cursor/skills/`） |
| [`sandbox/`](sandbox/) | プラグイン導入後の練習用ミニ課題 |

## 練習（プラグイン導入後）

このリポを Cursor で開き:

```text
/poteto-mode sandbox/exercises/01-off-by-one の sum が
末尾要素を落とす。repro first, then fix and verify.
```

## 公式

- [pstack](https://github.com/cursor/plugins/tree/main/pstack)
- [guide](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/README.md)
