<!--
---
id: CopilotCLI-03
title: !translate 開発ワークフロー
description: !translate コードレビュー、リファクタリング、デバッグ、テスト生成、Git 連携など、日々の開発ワークフローで GitHub Copilot CLI を活用する方法を学びます。
audience: 開発者 / 学生 / 端末ユーザー
slug: development-workflows
weight: 4
---
-->

![第 03 章: 開発ワークフロー](assets/chapter-header.png)

> **AI が、質問することさえ知らなかったバグを見つけてくれたらどうなるでしょうか?**

この章では、GitHub Copilot CLI を日々の開発作業の中心で使っていきます。テスト、リファクタリング、デバッグ、Git など、すでに普段使っているワークフローの中で活用する方法を学びます。

## 🎯 学習目標

この章を終えると、次のことができるようになります。

- Copilot CLI を使用して包括的なコード レビューを実行する
- レガシーコードを安全にリファクタリングする
- AI 支援による問題のデバッグ
- テストを自動的に生成する
- Copilot CLI を git ワークフローと統合する

> ⏱️ **推定時間**: ~60 分 (15 分間の読書 + 45 分間の実践)

---

## 🧩 現実世界の例え: 大工のワークフロー

大工は道具の使い方を知っているだけではなく、さまざまな仕事の *ワークフロー* を持っています。

<img src="assets/carpenter-workflow-steps.png" alt="Craftsman workshop showing three workflow lanes: Building Furniture (Measure, Cut, Assemble, Finish), Fixing Damage (Assess, Remove, Repair, Match), and Quality Check (Inspect, Test Joints, Check Alignment)" width="800"/>

同様に、開発者にはさまざまなタスクのワークフローがあります。 GitHub Copilot CLI はこれらの各ワークフローを強化し、日常のコーディング タスクをより効率的かつ効果的に行えるようにします。

---

# 5つのワークフロー

<img src="assets/five-workflows.png" alt="Five glowing neon icons representing code review, testing, debugging, refactoring, and git integration workflows" width="800"/>

以下の各ワークフローは、それぞれ単独で読める構成です。今の課題に合うものだけ選んでも、順番に全部試しても構いません。

---

## 必要なワークフローから選ぶ

この章では、開発でよく使う 5 つのワークフローを扱います。**ただし、最初から全部読む必要はありません。** 下の各セクションは折りたたみ式で独立しているので、今のプロジェクトに合うものから選んで読めます。残りは後から戻って確認できます。

<img src="assets/five-workflows-swimlane.png" alt="Five Development Workflows: Code Review, Refactoring, Debugging, Test Generation, and Git Integration shown as horizontal swimlanes" width="800"/>

|やりたいこと|移動先|
|---|---|
|マージ前にコードを確認する|[ワークフロー 1: コードレビュー](#workflow-1-code-review)|
|乱雑なコードまたはレガシーコードをクリーンアップする|[ワークフロー 2: リファクタリング](#workflow-2-refactoring)|
|バグを追跡して修正する|[ワークフロー 3: デバッグ](#workflow-3-debugging)|
|コードのテストを生成する|[ワークフロー 4: テストの生成](#workflow-4-test-generation)|
|よりよい commit や PR を作成する|[ワークフロー 5: Git 連携](#workflow-5-git-integration)|
|実装前にリサーチする|[クイックヒント: Plan やコードを書く前に調べる](#quick-tip-research-before-you-plan-or-code)|
|バグ修正の流れを最初から最後まで見る|[すべてをまとめる: バグ修正ワークフロー](#putting-it-all-together-bug-fix-workflow)|

**気になるワークフローを開いて**、GitHub Copilot CLI がその作業をどう支援できるか確認してみてください。

---

<a id="workflow-1-code-review"></a>
<details>
<summary><strong>ワークフロー 1: コードレビュー</strong> - ファイルを確認し、/review agent を使い、重要度別のチェックリストを作る</summary>

<img src="assets/code-review-swimlane-single.png" alt="Code review workflow: review, identify issues, prioritize, generate checklist." width="800"/>

### 基本的なレビュー

この例では、`@` シンボルを使用してファイルを参照し、Copilot CLI がレビューのためにその内容に直接アクセスできるようにします。

```bash
copilot

> Review @samples/book-app-project/book_app.py for code quality
```

---

<details>
<summary>🎬 実際に見てみましょう!</summary>

![コードレビューデモ](assets/code-review-demo.gif)

*デモ出力は異なります。実際のモデル、ツール、および応答は、ここに示されているものとは異なります。*

</details>

---

### 入力検証のレビュー

プロンプトに確認してほしい観点を書いておくと、Copilot CLI に特定のテーマだけを重点的にレビューしてもらえます。ここでは入力検証に絞っています。

```text
copilot

> Review @samples/book-app-project/utils.py for input validation issues. Check for: missing validation, error handling gaps, and edge cases
```


### プロジェクト全体のレビュー

`@` でディレクトリ全体を参照すると、Copilot CLI はプロジェクト内のすべてのファイルを一度にスキャンできます。

```bash
copilot

> @samples/book-app-project/ Review this entire project. Create a markdown checklist of issues found, categorized by severity
```

### Interactive なコードレビュー

複数ターンの会話を使えば、最初のレビュー結果を踏まえてそのまま深掘りできます。最初からやり直さずに、続けて質問していきましょう。

```bash
copilot

> @samples/book-app-project/book_app.py Review this file for:
> - Input validation
> - Error handling
> - Code style and best practices

# Copilot CLI provides detailed review

> The user input handling - are there any edge cases I'm missing?

# Copilot CLI shows potential issues with empty strings, special characters

> Create a checklist of all issues found, prioritized by severity

# Copilot CLI generates prioritized action items
```

### レビューチェックリストテンプレート

Copilot CLI に出力形式まで指定すると、たとえば issue にそのまま貼れる重要度別の markdown チェックリストとして整理してもらえます。

```bash
copilot

> Review @samples/book-app-project/ and create a markdown checklist of issues found, categorized by:
> - Critical (data loss risks, crashes)
> - High (bugs, incorrect behavior)
> - Medium (performance, maintainability)
> - Low (style, minor improvements)
```

### Git の変更を理解する (/review にとって重要)

`/review` コマンドを使用する前に、git の 2 種類の変更について理解しておく必要があります。

|変更の種類|意味|確認方法|
|-------------|---------------|------------|
|**Staged changes**|`git add` で次の commit に含めるよう登録した変更|`git diff --staged`|
|**Unstaged changes**|変更したがまだ追加していない変更|`git diff`|

```bash
# Quick reference
git status           # Shows both staged and unstaged
git add file.py      # Stage a file for commit
git diff             # Shows unstaged changes
git diff --staged    # Shows staged changes
```

### /review コマンドの使用

`/review` コマンドは、組み込みの **code-review agent** を呼び出します。この agent は staged / unstaged changes を、ノイズの少ない形で確認できるよう最適化されています。自由文の prompt を書く代わりに、slash command で専用 agent を起動します。

```bash
copilot

> /review
# Invokes the code-review agent on staged/unstaged changes
# Provides focused, actionable feedback

> /review Check for security issues in authentication
# Run review with specific focus area
```

> 💡 **ヒント**: コードレビュー エージェントは、保留中の変更がある場合に最も効果的に機能します。 `git add` を使用してファイルをステージングすると、より焦点を絞ったレビューが可能になります。

</details>

---

<a id="workflow-2-refactoring"></a>
<details>
<summary><strong>ワークフロー 2: リファクタリング</strong> - コード構造を整理し、責務を分離し、エラー処理を改善する</summary>

<img src="assets/refactoring-swimlane-single.png" alt="Refactoring workflow: assess code, plan changes, implement, verify behavior." width="800"/>

### 単純なリファクタリング

> **最初にこれを試してください:** `@samples/book-app-project/book_app.py The command handling uses if/elif chains. Refactor it to use a dictionary dispatch pattern.`

まずは簡単な改善から始めましょう。書籍アプリで試してみてください。各プロンプトは、特定のリファクタリング命令と組み合わせた `@` ファイル参照を使用するため、Copilot CLI は何を変更すべきかを正確に認識できます。

```bash
copilot

> @samples/book-app-project/book_app.py The command handling uses if/elif chains. Refactor it to use a dictionary dispatch pattern.

> @samples/book-app-project/utils.py Add type hints to all functions

> @samples/book-app-project/book_app.py Extract the book display logic into utils.py for better separation of concerns
```

> 💡 **リファクタリングは初めてですか?** 複雑な変換に取り組む前に、型ヒントの追加や変数名の改善などの単純なリクエストから始めてください。

---

<details>
<summary>🎬 実際に見てみましょう!</summary>

![リファクタリング デモ](assets/refactor-demo.gif)

*デモ出力は異なります。実際のモデル、ツール、および応答は、ここに示されているものとは異なります。*

</details>

---

### 責務を分離する

1 つの prompt で `@` を使って複数ファイルを参照すると、Copilot CLI はリファクタリングの一部としてファイル間でコードを移動しやすくなります。

```bash
copilot

> @samples/book-app-project/utils.py @samples/book-app-project/book_app.py
> The utils.py file has print statements mixed with logic. Refactor to separate display functions from data processing.
```

### エラー処理の改善

2 つの関連ファイルを一緒に渡し、共通の課題を説明すると、Copilot CLI が両方にまたがる一貫した修正案を出しやすくなります。

```bash
copilot

> @samples/book-app-project/utils.py @samples/book-app-project/books.py
> These files have inconsistent error handling. Suggest a unified approach using custom exceptions.
```

### ドキュメントの追加

詳細な箇条書きリストを使用して、各 docstring に何を含める必要があるかを正確に指定します。

```bash
copilot

> @samples/book-app-project/books.py Add comprehensive docstrings to all methods:
> - Include parameter types and descriptions
> - Document return values
> - Note any exceptions raised
> - Add usage examples
```

### テストによる安全なリファクタリング

複数ターンの会話で関連する依頼を続けて行います。先にテストを生成し、そのテストを安全網として使いながらリファクタリングします。

```bash
copilot

> @samples/book-app-project/books.py Before refactoring, generate tests for current behavior

# Get tests first

> Now refactor the BookCollection class to use a context manager for file operations

# Refactor with confidence - tests verify behavior is preserved
```

</details>

---

<a id="workflow-3-debugging"></a>
<details>
<summary><strong>ワークフロー 3: デバッグ</strong> - バグの原因特定、セキュリティ確認、複数ファイルにまたがる問題の追跡</summary>

<img src="assets/debugging-swimlane-single.png" alt="Debugging workflow: understand error, locate root cause, fix, test." width="800"/>

### 簡単なデバッグ

> **最初にこれを試してください:** `@samples/book-app-buggy/books_buggy.py Users report that searching for "The Hobbit" returns no results even though it's in the data. Debug why.`

まずは「何がおかしいのか」を説明するところから始めます。以下は、バグ入りの book app で試せる代表的なデバッグパターンです。`@` でファイルを渡しつつ症状を具体的に書くことで、Copilot CLI が原因を特定しやすくなります。

```bash
copilot

# Pattern: "Expected X but got Y"
> @samples/book-app-buggy/books_buggy.py Users report that searching for "The Hobbit" returns no results even though it's in the data. Debug why.

# Pattern: "Unexpected behavior"
> @samples/book-app-buggy/book_app_buggy.py When I remove a book that doesn't exist, the app says it was removed. Help me find why.

# Pattern: "Wrong results"
> @samples/book-app-buggy/books_buggy.py When I mark one book as read, ALL books get marked. What's the bug?
```

> 💡 **デバッグのヒント**: *症状*（実際に起きていること）と *期待*（本来起きるべきこと）を伝えましょう。残りの切り分けは Copilot CLI が手伝ってくれます。

---

<details>
<summary>🎬 実際に見てみましょう!</summary>

![バグ修正デモ](assets/fix-bug-demo.gif)

*デモ出力は異なります。実際のモデル、ツール、および応答は、ここに示されているものとは異なります。*

</details>

---

### 「バグ探偵」: AI が関連するバグまで見つける

ここで context を活かしたデバッグの強みが出ます。バグ入りの書籍 app でこのシナリオを試してみてください。ファイル全体を `@` で渡し、ユーザー報告の症状だけを書くと、Copilot CLI が根本原因をたどり、近くにある別の不具合にも気づくことがあります。

```bash
copilot

> @samples/book-app-buggy/books_buggy.py
>
> Users report: "Finding books by author name doesn't work for partial names"
> Debug why this happens
```

**Copilot CLI の機能**:
```
Root Cause: Line 80 uses exact match (==) instead of partial match (in).

Line 80: return [b for b in self.books if b.author == author]

The find_by_author function requires an exact match. Searching for "Tolkien"
won't find books by "J.R.R. Tolkien".

Fix: Change to case-insensitive partial match:
return [b for b in self.books if author.lower() in b.author.lower()]
```

**これが重要な理由**: Copilot CLI はファイル全体を読み取り、バグ レポートの context を理解し、明確な説明とともに特定の修正を提供します。

> 💡 **ボーナス**: Copilot CLI はファイル全体を分析するため、ユーザーが尋ねなかった *その他* の問題を発見することがよくあります。たとえば、著者検索を修正しているときに、Copilot CLI は `find_book_by_title` の大文字と小文字の区別のバグにも気づくかもしれません。

### 実務で役立つセキュリティ補足

自分のコードをデバッグすることはもちろん大切ですが、本番環境で起こりうるセキュリティ上の問題を理解することも重要です。次の例では、見慣れないファイルを Copilot CLI に渡し、脆弱性の観点で監査してもらいます。

```bash
copilot

> @samples/buggy-code/python/user_service.py Find all security vulnerabilities in this Python user service
```

このファイルは、運用アプリで遭遇する実際のセキュリティ パターンを示しています。

> 💡 **遭遇する一般的なセキュリティ用語:**
> - **SQL Injection**: ユーザー入力をそのままデータベース query に埋め込むことで、攻撃者に意図しない command を実行される問題
> - **Parameterized queries**: プレースホルダ（`?`）を使ってユーザーデータと SQL command を分離する安全な方法
> - **Race condition**: 2 つの処理が同時に走ることで、互いに干渉して不整合が起きる問題
> - **XSS (Cross-Site Scripting)**: 攻撃者が Web ページに悪意のある script を埋め込む問題

---

### エラーを理解する

スタックトレースを `@` で指定したファイルと一緒に貼ると、Copilot CLI がエラーとソースコードを結び付けて説明しやすくなります。

```bash
copilot

> I'm getting this error:
> AttributeError: 'NoneType' object has no attribute 'title'
>     at show_books (book_app.py:19)
>
> @samples/book-app-project/book_app.py Explain why and how to fix it
```

### テストケースを使用したデバッグ

Copilot CLI が再現手順を具体的にイメージできるよう、入力内容と実際に起きた結果をセットで伝えます。

```bash
copilot

> @samples/book-app-buggy/books_buggy.py The remove_book function has a bug. When I try to remove "Dune",
> it also removes "Dune Messiah". Debug this: explain the root cause and provide a fix.
```

### コードを通じて問題を追跡する

複数ファイルを参照し、Copilot CLI にデータの流れを追わせることで、どこで問題が発生しているかを見つけやすくなります。

```bash
copilot

> Users report that the book list numbering starts at 0 instead of 1.
> @samples/book-app-buggy/book_app_buggy.py @samples/book-app-buggy/books_buggy.py
> Trace through the list display flow and identify where the issue occurs
```

### データの問題を理解する

データ ファイルをそれを読み取るコードと一緒に含めると、Copilot CLI がエラー処理の改善を提案するときに全体像を理解できるようになります。

```bash
copilot

> @samples/book-app-project/data.json @samples/book-app-project/books.py
> Sometimes the JSON file gets corrupted and the app crashes. How should we handle this gracefully?
```

</details>

---

<a id="workflow-4-test-generation"></a>
<details>
<summary><strong>ワークフロー 4: テスト生成</strong> - 包括的なテストとエッジケースを自動的に生成します。</summary>

<img src="assets/test-gen-swimlane-single.png" alt="Test Generation workflow: analyze function, generate tests, include edge cases, run." width="800"/>

> **最初にこれを試してください:** `@samples/book-app-project/books.py Generate pytest tests for all functions including edge cases`

### 「テスト爆発」: 2 本のテストが 15 本以上になる

テストを手動で作成する場合、開発者は通常、2 ～ 3 つの基本テストを作成します。
- 有効な入力をテストする
- 無効な入力をテストする
- エッジケースをテストする

Copilot CLI に包括的なテストの生成を依頼すると何が起こるか見てみましょう。このプロンプトは、`@` ファイル参照を含む構造化された箇条書きリストを使用して、Copilot CLI を徹底的なテスト カバレッジに導きます。

```bash
copilot

> @samples/book-app-project/books.py Generate comprehensive pytest tests. Include tests for:
> - Adding books
> - Removing books
> - Finding by title
> - Finding by author
> - Marking as read
> - Edge cases with empty data
```

---

<details>
<summary>🎬 実際に見てみましょう!</summary>

![テスト生成デモ](assets/test-gen-demo.gif)

*デモ出力は異なります。実際のモデル、ツール、および応答は、ここに示されているものとは異なります。*

</details>

---

**得られるもの**: 以下を含む 15 以上の包括的なテスト:

```python
class TestBookCollection:
    # Happy path
    def test_add_book_creates_new_book(self):
        ...
    def test_list_books_returns_all_books(self):
        ...

    # Find operations
    def test_find_book_by_title_case_insensitive(self):
        ...
    def test_find_book_by_title_returns_none_when_not_found(self):
        ...
    def test_find_by_author_partial_match(self):
        ...
    def test_find_by_author_case_insensitive(self):
        ...

    # Edge cases
    def test_add_book_with_empty_title(self):
        ...
    def test_remove_nonexistent_book(self):
        ...
    def test_mark_as_read_nonexistent_book(self):
        ...

    # Data persistence
    def test_save_books_persists_to_json(self):
        ...
    def test_load_books_handles_missing_file(self):
        ...
    def test_load_books_handles_corrupted_json(self):
        ...

    # Special characters
    def test_add_book_with_unicode_characters(self):
        ...
    def test_find_by_author_with_special_characters(self):
        ...
```

**結果**: 考えて作成するには 1 時間かかるようなエッジケースのテストを 30 秒で取得できます。

---

### 単体テスト

単一の関数をターゲットにし、テストする入力カテゴリを列挙すると、Copilot CLI は焦点を絞った徹底的な単体テストを生成します。

```bash
copilot

> @samples/book-app-project/utils.py Generate comprehensive pytest tests for get_book_details covering:
> - Valid input
> - Empty strings
> - Invalid year formats
> - Very long titles
> - Special characters in author names
```

### テストの実行

ツールチェーンについて Copilot CLI に簡単な英語で質問してください。適切なシェル コマンドを生成できます。

```bash
copilot

> How do I run the tests? Show me the pytest command.

# Copilot CLI responds:
# cd samples/book-app-project && python -m pytest tests/
# Or for verbose output: python -m pytest tests/ -v
# To see print statements: python -m pytest tests/ -s
```

### 特定のシナリオのテスト

Copilot CLI が幸せな道を超えられるように、カバーしたい高度なシナリオや難しいシナリオをリストしてください。

```bash
copilot

> @samples/book-app-project/books.py Generate tests for these scenarios:
> - Adding duplicate books (same title and author)
> - Removing a book by partial title match
> - Finding books when collection is empty
> - File permission errors during save
> - Concurrent access to the book collection
```

### 既存のファイルにテストを追加

Copilot CLI が既存のケースを補完する新しいケースを生成できるように、単一関数の *追加* テストを要求します。

```bash
copilot

> @samples/book-app-project/books.py
> Generate additional tests for the find_by_author function with edge cases:
> - Author name with hyphens (e.g., "Jean-Paul Sartre")
> - Author with multiple first names
> - Empty string as author
> - Author name with accented characters
```

</details>

---

<a id="workflow-5-git-integration"></a>
<details>
<summary><strong>ワークフロー 5: Git 連携</strong> - commit message、PR description、/pr、/delegate、/diff</summary>

<img src="assets/git-integration-swimlane-single.png" alt="Git Integration workflow: stage changes, generate message, commit, create PR." width="800"/>

> 💡 **このワークフローは、基本的な git 操作**（staging、commit、branch）を知っている前提です。git にまだ慣れていない場合は、先に他の 4 つのワークフローを試してください。

### コミットメッセージの生成

> **最初にこれを試してください:** `copilot -p "Generate a conventional commit message for: $(git diff --staged)"` — いくつか変更を staging してから実行し、Copilot CLI が commit message をどう書くか見てみましょう。

この例では、`-p` の inline prompt と shell command substitution を組み合わせて、`git diff` の出力を Copilot CLI に直接渡しています。`$(...)` は括弧内の command を実行し、その結果を外側の command に埋め込む構文です。

```bash

# See what changed
git diff --staged

# Generate commit message using [Conventional Commit](../GLOSSARY.md#conventional-commit) format
# (structured messages like "feat(books): add search" or "fix(data): handle empty input")
copilot -p "Generate a conventional commit message for: $(git diff --staged)"

# Output: "feat(books): add partial author name search
#
# - Update find_by_author to support partial matches
# - Add case-insensitive comparison
# - Improve user experience when searching authors"
```

---

<details>
<summary>🎬 実際に見てみましょう!</summary>

![Git 統合デモ](assets/git-integration-demo.gif)

*デモ出力は異なります。実際のモデル、ツール、および応答は、ここに示されているものとは異なります。*

</details>

---

### 変更の説明

`git show` の出力を `-p` prompt に渡すと、直前の commit が何を変えたかを自然な言葉で要約してもらえます。

```bash
# What did this commit change?
copilot -p "Explain what this commit does: $(git show HEAD --stat)"
```

### PR 説明

`git log` の出力にテンプレート付きの prompt を組み合わせると、pull request の説明文をまとめて生成できます。

```bash
# Generate PR description from branch changes
copilot -p "Generate a pull request description for these changes:
$(git log main..HEAD --oneline)

Include:
- Summary of changes
- Why these changes were made
- Testing done
- Breaking changes? (yes/no)"
```

### Interactive モードで現在のブランチに対して /pr を使う

Copilot CLI の Interactive モードで branch を操作しているなら、`/pr` で pull request を扱えます。PR の表示、新規作成、既存 PR の修正、branch 状態に応じた自動判断まで任せられます。

```bash
copilot

> /pr [view|create|fix|auto]
```

### push 前の最終確認

branch 全体の変更を push 前にざっと確認したいときは、`git diff main..HEAD` を `-p` prompt に渡すのが便利です。

```bash
# Last check before pushing
copilot -p "Review these changes for issues before I push:
$(git diff main..HEAD)"
```

### /delegate でバックグラウンド作業を任せる

`/delegate` コマンドは、作業を GitHub Copilot クラウド エージェントに渡します。 `/delegate` スラッシュ コマンド (または `&` ショートカット) を使用して、明確に定義されたタスクをバックグラウンド エージェントにオフロードします。

```bash
copilot

> /delegate Add input validation to the login form

# Or use the & prefix shortcut:
> & Fix the typo in the README header

# Copilot CLI:
# 1. Commits your changes to a new branch
# 2. Opens a draft pull request
# 3. Works in the background on GitHub
# 4. Requests your review when done
```

これは、要件がはっきりしていて、自分は別の作業に集中していたいときに向いています。

### /diff でセッション中の変更を確認する

`/diff` は、現在の session で行われた変更を一覧で確認する command です。commit 前に、Copilot CLI がどこをどう変えたかを視覚的に見直せます。

```bash
copilot

# After making some changes...
> /diff

# Shows a visual diff of all files modified in this session
# Great for reviewing before committing
```

</details>

---

## クイックヒント: Plan やコードを書く前に調べる

ライブラリの比較、best practice の確認、知らない分野の把握が必要なときは、コードを書き始める前に `/research` で深掘りすると判断しやすくなります。

```bash
copilot

> /research What are the best Python libraries for validating user input in CLI apps?
```

Copilot は GitHub repository や Web 上の情報を調べ、参照付きの要約を返します。新機能に着手する前に、根拠を持って方針を決めたいときに便利です。結果は `/share` で共有できます。

> 💡 **ヒント**: `/research` は `/plan` の前に使うのが効果的です。まず調べて、次に実装計画を立てましょう。

---

## すべてをまとめる: バグ修正ワークフロー

報告されたバグを修正するための完全なワークフローは次のとおりです。

```bash

# 1. Understand the bug report
copilot

> Users report: 'Finding books by author name doesn't work for partial names'
> @samples/book-app-project/books.py Analyze and identify the likely cause

# 2. Debug the issue and fix (continuing in same session)
> Based on the analysis, show me the find_by_author function and explain the issue

> Fix the find_by_author function to handle partial name matches

# 3. Generate tests for the fix
> @samples/book-app-project/books.py Generate pytest tests specifically for:
> - Full author name match
> - Partial author name match
> - Case-insensitive matching
> - Author name not found

# Exit the interactive session

> /exit

# 4. Run git add

# Stage the changes so git diff --staged has something to work with
git add .

# 5. Generate commit message
copilot -p "Generate commit message for: $(git diff --staged)"

# Example Output: "fix(books): support partial author name search"

# 6. Commit changes (optional)

git commit -m "<paste generated message>"
```

### バグ修正ワークフローの概要

|ステップ|作業|Copilot command|
|------|--------|-----------------|
| 1 |バグを理解する|`> [describe bug] @relevant-file.py Analyze the likely cause`|
| 2 |分析と修正|`> Show me the function and fix the issue`|
| 3 |テストを生成する|`> Generate tests for [specific scenarios]`|
| 4 |ステージの変更|`git add .`|
| 5 |コミットメッセージを生成する|`copilot -p "Generate commit message for: $(git diff --staged)"`|
| 6 |変更をコミットする|`git commit -m "<paste generated message>"`|

---

# Practice

<img src="../assets/practice.png" alt="Warm desk setup with monitor showing code, lamp, coffee cup, and headphones ready for hands-on practice" width="800"/>

次は、ここまで紹介したワークフローを自分で試す番です。

---

## ▶️ 自分で試してみる

デモが完了したら、次のバリエーションを試してください。

1. **バグ発見チャレンジ**: Copilot CLI に、`samples/book-app-buggy/books_buggy.py` の `mark_as_read` 関数をデバッグするよう依頼します。この関数が 1 冊だけではなくすべての本を既読としてマークする理由は説明されましたか?

2. **テスト チャレンジ**: book app の `add_book` 関数のテストを生成します。自分では思いつかなかった edge case がいくつ含まれているか数えてみてください。

3. **コミット メッセージ チャレンジ**: ブック アプリ ファイルに小さな変更を加え、ステージング (`git add .`) してから、次を実行します。
   ```bash
   copilot -p "Generate a conventional commit message for: $(git diff --staged)"
   ```
そのメッセージは、あなたが急いで書いたものよりも優れていますか?

**セルフチェック**: 「バグを見つけて」よりも「このバグをデバッグして」の方が強い理由を説明できれば、開発ワークフローの考え方をつかめています（context が重要です）。

---

## 📝 課題

### 主な課題: リファクタリングして、テストして、仕上げる

実践例では、`find_book_by_title` とコード レビューに焦点を当てました。次に、`book-app-project` のさまざまな関数で同じワークフロー スキルを練習します。

1. **レビュー**: `books.py` の `remove_book()` について、edge case や潜在的な問題がないか Copilot CLI に確認してもらいます。
`@samples/book-app-project/books.py Review the remove_book() function. What happens if the title partially matches another book (e.g., "Dune" vs "Dune Messiah")? Are there any edge cases not handled?`
2. **リファクタリング**: title の大文字小文字を区別しない一致や、本が見つからない場合の分かりやすいフィードバックなどを扱えるように、Copilot CLI に `remove_book()` の改善を依頼します。
3. **テスト**: 改善された `remove_book()` 関数専用の pytest テストを生成し、以下をカバーします。
   - 存在するブックを削除する
   - 大文字と小文字を区別しないタイトル マッチング
   - 存在しない本は適切なフィードバックを返します
   - 空のコレクションからの削除
4. **確認**: 変更をステージングし、`/review` を実行して残りの問題がないか確認します。
5. **コミット**: 従来のコミット メッセージを生成します。
`copilot -p "Generate a conventional commit message for: $(git diff --staged)"`

<details>
<summary>💡 ヒント (クリックして展開)</summary>

**各ステップのプロンプトの例:**

```bash
copilot

# Step 1: Review
> @samples/book-app-project/books.py Review the remove_book() function. What edge cases are not handled?

# Step 2: Refactor
> Improve remove_book() to use case-insensitive matching and return a clear message when the book isn't found. Show me the before and after code.

# Step 3: Test
> Generate pytest tests for the improved remove_book() function, including:
> - Removing a book that exists
> - Case-insensitive matching ("dune" should remove "Dune")
> - Book not found returns appropriate response
> - Removing from an empty collection

# Step 4: Review
> /review

# Step 5: Commit
> Generate a conventional commit message for this refactor
```

**ヒント:** `remove_book()` を改善した後、Copilot CLI に「同じ改善によって恩恵を受ける可能性のある他の関数がこのファイルにありますか?」と尋ねてみてください。 `find_book_by_title()` または `find_by_author()` に対する同様の変更が提案される場合があります。

</details>

### ボーナス チャレンジ: Copilot CLI を使用してアプリケーションを作成する

> 💡 **注**: この GitHub Skills の演習では、Python ではなく **Node.js** を使います。ただし、ここで練習する GitHub Copilot CLI の使い方（issue 作成、コード生成、ターミナルでの共同作業）は、どの言語でも応用できます。

この演習では、GitHub Copilot CLI を使って issue を作成し、コードを生成し、Node.js 製の電卓 app をターミナルから共同で作っていく流れを体験できます。CLI のインストール、template や agent の利用、反復的な command-line 開発まで一通り試せます。

##### <img src="../assets/github-skills-logo.png" width="28" align="center" /> [スキル演習「Copilot CLI を使用してアプリケーションを作成する」を開始します](https://github.com/skills/create-applications-with-the-copilot-cli)

---

<details>
<summary>🔧 <strong>よくある間違いとトラブルシューティング</strong> (クリックして展開)</summary>

### よくある間違い

|間違い|起きること|対処法|
|---------|--------------|-----|
|「このコードを見て」のように曖昧な prompt を使う|具体的な問題を拾いにくい一般論のフィードバックになる|「SQL Injection、XSS、認証まわりを確認して」のように観点を指定する|
|コードレビューで `/review` を使わない|専用の code-review agent の利点を活かせない|高い signal-to-noise で確認できる `/review` を使う|
|context なしで「バグを見つけて」と頼む|どの不具合を調べるべきか絞れない|「Y したときに X が起きる」と症状を書く|
|framework を指定せずにテスト生成を頼む|期待と違う syntax や assertion library になることがある|「Jest で」「pytest で」のように framework を明示する|

### トラブルシューティング

**レビューは不完全なようです** - 何を探すべきかをより具体的にしてください:

```bash
copilot

# Instead of:
> Review @samples/book-app-project/book_app.py

# Try:
> Review @samples/book-app-project/book_app.py for input validation, error handling, and edge cases
```

**テストが私のフレームワークと一致しません** - フレームワークを指定します:

```bash
copilot

> @samples/book-app-project/books.py Generate tests using pytest (not unittest)
```

**リファクタリングにより動作が変更される** - Copilot CLI に動作を保持するように依頼します。

```bash
copilot

> @samples/book-app-project/book_app.py Refactor command handling to use dictionary dispatch. IMPORTANT: Maintain identical external behavior - no breaking changes
```

</details>

---

# まとめ

## 🔑 重要なポイント

<img src="assets/specialized-workflows.png" alt="Specialized Workflows for Every Task: Code Review, Refactoring, Debugging, Testing, and Git Integration" width="800"/>

1. **コードレビュー** は、観点を具体的に指定するほど実用的になる
2. **リファクタリング** は、先にテストを用意すると安全に進めやすい
3. **デバッグ** は、エラー内容とコードを Copilot CLI に一緒に見せると精度が上がる
4. **テスト生成** では、edge case やエラー系の条件まで含めるのが重要
5. **Git 連携** を使うと、commit message や PR description の作成を自動化できる

> 📋 **クイック リファレンス**: コマンドとショートカットの完全なリストについては、[GitHub Copilot CLI コマンド リファレンス](https://docs.github.com/en/copilot/reference/cli-command-reference) を参照してください。

---

## ✅ チェックポイント: 基本事項をマスターしました

**おめでとうございます!** これで、GitHub Copilot CLI を実務で活用するための基本スキルがそろいました。

|スキル|章|今すぐできる...|
|-------|---------|----------------|
|基本コマンド|Chapter 01|interactive mode、plan mode、programmatic mode（`-p`）、slash command を使える|
|コンテキスト|Chapter 02|`@` でファイル参照し、session を管理し、context window を理解できる|
|ワークフロー|Chapter 03|コードレビュー、リファクタリング、デバッグ、テスト生成、git 連携ができる|

Chapter 04〜06 では、さらに便利で応用範囲の広い追加機能を学びます。

---

## 🛠️ 個人的なワークフローを構築する

GitHub Copilot CLI の使い方に唯一の正解はありません。自分なりの使い方を作っていくときのヒントをいくつか紹介します。

> 📚 **公式ドキュメント**: GitHub からの推奨ワークフローとヒントについては、[Copilot CLI ベスト プラクティス](https://docs.github.com/copilot/how-tos/copilot-cli/cli-best-practices) を参照してください。

- **少しでも複雑なら `/plan` から始める。** 実行前に計画を整えるほど、結果も安定しやすくなります。
- **うまくいった prompt は保存する。** Copilot CLI が外したときは、何が足りなかったかもメモしておくと、だんだん自分専用の playbook になっていきます。
- **自由に実験してください。** 開発者の中には、長く詳細なプロンプトを好む人もいます。フォローアップ付きの短いプロンプトを好む人もいます。さまざまなアプローチを試して、何が自然に感じられるかに注目してください。

> 💡 **この先の章で扱うこと**: Chapter 04 と Chapter 05 では、ベストプラクティスを custom instructions や skills として整理し、Copilot CLI に自動で読み込ませる方法を学びます。

---

## ➡️ 次に学ぶこと

残りの章では、Copilot CLI の機能を拡張する追加機能について説明します。

|Chapter|扱う内容|役立つ場面|
|---------|----------------|---------------------|
|Ch 04: Agents|専門特化した AI persona を作る|frontend や security など、分野別の視点が欲しいとき|
|Ch 05: Skills|タスク用の指示を自動読み込みする|同じ prompt を何度も繰り返すとき|
|Ch 06: MCP|外部サービスと接続する|GitHub や database などの最新データを使いたいとき|

**おすすめ**: まずは基本のワークフローを 1 週間ほど試し、必要性を感じたタイミングで Chapter 04〜06 に戻ると理解しやすいです。

---

## 追加トピックへ進む

**[第 04 章: Agents and Custom Instructions](../04-agents-custom-instructions/README.md)** では、次のことを学びます。

- 組み込み agent（`/plan`、`/review`）の使い方
- `.agent.md` ファイルを使った専門 agent（frontend expert、security auditor など）の作り方
- マルチ agent の連携パターン
- プロジェクト標準を表す custom instruction file の使い方

---

**[← 第 02 章に戻る](../02-context-conversations/README.md)** | **[第 04 章へ続く→](../04-agents-custom-instructions/README.md)**
