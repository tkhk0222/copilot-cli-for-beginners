<!--
---
id: CopilotCLI-02
title: !translate コンテキストと会話
description: !translate ファイルやディレクトリのコンテキストを活用し、以前のセッションを再開しながら、GitHub Copilot CLI と効果的に複数ターンで対話する方法を学びます。
audience: 開発者 / 学生 / 端末ユーザー
slug: context-and-conversations
weight: 3
---
-->

![第 2 章: コンテキストと会話](assets/chapter-header.png)

> **AI が一度に 1 つのファイルだけではなく、コードベース全体を認識できるとしたらどうなるでしょうか?**

この章では、GitHub Copilot CLI の真価であるコンテキスト活用を学びます。`@` 構文でファイルやディレクトリを参照し、Copilot CLI にコードベース全体を理解させる方法を身につけます。さらに、セッションをまたいで会話を継続する方法、数日後に中断地点から再開する方法、単一ファイルのレビューでは見逃しやすい問題をクロスファイル分析で見つける方法を確認します。

## 🎯 学習目標

この章を終えると、次のことができるようになります。

- ファイル、ディレクトリ、イメージを参照するには、`@` 構文を使用します。
- 前のセッションを `--resume` と `--continue` で再開する
- [context window](../GLOSSARY.md#context-window) の仕組みを理解する
- 効果的な複数ターンの会話を書く
- マルチプロジェクトワークフローのディレクトリ権限を管理する

> ⏱️ **推定時間**: ~50 分 (20 分の読書 + 30 分の実践)

---

## 🧩 現実世界の例え: 同僚と働く

<img src="assets/colleague-context-analogy.png" alt="Context Makes the Difference - Without vs With Context" width="800"/>

*同僚と同じく、Copilot CLI も読心術は使えません。十分な情報を渡すほど、狙いを絞ったサポートを受けやすくなります。*

同僚にバグを説明するところを想像してください。

> **context** がない場合: 「書籍アプリは動作しません。」

> **context** の場合: 「`books.py`、特に `find_book_by_title` 関数に注目してください。大文字と小文字を区別しないマッチングが行われていません。」

context を Copilot CLI に提供するには、*`@` 構文* を使用して、Copilot CLI が特定のファイルを指すようにします。

---

# 必須: 基本的なコンテキスト

<img src="assets/essential-basic-context.png" alt="Glowing code blocks connected by light trails representing how context flows through Copilot CLI conversations" width="800"/>

このセクションでは、context を効果的に使用するために必要なすべてについて説明します。まずはこれらの基本をマスターしましょう。

---

## @ 構文

`@` シンボルは、プロンプト内のファイルとディレクトリを参照します。これは、Copilot CLI に「このファイルを見てください」と伝える方法です。

> 💡 **注意**: このコースのすべての例では、このリポジトリに含まれる `samples/` フォルダーを使用するため、すべてのコマンドを直接試すことができます。

### 今すぐ試してみましょう (セットアップは必要ありません)

コンピュータ上の任意のファイルでこれを試すことができます。

```bash
copilot

# Point at any file you have
> Explain what @package.json does
> Summarize @README.md
> What's in @.gitignore and why?
```

> 💡 **手元にプロジェクトがない場合は、** 簡単なテスト ファイルを作成します。
> ```bash
> echo "def greet(name): return 'Hello ' + name" > test.py
> copilot
> > What does @test.py do?
> ```

### 基本的な @ パターン

|パターン|何をするのか|使用例|
|---------|--------------|-------------|
|`@file.py`|単一のファイルを参照する|`Review @samples/book-app-project/books.py`|
|`@folder/`|ディレクトリ内のすべてのファイルを参照する|`Review @samples/book-app-project/`|
|`@file1.py @file2.py`|複数のファイルを参照する|`Compare @samples/book-app-project/book_app.py @samples/book-app-project/books.py`|

### 単一のファイルを参照する

```bash
copilot

> Explain what @samples/book-app-project/utils.py does
```

---

<details>
<summary>🎬 実際に見てみましょう!</summary>

![ファイルコンテキストのデモ](assets/file-context-demo.gif)

*デモ出力は異なります。実際のモデル、ツール、および応答は、ここに示されているものとは異なります。*

</details>

---

### 複数のファイルを参照する

```bash
copilot

> Compare @samples/book-app-project/book_app.py and @samples/book-app-project/books.py for consistency
```

### ディレクトリ全体を参照する

```bash
copilot

> Review all files in @samples/book-app-project/ for error handling
```

---

## Cross-File Intelligence

ここからがコンテキスト活用の本番です。単一ファイルの分析も有用ですが、複数ファイルを横断した分析で見える世界は大きく変わります。

<img src="assets/cross-file-intelligence.png" alt="Cross-File Intelligence - comparing single-file vs cross-file analysis showing how analyzing files together reveals bugs, data flow, and patterns invisible in isolation" width="800"/>

### デモ: 複数のファイルにまたがるバグの検索

```bash
copilot

> @samples/book-app-project/book_app.py @samples/book-app-project/books.py
>
> How do these files work together? What's the data flow?
```

> 💡 **高度なオプション**: セキュリティに重点を置いたクロスファイル分析の場合は、Python セキュリティの例を試してください。
> ```bash
> > @samples/buggy-code/python/user_service.py @samples/buggy-code/python/payment_processor.py
> > Find security vulnerabilities that span BOTH files
> ```

---

<details>
<summary>🎬 実際に見てみましょう!</summary>

![複数ファイルのデモ](assets/multi-file-demo.gif)

*デモ出力は異なります。実際のモデル、ツール、および応答は、ここに示されているものとは異なります。*

</details>

---

**Copilot CLI が発見したもの**:

```
Cross-Module Analysis
=====================

1. DATA FLOW PATTERN
   book_app.py creates BookCollection instance and calls methods
   books.py defines BookCollection class and manages data persistence

   Flow: book_app.py (UI) → books.py (business logic) → data.json (storage)

2. DUPLICATE DISPLAY FUNCTIONS
   book_app.py:9-21    show_books() function
   utils.py:28-36      print_books() function

   Impact: Two nearly identical functions doing the same thing. If you update
   one (like changing the format), you must remember to update the other.

3. INCONSISTENT ERROR HANDLING
   book_app.py handles ValueError from year conversion
   books.py silently returns None/False on errors

   Pattern: No unified approach to error handling across modules
```

**これが重要な理由**: 単一ファイルのレビューでは全体像が見えなくなります。ファイル間の分析のみで次のことが明らかになります。
- **統合する必要がある重複コード**
- **データ フロー パターン** コンポーネントがどのように相互作用するかを示します
- 保守性に影響を与える **アーキテクチャの問題**

---

### デモ: 60 秒でコードベースを理解する

<img src="assets/codebase-understanding.png" alt="Split-screen comparison showing manual code review taking 1 hour versus AI-assisted analysis taking 10 seconds" width="800" />

新しいプロジェクトに参加したときも、Copilot CLI を使えば短時間で全体像を把握できます。

```bash
copilot

> @samples/book-app-project/
>
> In one paragraph, what does this app do and what are its biggest quality issues?
```

**得られるもの**:
```
This is a CLI book collection manager that lets users add, list, remove, and
search books stored in a JSON file. The biggest quality issues are:

1. Duplicate display logic - show_books() and print_books() do the same thing
2. Inconsistent error handling - some errors raise exceptions, others return False
3. No input validation - year can be 0, empty strings accepted for title/author
4. Missing tests - no test coverage for critical functions like find_book_by_title

Priority fix: Consolidate duplicate display functions and add input validation.
```

**結果**: 1 時間かかるコード読み取りが 10 秒に圧縮されます。どこに焦点を当てるべきかを正確に知っています。

---

## 実践例

### 例 1: コンテキストを使用したコード レビュー

```bash
copilot

> @samples/book-app-project/books.py Review this file for potential bugs

# Copilot CLI now has the full file content and can give specific feedback:
# "Line 49: Case-sensitive comparison may miss books..."
# "Line 29: JSON decode errors are caught but data corruption isn't logged..."

> What about @samples/book-app-project/book_app.py?

# Now reviewing book_app.py, but still aware of books.py context
```

### 例 2: コードベースを理解する

```bash
copilot

> @samples/book-app-project/books.py What does this module do?

# Copilot CLI reads books.py and understands the BookCollection class

> @samples/book-app-project/ Give me an overview of the code structure

# Copilot CLI scans the directory and summarizes

> How does the app save and load books?

# Copilot CLI can trace through the code it's already seen
```

<details>
<summary>🎬 マルチターンの会話を実際に見てみましょう!</summary>

![マルチターンデモ](assets/multi-turn-demo.gif)

*デモ出力は異なります。実際のモデル、ツール、および応答は、ここに示されているものとは異なります。*

</details>

### 例 3: 複数ファイルのリファクタリング

```bash
copilot

> @samples/book-app-project/book_app.py @samples/book-app-project/utils.py
> I see duplicate display functions: show_books() and print_books(). Help me consolidate these.

# Copilot CLI sees both files and can suggest how to merge the duplicate code
```

---

## セッション管理

セッションは作業中に自動保存されます。以前のセッションを再開して、中断したところから続けられます。

### セッションの自動保存

すべての会話は自動的に保存されます。普通に終了してください:

```bash
copilot

> @samples/book-app-project/ Let's improve error handling across all modules

[... do some work ...]

> /exit
```

### 最新のセッションを再開する

```bash
# Continue where you left off
copilot --continue
```

### 特定のセッションを再開する

```bash
# Pick from a list of sessions interactively
copilot --resume

# -r is a shorthand for --resume (saves some typing!)
copilot -r

# Or resume a specific session by ID
copilot --resume=abc123

# Or resume by the name you gave the session
copilot --resume="my book app review"
```

> 💡 **session ID はどうやって見つけますか?** 覚える必要はありません。ID なしで `copilot --resume` を実行すると、過去のセッション（名前、ID、最終アクティブ時刻）の一覧が対話形式で表示されます。そこから選ぶだけです。
>
> **複数の端末では?** 端末ウィンドウごとに独立した session/context が作られます。Copilot CLI を 3 つの端末で開けば、3 つの別セッションになります。`--resume` はどの端末からでも一覧を参照でき、`--continue` は現在の作業ディレクトリのセッションを優先し、なければ直近でアクティブだったセッションを再開します。
>
> **再起動せずにセッションを切り替えられますか?** はい。アクティブな session 内で `/resume` を使えます。
> ```
> > /resume
> # Shows a list of sessions to switch to
> ```

### セッションを整理する

後で見つけられるように、sessions に意味のある名前を付けます。 session の起動時に名前を付けることも、session 内でいつでも名前を変更することもできます。

```bash
# Name a session right when you start it
copilot --name book-app-review

# Or rename the current session from inside
copilot

> /rename book-app-review
# Session renamed for easier identification
```

session に名前を付けたら、リストを参照せずに名前で直接再開できます。

```bash
copilot --resume=book-app-review
```

不要になった sessions をクリーンアップするには、session 内から `/session delete` を使用します。

```bash
copilot

> /session delete            # Deletes the current session
> /session delete abc123     # Deletes a specific session by ID
> /session delete-all        # Deletes all sessions (use with care!)
```

### セッション間での永続的なメモリ

セッションは会話履歴を保存しますが、**メモリ**はさらに一歩進んで、Copilot CLI が単一の会話内だけでなく、*すべての sessions* にわたって設定と事実を記憶できるようにします。

```bash
copilot

> /memory show
# Shows what Copilot CLI currently remembers about you and your project

> /memory on
# Enables memory (on by default if your account supports it)

> /memory off
# Disables memory (useful if you prefer a fresh slate each time)
```

たとえば、Copilot CLI に「Python のテストではいつも pytest を使いたい」と伝えると、その好みを記憶し、今後のセッションで自動的に反映してくれます。毎回伝え直す必要はありません。

> 💡 **メモリとセッション**: セッションでは会話履歴が保存されるため、特定のタスクを再開できます。メモリには、Copilot が将来の作業に適用できる再利用可能なリポジトリ ファクトとユーザー設定が保存されます。 sessions はタスク ノートブック、メモリは Copilot が引き継ぐことができる再利用可能な context と考えてください。

### コンテキストの確認と管理

ファイルや会話を追加すると、Copilot CLI の [context ウィンドウ](../GLOSSARY.md#context-window) がいっぱいになります。制御を維持するために役立ついくつかのコマンドが利用可能です。

```bash
copilot

> /context
Context usage: 62k/200k tokens (31%)

> /clear
# Abandons the current session (no history saved) and starts a fresh conversation

> /new
# Ends the current session (saving it to history for search/resume) and starts a fresh conversation

> /rewind
# Opens a timeline picker allowing you to roll back to an earlier point in your conversation
```

> 💡 **`/clear` または `/new`** を使用する場合: Books.py をレビューしていて、utils.py の議論に切り替えたい場合は、最初に /new (または session 履歴が必要ない場合は /clear) を実行します。そうしないと、古いトピックの古い context が応答を混乱させる可能性があります。

> 💡 **間違いを犯した場合、または別のアプローチを試したい場合は、** `/rewind` を使用して (または Esc を 2 回押して) **タイムライン ピッカー**を開き、会話の最新の時点だけでなく、以前の時点にロールバックできます。これは、間違った道をたどり、完全にやり直すことなく元に戻りたい場合に便利です。

---

### 中断したところから再開

<img src="assets/session-persistence-timeline.png" alt="Timeline showing how GitHub Copilot CLI sessions persist across days - start on Monday, resume on Wednesday with full context restored" width="800"/>

*セッションは終了時に自動保存されます。数日後に完全な context で再開: ファイル、問題、進行状況はすべて記憶されています。*

複数日に渡るこのワークフローを想像してください。

```bash
# Monday: Start book app review with a name right from the beginning
copilot --name book-app-review

> @samples/book-app-project/books.py
> Review and number all code quality issues

Quality Issues Found:
1. Duplicate display functions (book_app.py & utils.py) - MEDIUM
2. No input validation for empty strings - MEDIUM
3. Year can be 0 or negative - LOW
4. No type hints on all functions - LOW
5. Missing error logging - LOW

> Fix issue #1 (duplicate functions)
# Work on the fix...

> /exit
```

```bash
# Wednesday: Resume exactly where you left off, by name
copilot --resume=book-app-review

> What issues remain unfixed from our book app review?

Remaining issues from our book-app-review session:
2. No input validation for empty strings - MEDIUM
3. Year can be 0 or negative - LOW
4. No type hints on all functions - LOW
5. Missing error logging - LOW

Issue #1 (duplicate functions) was fixed on Monday.

> Let's tackle issue #2 next
```

**これが強力な理由**: 数日後、Copilot CLI は次のことを思い出します。
- 作業していた正確なファイル
- 問題の番号付きリスト
- すでに対処したものはどれですか
- あなたの会話のcontext

再説明はありません。ファイルの再読み込みはありません。そのまま作業を続けてください。

---

**🎉 これで基本事項がわかりました!** `@` 構文、session 管理 (`--name`/`--continue`/`--resume`/`/rename`)、および context コマンド (`/context`/`/clear`) だけで生産性を高めるのに十分です。以下はすべてオプションです。準備ができたら戻ってください。

---

# オプション: さらに深く掘り下げる

<img src="assets/optional-going-deeper.png" alt="Abstract crystal cave in blue and purple tones representing deeper exploration of context concepts" width="800"/>

これらは基本編を土台にした発展トピックです。**興味のあるものだけ読むか、[Practice](#practice) に進んでください。**

|について学びたいのですが...|にジャンプ|
|---|---|
|ワイルドカード パターンと高度な session コマンド|[追加の @ パターンとセッション コマンド](#additional-patterns)|
|複数のプロンプトにわたる context に基づく構築|[コンテキストを意識した会話](#context-aware-conversations)|
|トークン制限と`/compact`|[コンテキスト ウィンドウについて](#understanding-context-windows)|
|参照する適切なファイルを選択する方法|[参照する内容の選択](#choosing-what-to-reference)|
|スクリーンショットとモックアップの分析|[画像の操作](#working-with-images)|

<details>
<summary><strong>追加の @ パターンとセッション コマンド</strong></summary>
<a id="additional-patterns"></a>

### 追加の @ パターン

パワー ユーザー向けに、Copilot CLI はワイルドカード パターンと画像参照をサポートしています。

|パターン|何をするのか|
|---------|--------------|
|`@folder/*.py`|フォルダー内のすべての .py ファイル|
|`@**/test_*.py`|再帰的ワイルドカード: どこにでもあるすべてのテスト ファイルを検索します。|
|`@image.png`|UI レビュー用の画像ファイル|

```bash
copilot

> Find all TODO comments in @samples/book-app-project/**/*.py
```

### セッション情報の表示

```bash
copilot

> /session
# Shows current session details and workspace summary

> /usage
# Shows session metrics and statistics
```

### セッションを共有する

```bash
copilot

> /share file ./my-session.md
# Exports session as a markdown file

> /share gist
# Creates a GitHub gist with the session

> /share html
# Exports session as a self-contained interactive HTML file
# Useful for sharing polished session reports with teammates or saving for reference
```

</details>

<details>
<summary><strong>コンテキストを意識した会話</strong></summary>
<a id="context-aware-conversations"></a>

### コンテキストを意識した会話

魔法は、複数ターンの会話を重ねてお互いを構築するときに起こります。

#### 例: プログレッシブエンハンスメント

```bash
copilot

> @samples/book-app-project/books.py Review the BookCollection class

Copilot CLI: "The class looks functional, but I notice:
1. Missing type hints on some methods
2. No validation for empty title/author
3. Could benefit from better error handling"

> Add type hints to all methods

Copilot CLI: "Here's the class with complete type hints..."
[Shows typed version]

> Now improve error handling

Copilot CLI: "Building on the typed version, here's improved error handling..."
[Adds validation and proper exceptions]

> Generate tests for this final version

Copilot CLI: "Based on the class with types and error handling..."
[Generates comprehensive tests]
```

各プロンプトが以前の作業に基づいてどのように構築されているかに注目してください。これがcontextの力です。

</details>

<details>
<summary><strong>コンテキスト ウィンドウについて</strong></summary>
<a id="understanding-context-windows"></a>

### Understanding Context Windows

`/context` と `/clear` については、すでに基本事項を理解しています。 context ウィンドウがどのように機能するかを詳しく説明します。

すべての AI には「context ウィンドウ」があり、これは一度に検討できるテキストの量です。

<img src="assets/context-window-visualization.png" alt="Context Window Visualization" width="800"/>

*context window は机のようなものです。一度に載せられる量には限りがあります。ファイル、会話履歴、system prompt はすべてその枠を使います。*

#### 限界で何が起こるか

```bash
copilot

> /context

Context usage: 45,000 / 128,000 tokens (35%)

# As you add more files and conversation, this grows

> @large-codebase/

Context usage: 120,000 / 128,000 tokens (94%)

# Warning: Approaching context limit

> @another-large-file.py

Context limit reached. Older context will be summarized.
```

#### `/compact` コマンド

context がいっぱいになっても会話を失いたくない場合は、`/compact` が履歴を要約して tokens を解放します。

```bash
copilot

> /compact
# Summarizes conversation history, freeing up context space
# Your key findings and decisions are preserved
```

また、`/compact` にオプションのフォーカス指示を与えて、要約内で何を優先するかを決定することもできます。

```bash
copilot

> /compact focus on the list of bugs we found and decisions made
# Summarizes history, keeping bug list and decisions prominent
```

> 💡 **フォーカス指示を使用する場合**: 会話で多くのトピックが取り上げられている場合、フォーカス指示を使用すると、`/compact` が次のステップに最も関連する部分を保持できるため、スレッドを見失うことがなくなります。

#### コンテキスト効率のヒント

|状況|アクション|なぜ|
|-----------|--------|-----|
|新しいトピックを始める|`/clear`|無関係なcontextを削除します|
|間違った道を進んだ|`/rewind`|以前の時点にロールバックする|
|長い会話|`/compact`|履歴を要約し、tokens を解放します|
|特定のファイルが必要です|`@folder/` ではなく `@file.py`|必要なものだけをロードします|
|限界に達する|`/new` または `/clear`|新鮮なcontext|
|複数のトピック|トピックごとに `/rename` を使用する|再開は簡単です session|

#### 大規模なコードベースのベスト プラクティス

1. **具体的に指定してください**: `@samples/book-app-project/` ではなく `@samples/book-app-project/books.py`
2. **トピック間で context をクリア**: フォーカスを切り替えるときは `/new` または `/clear` を使用します
3. **`/compact`** を使う: 会話履歴を要約して context を空ける
4. **複数の sessions を使用する**: 機能またはトピックごとに 1 つの session を使用します

</details>

<details>
<summary><strong>何を参照するかを選択する</strong></summary>
<a id="choosing-what-to-reference"></a>

### 何を参照するかを選択する

context に関しては、すべてのファイルが同じというわけではありません。賢明に選択する方法は次のとおりです。

#### ファイルサイズの考慮事項

|ファイルサイズ|おおよその[トークン](../GLOSSARY.md#token)|戦略|
|-----------|-------------------|----------|
|小規模 (100 行未満)|~500～1,500 tokens|ご自由に参照してください|
|中 (100 ～ 500 行)|~1,500～7,500 tokens|特定のファイルを参照する|
|大規模 (500 行以上)|7,500+ tokens|選択して特定のファイルを使用する|
|非常に大きい (1000 行以上)|15,000+ tokens|セクションの分割または対象を絞り込むことを検討する|

**具体的な例:**
- ブック アプリの 4 Python ファイルを合計すると、およそ 2,000 ～ 3,000 tokens
- 一般的な Python モジュール (200 行) ≈ 3,000 tokens
- Flask API ファイル (400 行) ≈ 6,000 tokens
- package.json ≈ 200-500 tokens
- 短いプロンプト + 応答 ≈ 500-1,500 tokens

> 💡 **コードの簡単な見積もり:** コード行を ~15 倍して、およそ tokens を取得します。これは単なる推定値であることに注意してください。

#### 含めるものと除外するもの

**高価値** (以下を含む):
- エントリ ポイント (`book_app.py`、`main.py`、`app.py`)
- 質問している特定のファイル
- ターゲットファイルによって直接インポートされたファイル
- 構成ファイル (`requirements.txt`、`pyproject.toml`)
- データモデルまたはデータクラス

**下限値** (除外することを検討してください):
- 生成されたファイル (コンパイルされた出力、バンドルされたアセット)
- ノードモジュールまたはベンダーディレクトリ
- 大きなデータ ファイルまたはフィクスチャ
- 質問に関係のないファイル

#### 特異性スペクトル

```
Less specific ────────────────────────► More specific
@samples/book-app-project/                      @samples/book-app-project/books.py:47-52
     │                                       │
     └─ Scans everything                     └─ Just what you need
        (uses more context)                      (preserves context)
```

**広範囲に展開すべき場合** (`@samples/book-app-project/`):
- 初期のコードベースの探索
- 多くのファイルからパターンを見つける
- アーキテクチャのレビュー

**具体的なタイミング** (`@samples/book-app-project/books.py`):
- 特定の問題のデバッグ
- 特定のファイルのコードレビュー
- 単一の機能について質問する

#### 実践例: 段階的なコンテキストの読み込み

```bash
copilot

# Step 1: Start with structure
> @package.json What frameworks does this project use?

# Step 2: Narrow based on answer
> @samples/book-app-project/ Show me the project structure

# Step 3: Focus on what matters
> @samples/book-app-project/books.py Review the BookCollection class

# Step 4: Add related files only as needed
> @samples/book-app-project/book_app.py @samples/book-app-project/books.py How does the CLI use the BookCollection?
```

この段階的なアプローチにより、context は集中力と効率性を維持できます。

</details>

<details>
<summary><strong>画像の操作</strong></summary>
<a id="working-with-images"></a>

### 画像の操作

`@` 構文を使用して会話に画像を含めることも、**クリップボードから貼り付ける** (Cmd+V / Ctrl+V) こともできます。 Copilot CLI は、スクリーンショット、モックアップ、図を分析して、UI デバッグ、設計実装、エラー分析に役立てることができます。

```bash
copilot

> @assets/screenshot.png What is happening in this image?

> @assets/mockup.png Write the HTML and CSS to match this design. Place it in a new file called index.html and put the CSS in styles.css.
```

> 📖 **詳細**: サポートされている形式、実用的な使用例、画像とコードを組み合わせるヒントについては、[追加のコンテキスト機能](../appendices/additional-context.md#working-with-images) を参照してください。

</details>

---

<a id="practice"></a>
# Practice

<img src="../assets/practice.png" alt="Warm desk setup with monitor showing code, lamp, coffee cup, and headphones ready for hands-on practice" width="800"/>

ここまで学んだ context と session 管理のスキルを実際に使ってみましょう。

---

## ▶️ 自分で試してみる

### プロジェクト全体のレビュー

このコースには、そのまま試せるサンプルファイルが含まれています。copilot を起動して、次のプロンプトを実行してください。

```bash
copilot

> @samples/book-app-project/ Give me a code quality review of this project

# Copilot CLI will identify issues like:
# - Duplicate display functions
# - Missing input validation
# - Inconsistent error handling
```

> 💡 **独自のファイルで試してみますか?** 小さな Python プロジェクト (`mkdir -p my-project/src`) を作成し、いくつかの .py ファイルを追加して、`@my-project/src/` を使用してそれらを確認します。必要に応じて、copilot にサンプル コードの作成を依頼できます。

### セッションのワークフロー

```bash
copilot

> /rename book-app-review
> @samples/book-app-project/books.py Let's add input validation for empty titles

[Copilot CLI suggests validation approach]

> Implement that fix
> Now consolidate the duplicate display functions in @samples/book-app-project/
> /exit

# Later - resume where you left off
copilot --continue

> Generate tests for the changes we made
```

---

デモが完了したら、次のバリエーションを試してください。

1. **クロスファイル チャレンジ**: book_app.py とbooks.py がどのように連携するかを分析します。
   ```bash
   copilot
   > @samples/book-app-project/book_app.py @samples/book-app-project/books.py
   > What's the relationship between these files? Are there any code smells?
   ```

2. **セッション チャレンジ**: session を開始し、`/rename my-first-session` という名前を付けて、何か作業し、`/exit` で終了して、`copilot --continue` を実行します。あなたが何をしていたかを覚えていますか？

3. **コンテキスト チャレンジ**: セッションの途中で `/context` を実行し、tokens の使用量を確認します。次に `/compact` を試し、もう一度確認してください。（`/compact` の詳細は「Going Deeper」の [Understanding Context Windows](#understanding-context-windows) を参照）

**セルフチェック**: `@folder/` が各ファイルを個別に開くより強力である理由を説明できれば、context を理解できます。

---

## 📝 課題

### 主な課題: データ フローのトレース

実践的な例では、コード品質のレビューと入力検証に焦点を当てました。次に、別のタスクで同じ context スキルを練習し、アプリ内でデータがどのように移動するかを追跡します。

1. インタラクティブな session を開始します: `copilot`
2. `books.py` と `book_app.py` を一緒に参照します。
`@samples/book-app-project/books.py @samples/book-app-project/book_app.py Trace how a book goes from user input to being saved in data.json. What functions are involved at each step?`
3. 追加の context のデータ ファイルを取り込みます。
`@samples/book-app-project/data.json What happens if this JSON file is missing or corrupted? Which functions would fail?`
4. ファイル間の改善を要求します。
`@samples/book-app-project/books.py @samples/book-app-project/utils.py Suggest a consistent error-handling strategy that works across both files.`
5. session の名前を `/rename data-flow-analysis` に変更します。
6. `/exit` で終了し、`copilot --continue` で再開し、データ フローに関するフォローアップの質問をします。

**成功基準**: 複数のファイルにわたってデータを追跡し、名前付き session を再開し、ファイル間の提案を取得できます。

<details>
<summary>💡 ヒント (クリックして展開)</summary>

**はじめる：**
```bash
cd /path/to/copilot-cli-for-beginners
copilot
> @samples/book-app-project/books.py @samples/book-app-project/book_app.py Trace how a book goes from user input to being saved in data.json.
> @samples/book-app-project/data.json What happens if this file is missing or corrupted?
> /rename data-flow-analysis
> /exit
```

次に、`copilot --continue` で再開します。

**便利なコマンド:**
- `@file.py` - 単一のファイルを参照する
- `@folder/` - フォルダー内のすべてのファイルを参照します (末尾の `/` に注意してください)
- `/context` - context の使用量を確認します
- `/rename <name>` - 簡単に再開できるよう、session という名前を付けます

</details>

### ボーナスチャレンジ: コンテキストの制限

1. `@samples/book-app-project/` を使用して、すべてのブック アプリ ファイルを一度に参照します
2. さまざまなファイル (`books.py`、`utils.py`、`book_app.py`、`data.json`) についていくつかの詳細な質問をします。
3. `/context` を実行して使用状況を確認します。どれくらいですぐに埋まってしまいますか？
4. `/compact` を使用してスペースを取り戻す練習をしてから、会話を続けてください
5. ファイル参照をより具体的にして (フォルダー全体ではなく `@samples/book-app-project/books.py` など)、それが context の使用にどのような影響を与えるかを確認してください。

---

<details>
<summary>🔧 <strong>よくある間違いとトラブルシューティング</strong> (クリックして展開)</summary>

### よくある間違い

|間違い|起きること|対処法|
|---------|--------------|-----|
|ファイル名の前の`@`を忘れる|Copilot CLI は「books.py」をプレーンテキストとして扱います|ファイルを参照するには `@samples/book-app-project/books.py` を使用してください|
|sessions が自動的に永続化されることを期待しています|`copilot` を新しく開始すると、以前の context はすべて失われます|`--continue` (最後の session) または `--resume` (session を選択) を使用してください|
|現在のディレクトリ以外のファイルを参照する|「許可が拒否されました」または「ファイルが見つかりません」エラー|`/add-dir /path/to/directory` を使用してアクセスを許可します|
|トピックを切り替えるときに `/clear` を使用しない|古い context は新しいトピックに関する回答を混乱させます|別のタスクを開始する前に `/clear` を実行してください|

### トラブルシューティング

**「ファイルが見つかりません」エラー** - 正しいディレクトリにいることを確認してください。

```bash
pwd  # Check current directory
ls   # List files

# Then start copilot and use relative paths
copilot

> Review @samples/book-app-project/books.py
```

**「許可が拒否されました」** - ディレクトリを許可リストに追加します。

```bash
copilot --add-dir /path/to/directory

# Or in a session:
> /add-dir /path/to/directory
```

**コンテキストがすぐに埋まってしまう**:
- ファイル参照をより具体的にする
- 異なるトピック間で `/clear` を使用する
- 複数のsessionsに作業を分割する

</details>

---

# まとめ

## 🔑 重要なポイント

1. **`@` 構文** は、ファイル、ディレクトリ、およびイメージについて Copilot CLI context を提供します
2. **複数ターンの会話**: context が蓄積されるほど精度が上がる
3. **セッションの自動保存**: 起動時に `--name` と名前を付けるか、`--resume=<name>` と名前で再開するか、`--continue` を使用して最新の session を選択します。
4. **コンテキスト ウィンドウ**には制限があります。`/clear`、`/compact`、`/context`、`/new`、`/rewind` を使用して管理します。 `/compact focus on <topic>` を使用して、概要に保持する内容を形成します
5. **永続的なメモリ** (`/memory`) により、Copilot CLI は現在のものだけでなく、*すべて* sessions の設定と事実を記憶できます。
6. **許可フラグ** (`--add-dir`、`--allow-all`) は、マルチディレクトリ アクセスを制御します。賢く利用しましょう！
7. **画像参照** (`@screenshot.png`): UI の問題を視覚的にデバッグしやすくなる

> 📚 **公式ドキュメント**: context、sessions、およびファイルの操作に関する完全なリファレンスについては、[Copilot CLI を使用してください](https://docs.github.com/copilot/how-tos/copilot-cli/use-copilot-cli)。

> 📋 **クイック リファレンス**: コマンドとショートカットの完全なリストについては、[GitHub Copilot CLI コマンド リファレンス](https://docs.github.com/en/copilot/reference/cli-command-reference) を参照してください。

---

## ➡️ 次は何ですか

Copilot CLI context を指定できるようになったので、実際の開発タスクで実行してみましょう。学んだばかりの context テクニック (ファイル参照、ファイル間分析、および session 管理) は、次の章の強力なワークフローの基礎となります。

**[第 3 章: 開発ワークフロー](../03-development-workflows/README.md)** では、次のことを学習します。

- コードレビューのワークフロー
- リファクタリングパターン
- デバッグ支援
- テストの生成
- Gitの統合

---

**[← 第 01 章に戻る](../01-setup-and-first-steps/README.md)** | **[第03章へ続く→](../03-development-workflows/README.md)**
