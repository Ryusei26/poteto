# sandbox

`/poteto-mode` を本番リポの外で練習するためのミニ課題。

## 使い方

1. 下の課題を1つ選ぶ（または `sandbox/` に小さな CLI / スクリプトを足す）
2. このリポを開いた Cursor チャットで `/poteto-mode` に投げる
3. 結果を `docs/playbooks.md` に1行残す

## 課題 1 — バグ再現から修正

意図: bug fix playbook

```text
/poteto-mode sandbox/exercises/01-off-by-one の sum が
末尾要素を落とす。repro first, then fix and verify.
```

## 課題 2 — 小さな機能

意図: feature playbook

```text
/poteto-mode sandbox/exercises/02-greet に --json を足す。
既存のテキスト出力はバイト同一。両方 verify。
```

## 課題 3 — 調査だけ

意図: investigation playbook

```text
/poteto-mode sandbox/exercises/01-off-by-one の sum は
どう実装されている？読み取りだけ。まだ直さない。
```
