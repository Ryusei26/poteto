# 落とし穴

公式の [Recipes and pitfalls](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/10-recipes-and-pitfalls.md) がある。ここは**自分の失敗だけ**。

| 日付 | 何をしたか | 何がまずかったか | 次どうするか |
|------|------------|------------------|--------------|
| | | | |

## 先に知っておくこと（公式由来の要約）

- 一発で分かる1行修正に `/poteto-mode` 全部乗せは過剰
- playbook 名を自分で指定しなくてよい。ゴールと完了条件で足りる
- `/poteto-help` は答えと促しを返すだけで仕事は始めない。送るのは自分
- verify skill・Feature Map は**アプリのリポ**に置く
- モデル設定はローカル。ここにコミットしない
- `/add-plugin pstack` と `.agents/skills` の二重入れは避ける
