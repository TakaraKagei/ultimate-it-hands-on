---
id: B01-AIDEV-005
title: 第5部のふりかえり
level: 初級
area: AI開発ツール
required: true
time_min: 25
cost: 無料
env: [ブラウザ]
checked: 2026-12-21
sources:
  - title: "Claude Docs：ハルシネーションを減らす"
    url: "https://platform.claude.com/docs/ja/test-and-evaluate/strengthen-guardrails/reduce-hallucinations"
---

# 第5部のふりかえり

第5部（13〜15章）で学んだ、データ・AI・Claude Codeを組み合わせて考えます。教材を見返しながら答えてかまいません。

## このレッスンで使うファイル

このレッスンでは、作業フォルダ（`1-workspace`）のファイルは使いません。

## 問題

!!! question "`B01-AIDEV-005-Q1`"

    機械学習のモデルを作るとき、データエンジニアリング（13章）がなぜ大事なのでしょうか。13章のCSVのような不正なデータ（空の値、重複、表記ゆれ）がそのまま学習に使われたら、何が起きるか説明してください。

!!! question "`B01-AIDEV-005-Q2`"

    社内の決まりについて答えるチャットボットを、RAGで作るとします。決まりが変わったとき、LLMを学習し直さなくても、新しい決まりで答えられるのはなぜでしょうか。

!!! question "`B01-AIDEV-005-Q3`"

    Claude Codeに「ログを分析するスクリプトを書いて」と頼んだら、スクリプトができて、エラーなく動きました。このまま信じて、結果を会社に報告してよいでしょうか。何を確かめるべきか、2つ以上挙げてください。

!!! question "`B01-AIDEV-005-Q4`"

    友だちが、「Claude Codeが便利なので、APIキーを書いた`.env`もそのまま読ませて、作業を全部任せている。確認も面倒なので、すべて許可している」と言っています。どんな危険があり、どう設定するとよいか、settings.jsonの`deny`を使ってアドバイスしてください。

!!! question "`B01-AIDEV-005-Q5`"

    あなたが、チームで「毎週の売上CSVを整えて集計する」作業をClaude Codeに手伝ってもらうとします。CLAUDE.md・Skill・settings.jsonに、それぞれ何を書くとよいか考えてください。

## Claudeと答え合わせしよう

```text
B01-AIDEV-005-Q3
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - AIの質は、データの質で決まる
    - LLMやClaudeの出力は、一次情報・実行結果・テストで確かめる
    - 便利な道具ほど、権限をしぼって安全に使う
