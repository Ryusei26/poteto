# セットアップメモ

## このリポ（済）

- [x] `npx skills add backnotprop/pstack --skill '*' --agent cursor -y --copy`
- [x] `.agents/skills/` に 59 skill（`poteto-mode` 含む）
- [x] `.cursor/agents/` に `poteto-agent` / `comment-sicko`

## あなたが Cursor でやること

- [ ] このリポを開いて **新しいチャット** を開始
- [ ] `/` メニューに `poteto-mode` が出るか確認
- [ ] （任意）`/setup-pstack` — モデル設定は `~/.cursor/rules/`（コミットしない）
- [ ] sandbox か本物のアプリで `/poteto-mode` を1本回す

## 注意

- `/add-plugin pstack` とこのプロジェクト skill は**どちらか一方**にする
- 本物のアプリでは、そのリポでも同様に skill を入れるか、公式プラグインを使う

## 完了の定義の書き方

```text
/poteto-mode <何をしたいか>. <再現 or 制約>. verify <どう確認するか>.
```

## メモ欄

（セットアップ日・選んだモデル・気づきをここに追記）
