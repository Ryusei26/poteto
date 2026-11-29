# セットアップメモ

## 必須（Cursor プラグイン）

- [ ] `/add-plugin pstack`
- [ ] （任意）`/add-plugin cursor-team-kit`
- [ ] `/setup-pstack`（出力は `~/.cursor/rules/pstack-models.mdc`。コミットしない）
- [ ] 新しいチャットを開く
- [ ] `/` に `poteto-mode` が出ることを確認
- [ ] sandbox か本物のアプリで `/poteto-mode` を1本回す
- [ ] （推奨・アプリ側）`/create-verification-skill`

## やらないこと

- このリポへ `npx skills add ... pstack`（プラグインと二重になる）

## 完了の定義の書き方

```text
/poteto-mode <何をしたいか>. <再現 or 制約>. verify <どう確認するか>.
```

## メモ欄

（セットアップ日・選んだモデル・気づきをここに追記）
