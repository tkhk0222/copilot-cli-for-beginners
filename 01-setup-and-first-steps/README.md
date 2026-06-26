<!--
---
id: CopilotCLI-01
title: !translate はじめの一歩
description: !translate ハンズオンデモを通して GitHub Copilot CLI を体験し、Interactive、Plan、Programmatic の各モードを使い分けられるようになりましょう。
audience: Developers / Students / Terminal users
slug: first-steps
weight: 2
---
-->

![Chapter 01: はじめの一歩](assets/chapter-header.png)

> **AI が一瞬でバグを見つけ、わかりにくいコードを説明し、動くスクリプトを生成する様子を体験しましょう。そのあとで、GitHub Copilot CLI を使う 3 つの方法を学びます。**

この章から、いよいよ本格的に使い始めます。GitHub Copilot CLI を「すぐ相談できるシニアエンジニアのようだ」と開発者が表現する理由を、実際に体験できます。AI が数秒でセキュリティ上のバグを見つけたり、複雑なコードをわかりやすく説明したり、動くスクリプトをその場で生成したりする様子を見ていきましょう。そのうえで、3 つの対話モード（Interactive、Plan、Programmatic）を使いこなし、どんな作業でどのモードを選べばよいか判断できるようになります。

> ⚠️ **前提条件**: 先に **[Chapter 00: Quick Start](../00-quick-start/README.md)** を完了してください。以下のデモを実行するには、GitHub Copilot CLI のインストールと認証が済んでいる必要があります。

## 🎯 学習目標

この章を終えるころには、次のことができるようになります。

- ハンズオンデモを通して GitHub Copilot CLI の生産性向上を体感する
- 作業に応じて適切なモード（Interactive、Plan、Programmatic）を選べるようになる
- slash command を使ってセッションを操作できるようになる

> ⏱️ **想定時間**: 約 45 分（読む時間 15 分 + ハンズオン 30 分）

---

# 最初の Copilot CLI 体験

<img src="assets/first-copilot-experience.png" alt="モニターにコードが表示されたデスクで、AI 支援を表す光の粒が浮かんでいる開発者" width="800"/>

まずは試して、Copilot CLI に何ができるのかを見てみましょう。

---

## まずは慣れてみる: 最初のプロンプト

印象的なデモに入る前に、まずは今すぐ試せるシンプルなプロンプトから始めましょう。**コードリポジトリは不要**です。ターミナルを開いて、Copilot CLI を起動してください。

```bash
copilot
```

初心者向けのプロンプト例はこちらです。

```
> Explain what a dataclass is in Python in simple terms

> Write a function that sorts a list of dictionaries by a specific key

> What's the difference between a list and a tuple in Python?

> Give me 5 best practices for writing clean Python code
```

Python を使っていなくても大丈夫です。自分が使っている言語について、そのまま質問してみてください。

とても自然に使えることがわかるはずです。同僚に話しかけるような感覚で質問するだけです。試し終わったら、`/exit` を入力してセッションを終了します。

**ここでのポイント**: GitHub Copilot CLI は会話型です。最初から特別な構文を覚える必要はありません。自然な英語でそのまま質問するだけで始められます。

## 実際の動きを見てみよう

それでは、なぜ開発者がこれを「すぐ相談できるシニアエンジニア」と呼んでいるのかを見ていきましょう。

> 📖 **例の読み方**: `>` で始まる行は、Interactive な Copilot CLI セッション内で入力するプロンプトです。`>` のない行は、ターミナルで実行する shell command です。

> 💡 **出力例について**: このコースに掲載しているサンプル出力は、あくまでイメージです。Copilot CLI の応答は毎回変わるため、実際の結果は文言、書式、詳細さが異なります。正確な文面ではなく、**どのような種類の情報が返ってくるか**に注目してください。

### Demo 1: 数秒でコードレビュー

このコースには、意図的にコード品質上の問題を含んだサンプルファイルが用意されています。ローカル環境で作業していて、まだこのリポジトリを clone していない場合は、以下の `git clone` command を実行し、`copilot-cli-for-beginners` フォルダへ移動してから `copilot` command を実行してください。

```bash
# ローカルで作業していて、まだ clone していない場合はコース用リポジトリを取得
git clone https://github.com/github/copilot-cli-for-beginners
cd copilot-cli-for-beginners

# Copilot を起動
copilot
```

Interactive な Copilot CLI セッションに入ったら、次を実行します。

```
> Review @samples/book-app-project/book_app.py for code quality issues and suggest improvements
```

> 💡 **`@` 記号は何に使うの？** `@` 記号は、Copilot CLI にファイルを読ませるためのものです。これについては Chapter 02 で詳しく学びます。ここでは、まず表示どおりにそのままコピーしてください。

---

<details>
<summary>🎬 動作イメージを見る</summary>

![Code Review Demo](assets/code-review-demo.gif)

*デモ出力は毎回異なります。使用する model、tools、応答内容はここに表示されているものとは異なる場合があります。*

</details>

---

**このデモのポイント**: プロ品質のコードレビューが数秒で得られます。手動でレビューするより、もちろんずっと速いです。

---

### Demo 2: わかりにくいコードを説明してもらう

「このコードは何をしているのだろう」と悩んだことはありませんか。Copilot CLI セッションで次を試してみてください。

```
> Explain what @samples/book-app-project/books.py does in simple terms
```

---

<details>
<summary>🎬 動作イメージを見る</summary>

![Explain Code Demo](assets/explain-code-demo.gif)

*デモ出力は毎回異なります。使用する model、tools、応答内容はここに表示されているものとは異なる場合があります。*

</details>

---

**どうなるか**: （実際の出力は異なります）Copilot CLI がファイルを読み、コードを理解し、平易な英語で説明してくれます。

```
これは Python の dataclass を使った蔵書管理モジュールです。

デジタル本棚のようなものだと考えてください。
- Book は dataclass で、本の情報（title、author、year、read status）をシンプルに保持します
- BookCollection はコレクション全体を管理し、保存と読み込みを担当します

主な構成要素:

1. @dataclass decorator（8 行目）
   - __init__ や __repr__ などを自動生成します
   - Python でデータ構造をきれいに定義する方法です

2. BookCollection class（16 行目）
   - Book object の一覧を保持します
   - JSON file I/O で永続化を行います
   - load_books() は data.json から読み込みます
   - save_books() は asdict() を使って data.json に書き込みます

3. 本に対する操作:
   - add_book() - 新しい本を作成して保存する
   - find_book_by_title() - コレクション内を検索する
   - mark_as_read() - read status を更新する
   - find_by_author() - author 名で絞り込む

よくある流れ: JSON から読み込む → Python object として扱う → JSON に書き戻す
```

**このデモのポイント**: 複雑なコードも、丁寧なメンターに教わるような感覚で理解できます。

---

### Demo 3: 動くコードを生成する

本来なら 15 分ほど検索して調べそうな関数が必要な場面でも、同じセッションのまま次を試せます。

```
> Write a Python function that takes a list of books and returns statistics: 
  total count, number read, number unread, oldest and newest book
```

---

<details>
<summary>🎬 動作イメージを見る</summary>

![Generate Code Demo](assets/generate-code-demo.gif)

*デモ出力は毎回異なります。使用する model、tools、応答内容はここに表示されているものとは異なる場合があります。*

</details>

---

**どうなるか**: そのままコピーして実行できる、完全に動く関数が数秒で得られます。

試し終わったら、セッションを終了します。

```
> /exit
```

**このデモのポイント**: すぐに結果が得られ、しかも最初から最後まで 1 つの連続したセッションの中で作業できます。

---

# モードと command

<img src="assets/modes-and-commands.png" alt="Copilot CLI のモードと command を表す、発光する画面やダイヤルが並んだ未来的なコントロールパネル" width="800"/>

ここまでで、Copilot CLI に何ができるかを見てきました。次は、**どう使い分けるか**を理解しましょう。重要なのは、状況に応じて 3 つの対話モードを使い分けることです。

> 💡 **補足**: Copilot CLI には **Autopilot** モードもあり、入力を待たずにタスクを進めてくれます。強力ですが、フル権限の許可が必要で、premium request も自律的に消費します。このコースでは、まず以下の 3 つのモードに集中します。基本に慣れたあとで Autopilot も紹介します。

---

## 🧩 身近なたとえ: 外食

GitHub Copilot CLI を使う感覚は、外食に出かけることに少し似ています。お店を決めて向かい、注文するまでの中で、場面ごとに合うやり方が変わります。

| Mode | 外食でのたとえ | 使う場面 |
|------|----------------|----------|
| **Plan** | お店までの GPS ルート | 複雑なタスク向け。道順を整理し、立ち寄り先を確認し、計画に合意してから進む |
| **Interactive** | 店員さんと会話して注文する | 探索や試行錯誤向け。質問し、調整し、その場でフィードバックを得る |
| **Programmatic** | ドライブスルーで注文する | 素早く明確なタスク向け。その場の環境を離れず、すばやく結果を得る |

外食で自然に使い分けるのと同じように、どの場面でどのモードが合うかは、使ううちに自然とわかってきます。

<img src="assets/ordering-food-analogy.png" alt="GitHub Copilot CLI の 3 つの使い方 - Plan Mode（お店までの GPS ルート）、Interactive Mode（店員さんと会話）、Programmatic Mode（ドライブスルー）" width="800"/>

*タスクに応じてモードを選びましょう。まず整理したいなら Plan、やり取りしながら進めたいなら Interactive、1 回で結果がほしいなら Programmatic です。*

### 最初はどのモードから始めるべき？

**最初は Interactive mode がおすすめです。**
- 試しながら、あとから追加で質問できます
- 会話の流れの中で context が自然に積み上がります
- 間違えても `/clear` で簡単にやり直せます

慣れてきたら、次も試してみてください。
- **Programmatic mode**（`copilot -p "<your prompt>"`）: すばやい単発の質問向け
- **Plan mode**（`/plan`）: コードを書く前に、もう少し詳しく計画したいとき向け

---

## 3 つのモード

### Mode 1: Interactive Mode（まずはここから）

<img src="assets/interactive-mode.png" alt="Interactive Mode - 質問に答えたり、注文をその場で調整してくれる店員さんとの会話のような使い方" width="250"/>

**向いている場面**: 探索、試行錯誤、複数ターンの会話。質問に答え、フィードバックを受け取り、その場で調整してくれる店員さんと会話するイメージです。

Interactive session を開始します。

```bash
copilot
```

ここまで見てきたとおり、自然な文章を入力できるプロンプトが表示されます。使える command を確認したいときは、次を入力してください。

```
> /help
```

**ここでのポイント**: Interactive mode は context を保持します。現実の会話と同じように、それぞれのメッセージが前のやり取りの上に積み重なっていきます。

#### Interactive Mode の例

```bash
copilot

> Review @samples/book-app-project/utils.py and suggest improvements

> Add type hints to all functions

> Make the error handling more robust

> /exit
```

それぞれのプロンプトが、前の応答を踏まえて続いていることに注目してください。毎回ゼロから始めているのではなく、会話として進めています。

---

### Mode 2: Plan Mode

<img src="assets/plan-mode.png" alt="Plan Mode - 出発前に GPS でルートを確認するような使い方" width="250"/>

**向いている場面**: 実行前に進め方を確認したい複雑なタスク。旅行の前に GPS でルートを確認する感覚に近いです。

Plan mode を使うと、コードを書く前に step-by-step の計画を作れます。`/plan` command を使うか、**Shift+Tab** を押して Plan Mode に切り替えます。

```bash
copilot

> /plan Add a "mark as read" command to the book app
```

> 💡 **Tip**: **Shift+Tab** を押すと、Interactive → Plan → Autopilot の順にモードが切り替わります。Interactive session の途中でも、command を入力せずにいつでも切り替えられます。

`--plan` flag を使って、最初から Copilot CLI を plan mode で起動することもできます。

```bash
copilot --plan
```

**Plan mode の出力例:** （実際の出力は異なる場合があります）

```
📋 実装計画

Step 1: book_app.py の command handler を更新する
  - "mark" command 用の新しい elif branch を追加する
  - handle_mark_as_read() 関数を作成する

Step 2: handler 関数を実装する
  - ユーザーに本の title を入力してもらう
  - collection.mark_as_read(title) を呼び出す
  - 成功/失敗メッセージを表示する

Step 3: help text を更新する
  - 利用可能な command 一覧に "mark" を追加する
  - command の使い方を記載する

Step 4: 一連の流れをテストする
  - 本を 1 冊追加する
  - その本を既読にする
  - list 出力で status が変わっていることを確認する

実装を進めますか？ [Y/n]
```

**ここでのポイント**: Plan mode では、コードが書かれる前に進め方を確認したり修正したりできます。計画がまとまったら、あとで見返せるようにファイルへ保存するよう Copilot CLI に頼むこともできます。たとえば `Save this plan to mark_as_read_plan.md` と伝えると、計画内容を markdown file として保存できます。

> 💡 **もう少し複雑な例を試したいなら**: `/plan Add search and filter capabilities to the book app` を試してみてください。Plan mode は、ちょっとした機能追加からアプリ全体の設計まで対応できます。

> 📚 **Autopilot mode**: Shift+Tab を押すと、3 つ目のモードとして **Autopilot** があることに気づいたかもしれません。Autopilot mode では、各 step ごとに入力を待たず、Copilot が計画全体を進めてくれます。イメージとしては、同僚に「終わったら教えて」と仕事を渡す感覚です。一般的な流れは plan → accept → autopilot なので、まずは plan を上手に作れることが大切です。`copilot --autopilot` で直接起動することもできます。まずは Interactive と Plan に慣れてから、準備ができたら [official docs](https://docs.github.com/copilot/concepts/agents/copilot-cli/autopilot) を参照してください。

---

### Mode 3: Programmatic Mode

<img src="assets/programmatic-mode.png" alt="Programmatic Mode - 店員さんと会話せずにすばやく注文するドライブスルーのような使い方" width="250"/>

**向いている場面**: 自動化、scripts、CI/CD、単発 command。店員さんと会話せずにすばやく注文するドライブスルーのような感覚です。

対話が不要な 1 回きりの command には `-p` flag を使います。

```bash
# コードを生成
copilot -p "Write a function that checks if a number is even or odd"

# すばやく質問
copilot -p "How do I read a JSON file in Python?"
```

**ここでのポイント**: Programmatic mode は、すばやく答えを返して終了します。会話はなく、入力 → 出力というシンプルな流れです。

<details>
<summary>📚 <strong>さらに先へ: Programmatic Mode を script で使う</strong>（クリックで展開）</summary>

慣れてきたら、shell script の中で `-p` を使うこともできます。

```bash
#!/bin/bash

# commit message を自動生成
COMMIT_MSG=$(copilot -p "Generate a commit message for: $(git diff --staged)")
git commit -m "$COMMIT_MSG"

# ファイルをレビュー
copilot --allow-all -p "Review @myfile.py for issues"
```
> ⚠️ **`--allow-all` について**: この flag を付けると、Copilot CLI はファイルの読み取り、command の実行、URL へのアクセスなどを、毎回確認せずに行えるようになります。Programmatic mode（`-p`）では対話的に承認できないため、この設定が必要です。必ず自分で書いた prompt と、信頼できる directory でだけ使ってください。信頼できない入力や機密性の高い directory では使わないでください。

</details>

---

## 最初に覚えたい slash command

Copilot CLI を使い始める段階では、まず次の command を覚えるのがおすすめです。

| Command | できること | 使う場面 |
|---------|------------|----------|
| `/ask` | 会話履歴に影響させずに、ちょっとした質問をする | 今のタスクを崩さずに短く確認したいとき |
| `/clear` | 会話を消して最初からやり直す | 話題を切り替えるとき |
| `/help` | 使える command を一覧表示する | command を忘れたとき |
| `/model` | AI model を表示または切り替える | AI model を変更したいとき |
| `/plan` | コードを書く前に進め方を整理する | 複雑な機能を扱うとき |
| `/research` | GitHub や web source を使って深く調査する | コードを書く前に調べたいテーマがあるとき |
| `/exit` | セッションを終了する | 作業が終わったとき |

> 💡 **`/ask` と通常の chat の違い**: 通常は、送ったメッセージがすべて会話の一部として残り、以後の応答にも影響します。`/ask` は「この質問だけ別扱いにする」ための近道です。たとえば `/ask What does YAML mean?` のような単発の確認をしたいときに、session context を汚さず使えます。

> 💡 **Tab-completion**: slash command を入力中に **Tab** を押すと、command 名を自動補完したり、利用可能な subcommand や引数を順番に切り替えたりできます。正式な command 名を思い出せないときに便利です。

これで最初の準備は十分です。慣れてきたら、ほかの command も少しずつ試してみてください。

> 📚 **Official Documentation**: すべての command と flag を確認したい場合は、[CLI command reference](https://docs.github.com/copilot/reference/cli-command-reference) を参照してください。

<details>
<summary>📚 <strong>追加の command</strong>（クリックで展開）</summary>

> 💡 上の基本 command だけでも、日常的な作業の多くをこなせます。この一覧は、さらに広げて使いたくなったときのための参考です。

### Agent Environment

| Command | できること |
|---------|------------|
| `/agent` | 利用可能な agent を参照して選択する |
| `/env` | 読み込まれている environment の詳細を表示する。どの instructions、MCP servers、skills、agents、plugins が有効か確認できる |
| `/init` | repository 用の Copilot instructions を初期化する |
| `/mcp` | MCP server の設定を管理する |
| `/settings` | ユーザー設定を 1 か所で参照・編集できる対話ダイアログを開く |
| `/skills` | skills を管理して機能を拡張する |

> 💡 agents は [Chapter 04](../04-agents-custom-instructions/README.md)、skills は [Chapter 05](../05-skills/README.md)、MCP servers は [Chapter 06](../06-mcp-servers/README.md) で扱います。

### Models and Subagents

| Command | できること |
|---------|------------|
| `/delegate` | タスクを GitHub Copilot cloud agent に委譲する |
| `/fleet` | 複雑なタスクを並列 subtasks に分割して高速化する |
| `/model` | AI model を表示または切り替える |
| `/tasks` | バックグラウンドの subagents や detached shell sessions を表示する |

### Code

| Command | できること |
|---------|------------|
| `/diff` | 現在の directory にある変更内容を確認する |
| `/pr` | 現在の branch の pull request を操作する |
| `/research` | GitHub と web source を使って詳細な調査を実行する |
| `/review` | code-review agent を実行して変更内容を分析する |
| `/terminal-setup` | multiline input（shift+enter と ctrl+enter）を有効にする |

### Permissions

| Command | できること |
|---------|------------|
| `/add-dir <directory>` | 許可済み一覧に directory を追加する |
| `/allow-all [on\|off\|show]` | すべての permission prompt を自動承認する。`on` で有効化、`off` で無効化、`show` で現在の状態を確認 |
| `/yolo` | `/allow-all on` の短縮 alias。すべての permission prompt を自動承認する |
| `/cwd`, `/cd [directory]` | working directory を表示または変更する |
| `/list-dirs` | 許可されている directory をすべて表示する |

> ⚠️ **注意して使ってください**: `/allow-all` と `/yolo` は確認 prompt を省略します。信頼できる project では便利ですが、信頼できないコードに対しては慎重に使ってください。

### Session

| Command | できること |
|---------|------------|
| `/clear` | 現在の session を破棄し（履歴は保存されません）、新しい会話を開始する |
| `/compact` | 会話を要約して context 使用量を減らす（必要なら `/compact focus on the bug list` のように重点も指定可能） |
| `/context` | context window の token 使用量と可視化を表示する |
| `/keep-alive` | Copilot CLI 使用中に system が sleep しないようにする。長時間タスクを laptop で動かすときに便利 |
| `/memory [on\|off\|show]` | persistent memory を有効化、無効化、または表示する。session をまたいで覚えておく facts や preferences を扱う |
| `/new` | 現在の session を終了し（履歴として保存）、新しい会話を開始する |
| `/resume` | 別の session に切り替える（必要に応じて session ID や名前を指定可能） |
| `/rename` | 現在の session の名前を変更する（名前を省略すると自動生成される） |
| `/rewind` | 会話の過去の任意の時点へ戻るための timeline picker を開く |
| `/usage` | quota progress bar を含む、session の使用量メトリクスと統計を表示する |
| `/session` | session 情報と workspace の概要を表示する。`/session delete`、`/session delete <id>`、`/session delete-all` で session を削除できる |
| `/share` | session を markdown file、GitHub gist、または自己完結型 HTML file として export する |
| `/every <interval> <prompt>` | prompt を定期実行する（例: `/every 1h summarize new commits`）。interval は自然言語で指定できる。`/loop` は `/every` の alias |
| `/after <time> <prompt>` | 遅延後に prompt を 1 回だけ実行する（例: `/after 30m run tests`）。time は自然言語で指定できる |

### Display

| Command | できること |
|---------|------------|
| `/statusline`（または `/footer`） | session 下部の status bar に表示する項目（directory、branch、effort、context window、quota）をカスタマイズする |
| `/theme` | terminal theme を表示または設定する |
| `/voice` | ローカルの speech-to-text を使って prompt を音声入力する。typing の代わりに自然に話せる |

### Help and Feedback

| Command | できること |
|---------|------------|
| `/app` | CLI から直接 GitHub app を開く（使えない場合は browser fallback） |
| `/changelog` | CLI version ごとの changelog を表示する |
| `/feedback` | GitHub へ feedback を送信する |
| `/help` | 利用可能な command をすべて表示する |

### Quick Shell Commands

`!` を先頭につけると、AI を介さずに shell command を直接実行できます。

```bash
copilot

> !git status
# AI を介さずに git status を直接実行

> !python -m pytest tests/
# pytest を直接実行
```

### Model の切り替え

Copilot CLI は OpenAI、Anthropic、Google など複数の AI models をサポートしています。利用できる model は、subscription の内容や region によって異なります。使える選択肢を確認したり切り替えたりするには、`/model` を使います。

```bash
copilot
> /model

# 利用可能な model が表示され、そこから選択できます。Sonnet 4.5 を選んでみましょう。
```

> 💡 **Tip**: model によって消費する "premium requests" の量が異なります。**1x** と表示される model（たとえば Claude Sonnet 4.5）は、能力と効率のバランスがよく、標準の選択肢としておすすめです。倍率の高い model は premium request quota を早く消費するので、本当に必要な場面で使うとよいでしょう。

> 💡 **どの model を選べばよいかわからない場合**: model picker で **`Auto`** を選ぶと、Copilot が各 session に最適な利用可能 model を自動で選んでくれます。model 選択に悩みたくない始めたばかりの段階では、よい初期設定です。

> 💡 **model family shortcut**: `/model` picker では、長い一覧をスクロールしなくても、`opus`、`sonnet`、`haiku`、`gpt`、`gemini` のような短い family alias を直接入力できます。Copilot がその family の中から、使える最適な model を選んでくれます。

</details>

---

# 練習

<img src="../assets/practice.png" alt="コードを表示したモニター、ランプ、コーヒーカップ、ヘッドホンが置かれた、ハンズオンに向いた落ち着いたデスク環境" width="800"/>

ここからは、学んだことを実際に試してみましょう。

---

## ▶️ 自分で試してみよう

### Interactive Exploration

Copilot を起動し、follow-up prompt を使いながら book app を段階的に改善してみましょう。

```bash
copilot

> Review @samples/book-app-project/book_app.py - what could be improved?

> Refactor the if/elif chain into a more maintainable structure

> Add type hints to all the handler functions

> /exit
```

### Plan a Feature

コードを書く前に、`/plan` を使って Copilot CLI に実装方針を整理してもらいます。

```bash
copilot

> /plan Add a search feature to the book app that can find books by title or author

# 計画を確認
# 承認または修正
# step-by-step で実装される様子を確認
```

### Programmatic Mode で自動化する

`-p` flag を使うと、Interactive mode に入らずに terminal から直接 Copilot CLI を実行できます。以下の script を repository root で terminal にそのままコピー＆ペーストしてください（Copilot の中ではなく terminal で実行します）。book app 内のすべての Python file をレビューできます。

```bash
# book app 内のすべての Python file をレビュー
for file in samples/book-app-project/*.py; do
  echo "Reviewing $file..."
  copilot --allow-all -p "Quick code quality review of @$file - critical issues only"
done
```

**PowerShell（Windows）:**

```powershell
# book app 内のすべての Python file をレビュー
Get-ChildItem samples/book-app-project/*.py | ForEach-Object {
  $relativePath = "samples/book-app-project/$($_.Name)";
  Write-Host "Reviewing $relativePath...";
  copilot --allow-all -p "Quick code quality review of @$relativePath - critical issues only" 
}
```

---

デモを一通り終えたら、次のバリエーションも試してみてください。

1. **Interactive Challenge**: `copilot` を起動して book app を探索します。`@samples/book-app-project/books.py` について質問し、改善案を 3 回連続で依頼してみましょう。

2. **Plan Mode Challenge**: `/plan Add rating and review features to the book app` を実行します。計画を注意深く読み、本当に筋が通っているか確認してみてください。

3. **Programmatic Challenge**: `copilot --allow-all -p "List all functions in @samples/book-app-project/book_app.py and describe what each does"` を実行します。1 回でうまくいくでしょうか。

---

## 💡 Tip: CLI Session を Web や Mobile から操作する

GitHub Copilot CLI は **remote session** をサポートしており、手元の terminal の前にいなくても、browser（desktop / mobile）や GitHub Mobile app から実行中の CLI session を監視したり操作したりできます。

`--remote` flag で remote session を開始します。

```bash
copilot --remote
```

Copilot CLI にリンクと QR code が表示されます。スマートフォンまたは desktop browser のタブでそのリンクを開くと、session の様子をリアルタイムで確認したり、follow-up prompt を送ったり、plan を見直したり、離れた場所から agent の進行を調整したりできます。session はユーザー単位なので、自分の Copilot CLI session のみアクセスできます。

アクティブな session の途中から remote access を有効にすることもできます。

```
> /remote
```

remote session の詳細は、[Copilot CLI docs](https://docs.github.com/copilot/how-tos/copilot-cli/steer-remotely) を参照してください。

---

## 📝 課題

### Main Challenge: Book App Utilities を改善する

これまでのハンズオンでは `book_app.py` のレビューとリファクタリングに取り組みました。今度は別の file、`utils.py` を使って同じスキルを練習してみましょう。

1. Interactive session を開始する: `copilot`
2. Copilot CLI に file の要約を依頼する: `Summarize @samples/book-app-project/utils.py and explain what each function in this file does`
3. 入力バリデーションの追加を依頼する: `Add validation to get_user_choice() so it handles empty input and non-numeric entries`
4. error handling の改善を依頼する: `What happens if get_book_details() receives an empty string for the title? Add guards for that.`
5. docstring の追加を依頼する: `Add a comprehensive docstring to get_book_details() with parameter descriptions and return values`
6. prompt 間で context が引き継がれる様子を確認する。各改善が前の内容を踏まえて積み上がっていきます
7. `/exit` で終了する

**成功条件**: input validation、error handling、docstring が追加された改善版の `utils.py` を、複数ターンの会話を通じて作成できていること。

<details>
<summary>💡 ヒント（クリックで展開）</summary>

**試せる prompt 例:**
```bash
> @samples/book-app-project/utils.py What does each function in this file do?
> Add validation to get_user_choice() so it handles empty input and non-numeric entries
> What happens if get_book_details() receives an empty string for the title? Add guards for that.
> Add a comprehensive docstring to get_book_details() with parameter descriptions and return values
```

**よくあるつまずき:**
- Copilot CLI から確認の質問をされたら、そのまま自然に答えれば大丈夫です
- context は引き継がれるので、各 prompt が前のやり取りを土台にできます
- 最初からやり直したいときは `/clear` を使います

</details>

### Bonus Challenge: モードを比較する

これまでの例では、検索機能には `/plan` を、まとめてレビューする処理には `-p` を使いました。今度は 1 つの新しいタスク、`BookCollection` class への `list_by_year()` method 追加を題材に、3 つのモードすべてを試してみましょう。

1. **Interactive**: `copilot` を起動し、method の設計と実装を step-by-step で依頼する
2. **Plan**: `/plan Add a list_by_year(start, end) method to BookCollection that filters books by publication year range`
3. **Programmatic**: `copilot --allow-all -p "@samples/book-app-project/books.py Add a list_by_year(start, end) method that returns books published between start and end year inclusive"`

**振り返り**: どのモードが一番自然に感じましたか。どのような場面で使いたいと思いましたか。

---

<details>
<summary>🔧 <strong>よくあるミスと troubleshooting</strong>（クリックで展開）</summary>

### よくあるミス

| Mistake | 起こること | 対処法 |
|---------|------------|--------|
| `exit` と入力してしまい `/exit` を使わない | Copilot CLI は `exit` を command ではなく prompt として扱う | slash command は必ず `/` で始まります |
| 複数ターンの会話に `-p` を使う | `-p` は毎回独立して実行され、前回の内容を覚えません | context を積み上げる会話には Interactive mode（`copilot`）を使います |
| `$` や `!` を含む prompt を quotes なしで入力する | Copilot CLI が受け取る前に shell が特殊文字を解釈してしまう | `copilot -p "What does $HOME mean?"` のように prompt を quotes で囲みます |
| 実行中タスクを止めるために Esc を 1 回だけ押す | 事故防止のため、Esc 1 回では実行中の処理はキャンセルされません | Copilot CLI が処理中の間に **Esc を 2 回** 押します |

### troubleshooting

**"Model not available"** - subscription に含まれていない model の可能性があります。`/model` で利用可能なものを確認してください。

**"Context too long"** - 会話で context window を使い切っています。`/clear` でリセットするか、新しい session を開始してください。

**"Rate limit exceeded"** - 数分待ってから再試行してください。まとめて処理する場合は、間隔を空けつつ Programmatic mode を使う方法も検討してください。

</details>

---

# まとめ

## 🔑 この章の要点

1. **Interactive mode** は探索と試行錯誤のためのものです。context が引き継がれます。ここまでの会話を覚えている相手と話しているような感覚です。
2. **Plan mode** は、通常はより複雑なタスク向けです。実装前に進め方を確認できます。
3. **Programmatic mode** は自動化向けです。対話は不要です。
4. **基本 command**（`/ask`、`/help`、`/clear`、`/plan`、`/research`、`/model`、`/exit`）を覚えれば、日常的な利用の多くをカバーできます。

> 📋 **Quick Reference**: すべての command と shortcut を確認したい場合は、[GitHub Copilot CLI command reference](https://docs.github.com/en/copilot/reference/cli-command-reference) を参照してください。

---

## ➡️ 次に進む

3 つのモードが理解できたので、次は Copilot CLI にコードの context を伝える方法を学びましょう。

**[Chapter 02: Context and Conversations](../02-context-conversations/README.md)** では、次を学びます。

- file や directory を参照するための `@` 構文
- `--resume` と `--continue` を使った session 管理
- context 管理によって Copilot CLI が本当に強力になる理由

---

**[← コースホームに戻る](../README.md)** | **[Chapter 02 に進む →](../02-context-conversations/README.md)**
