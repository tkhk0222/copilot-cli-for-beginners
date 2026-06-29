<!--
---
id: CopilotCLI-04
title: !translate 専門特化した AI Assistants を作成する
description: !translate 組み込み agent を使い、custom agent を作成し、専門的なタスク向けに GitHub Copilot CLI を導く custom instructions を書く方法を学びます。
audience: 開発者 / 学生 / ターミナルユーザー
slug: create-specialized-ai-assistants
weight: 5
---
-->

![Chapter 04: Agents and Custom Instructions](assets/chapter-header.png)

> **もし 1 つのツールの中で、Python code reviewer、testing expert、security reviewer を雇えたらどうでしょうか？**

Chapter 03 では、code review、refactoring、debugging、test generation、git integration という基本ワークフローを身につけました。これらによって、GitHub Copilot CLI を使った作業効率は大きく上がります。ここからさらに一歩進めていきましょう。

これまでは、Copilot CLI を汎用 assistant として使ってきました。agent を使うと、type hints や PEP 8 を重視する code reviewer、pytest の test case を書く testing helper のように、あらかじめ基準を持った特定の役割を与えられます。同じ prompt でも、対象に特化した instructions を持つ agent が処理すると、結果がはっきり良くなることを体験できます。

## 🎯 学習目標

この章を終えるころには、次のことができるようになります。

- 組み込み agent の Plan (`/plan`) と Code-review (`/review`) を使い、自動 agent（Explore、Task）を理解する
- agent file（`.agent.md`）を使って専門的な agent を作成する
- 特定ドメイン向けのタスクに agent を使う
- `/agent` と `--agent` を使って agent を切り替える
- project 固有の基準を表す custom instruction file を書く

> ⏱️ **想定時間**: 約 55 分（読む時間 20 分 + hands-on 35 分）

---

## 🧩 現実世界のたとえ: 専門家を雇う

家のことで困りごとがあるとき、何でも屋 1 人に頼むことはあまりありません。ふつうは、専門家に依頼します。

| 問題 | 専門家 | 理由 |
|---------|------------|-----|
| 水漏れした配管 | 配管工 | 配管の基準を理解し、専用の道具を持っている |
| 配線のやり直し | 電気工事士 | 安全要件を理解し、基準に沿って作業できる |
| 屋根の交換 | 屋根職人 | 素材や地域の気候条件を理解している |

agent も同じです。汎用的な AI を使う代わりに、特定の作業に集中し、正しい手順を理解している agent を使います。instructions を一度設定すれば、その専門性を必要とするたびに再利用できます。たとえば、code review、testing、security、documentation です。

<img src="assets/hiring-specialists-analogy.png" alt="専門家を雇うたとえ - 家の修理で専門職を呼ぶように、AI agent も code review、testing、security、documentation など特定のタスクに特化している" width="800" />

---

# Agents を使う

まずは、組み込み agent と custom agent をすぐに使ってみましょう。

---

## *Agents は初めてですか？* ここから始めましょう

まだ agent を使ったことも作ったこともないなら、このコースを始めるために必要なことはここだけで十分です。

1. **まずは *built-in* agent を 1 つ試す**
   ```bash
   copilot
   > /plan book app の本の year に input validation を追加する
   ```
   これは Plan agent を呼び出し、実装手順を step-by-step で作成します。

2. **このコースの custom agent の例を見る**: agent の instructions はとてもシンプルに定義できます。まずは用意済みの [python-reviewer.agent.md](../.github/agents/python-reviewer.agent.md) を見て、基本パターンを確認してください。

3. **中核となる考え方を理解する**: agent は汎用担当者ではなく専門家に相談するイメージです。たとえば "frontend agent" なら、accessibility や component pattern を自動で重視します。すでに agent の instructions に書かれているので、毎回こちらから念押しする必要はありません。

## Built-in Agents

**Chapter 03 Development Workflow で、すでにいくつかの built-in agent を使っています。**
<br>`/plan` と `/review` は、実は built-in agent です。これで内部で何が起きていたのかがわかります。以下が一覧です。

| Agent | 呼び出し方法 | できること |
|-------|---------------|--------------|
| **Plan** | `/plan` または `Shift+Tab`（mode を切り替え） | coding 前に step-by-step の実装 plan を作る |
| **Code-review** | `/review` | staged / unstaged の変更を review し、具体的で実用的な feedback を返す |
| **Init** | `/init` | project の設定 file（instructions、agents）を生成する |
| **Explore** | *自動* | codebase の探索や分析を頼んだときに内部で使われる |
| **Task** | *自動* | test、build、lint、dependency install などの command を実行する |

<br>

**Built-in agents の動作例** - Plan、Code-review、Explore、Task の呼び出し例

```bash
copilot

# Plan agent を呼び出して実装 plan を作成
> /plan book app の本の year に input validation を追加する

# Code-review agent で変更を review
> /review

# Explore agent と Task agent は必要に応じて自動で呼び出される
> test suite を実行して        # Task agent を使用

> book data がどのように読み込まれているか調べて    # Explore agent を使用
```

Task Agent はどう使われるのでしょうか。これは裏側で動き、何が起きているかを管理・追跡し、見やすく整理された形で結果を返します。

| 結果 | 表示される内容 |
|---------|--------------|
| ✅ **成功** | 短い summary（例: "All 247 tests passed", "Build succeeded"） |
| ❌ **失敗** | stack trace、compiler error、詳細 log を含む完全な出力 |

> 📚 **公式ドキュメント**: [GitHub Copilot CLI Agents](https://docs.github.com/copilot/how-tos/use-copilot-agents/use-copilot-cli#use-custom-agents)

---

# Copilot CLI に Agent を追加する

自分専用の agent を定義して、workflow の一部として使えるようにできます。定義は一度だけ、使うのは何度でも、という流れです。

<img src="assets/using-agents.png" alt="それぞれ異なるツールを持ち、専門的な agent の能力を表している 4 体のカラフルな AI robot" width="800"/>

<a id="add-your-agents"></a>
## 🗂️ agent を追加する

agent file は `.agent.md` 拡張子を持つ markdown file です。構成は 2 つで、YAML frontmatter（metadata）と markdown instructions から成ります。

> 💡 **YAML frontmatter が初めての方へ**: file の先頭にある、小さな設定 block のことです。`---` で囲まれています。YAML は基本的に `key: value` の並びです。それ以降は普通の markdown です。

最小構成の agent は次のようになります。

```markdown
---
name: my-reviewer
description: bugs と security issues に重点を置いた code reviewer
---

# Code Reviewer

You are a code reviewer focused on finding bugs and security issues.

When reviewing code, always check for:
- SQL injection vulnerabilities
- Missing error handling
- Hardcoded secrets
```

> 💡 **必須と任意**: `description` field は必須です。`name`、`tools`、`model` などの field は任意です。

<a id="where-to-put-agent-files"></a>
## agent file を置く場所

| 場所 | 適用範囲 | 向いている用途 |
|----------|-------|----------|
| `.github/agents/` | project 固有 | team で共有し、project の慣習も含めたい agent |
| `~/.copilot/agents/` | global（すべての project） | どこでも使いたい個人用 agent |

**この project には、[.github/agents/](../.github/agents/) folder に sample agent file が含まれています。** それらをそのまま使ってもいいですし、自分向けに調整してもかまいません。

<details>
<summary>📂 このコースに含まれる sample agent を見る</summary>

| File | 説明 |
|------|-------------|
| `hello-world.agent.md` | 最小例 - まずはここから |
| `python-reviewer.agent.md` | Python code quality reviewer |
| `pytest-helper.agent.md` | Pytest testing specialist |

```bash
# あるいは個人用 agents folder にコピーする（どの project でも使える）
cp .github/agents/python-reviewer.agent.md ~/.copilot/agents/
```

community agent については [github/awesome-copilot](https://github.com/github/awesome-copilot) を参照してください。

</details>

## 🚀 custom agent を使う 2 つの方法

### Interactive mode

interactive mode の中で `/agent` を実行すると agent の一覧が表示されます。使いたい agent を選ぶと、その agent で作業を始められます。
選択した agent を使って conversation を続けます。

```bash
copilot
> /agent
```

別の agent に切り替えたり、default mode に戻したりしたい場合は、もう一度 `/agent` command を使います。

### Programmatic mode

session の開始時に、指定した agent をそのまま起動できます。

```bash
copilot --agent python-reviewer
> @samples/book-app-project/books.py を review して
```

> 💡 **agent の切り替え**: `/agent` や `--agent` を使えば、いつでも別の agent に切り替えられます。標準の Copilot CLI に戻したい場合は `/agent` を実行して **no agent** を選んでください。

> 💡 **agent mode は session 単位**: 選択した agent は現在の session にだけ適用されます。`/new`、`/clear`、または新しい terminal で新規 session を始めると、Copilot は default mode に戻ります。つまり agent の選択は自動では引き継がれません。毎 session をまっさらな状態から始めることで、作業を整理しやすくなります。

---

# Agents をもう少し深く理解する

<img src="assets/creating-custom-agents.png" alt="custom agent の作成を表す、部品とツールに囲まれた作業台の上で組み立てられている robot" width="800"/>

> 💡 **この section は任意です。** built-in agent（`/plan`、`/review`）だけでも、多くの workflow には十分対応できます。custom agent は、継続的に必要になる専門知識を作業全体で安定して適用したいときに作成してください。

以下の topic はそれぞれ独立しています。**興味のあるものから読めば大丈夫です。全部を一度に読む必要はありません。**

| こんなことを知りたい | ジャンプ先 |
|---|---|
| なぜ agent は generic prompt より優れているのかを見たい | [Specialist vs Generic](#specialist-vs-generic-see-the-difference) |
| 1 つの feature で複数の agent を組み合わせたい | [Working with Multiple Agents](#working-with-multiple-agents) |
| agent の整理、命名、共有方法を知りたい | [Organizing & Sharing Agents](#organizing--sharing-agents) |
| project に常時有効な context を設定したい | [Configuring Your Project for Copilot](#configuring-your-project-for-copilot) |
| YAML property や tools の指定方法を確認したい | [Agent File Reference](#agent-file-reference) |

見たい scenario を選んで展開してください。

---

<a id="specialist-vs-generic-see-the-difference"></a>
<details>
<summary><strong>Specialist vs Generic: 違いを見てみよう</strong> - なぜ agent は generic prompt より良い出力を返せるのか</summary>

## Specialist vs Generic: 違いを見てみよう

ここで、agent の価値がはっきり見えてきます。違いを比べてみましょう。

### agent なし（Generic Copilot）

```bash
copilot

> book app に year range で本を検索する function を追加して
```

**generic な出力**:
```python
def search_by_year_range(books, start_year, end_year):
    results = []
    for book in books:
        if book['year'] >= start_year and book['year'] <= end_year:
            results.append(book)
    return results
```

基本的には動きます。ですが、多くの点が足りていません。

---

### Python Reviewer Agent を使う場合

```bash
copilot

> /agent
# "python-reviewer" を選択

> book app に year range で本を検索する function を追加して
```

**specialist による出力**:
```python
from typing import List, Dict, Any

def search_by_year_range(
    books: List[Dict[str, Any]],
    start_year: int,
    end_year: int
) -> List[Dict[str, Any]]:
    """
    Search for books within a specified year range.

    Args:
        books: List of book dictionaries
        start_year: Starting year (inclusive)
        end_year: Ending year (inclusive)

    Returns:
        List of books published within the year range

    Raises:
        ValueError: If start_year is greater than end_year
        TypeError: If year values are not integers
    """
    if not isinstance(start_year, int) or not isinstance(end_year, int):
        raise TypeError("Year values must be integers")

    if start_year > end_year:
        raise ValueError(f"Start year ({start_year}) cannot be greater than end year ({end_year})")

    return [
        book for book in books
        if isinstance(book.get('year'), int)
        and start_year <= book['year'] <= end_year
    ]
```

**python-reviewer agent が自動的に含めてくれるもの**:
- ✅ すべての parameter と return value への type hints
- ✅ Args / Returns / Raises を含む充実した docstring
- ✅ 適切な error handling を伴う input validation
- ✅ performance を意識した list comprehension
- ✅ edge case への対応（year 値がない / 不正な場合）
- ✅ PEP 8 に沿った formatting
- ✅ defensive programming の考え方

**違いの本質**: prompt は同じでも、出力の質は大きく変わります。agent は、こちらが聞き忘れがちな専門的観点を最初から持ち込んでくれます。

</details>

---

<a id="working-with-multiple-agents"></a>
<details>
<summary><strong>Working with Multiple Agents</strong> - specialist を組み合わせ、session の途中で切り替え、tools として使う</summary>

## Working with Multiple Agents

本当の強みは、複数の specialist が 1 つの feature に協力するときに発揮されます。

### 例: シンプルな feature を作る

```bash
copilot

> book app に "year range で検索" feature を追加したい

# 設計には python-reviewer を使う
> /agent
# "python-reviewer" を選択

> @samples/book-app-project/books.py find_by_year_range method を設計して。最適なアプローチは？

# test 設計には pytest-helper に切り替える
> /agent
# "pytest-helper" を選択

> @samples/book-app-project/tests/test_books.py find_by_year_range method の test case を設計して。
> どんな edge case をカバーすべき？

# 両方の設計をまとめる
> method 実装と包括的な tests を含む implementation plan を作成して。
```

**重要なポイント**: あなたは specialist に指示を出す architect です。細部は specialist が担当し、全体の方向性はあなたが決めます。

<details>
<summary>🎬 実際の動きを見る</summary>

![Python Reviewer Demo](assets/python-reviewer-demo.gif)

*demo の出力は環境によって変わります。使用する model、tools、返答内容はここに示したものと異なる場合があります。*

</details>

### Agent as Tools

agent が設定されていると、Copilot は複雑なタスクの中でそれらを tool として呼び出すこともできます。たとえば full-stack feature を依頼すると、Copilot が適切な specialist agent に一部の作業を自動委譲することがあります。

</details>

---

<a id="organizing--sharing-agents"></a>
<details>
<summary><strong>Organizing & Sharing Agents</strong> - naming、file 配置、instruction files、team 共有</summary>

## Organizing & Sharing Agents

### agent の名前を付ける

agent file を作るとき、名前は重要です。`/agent` や `--agent` の後に入力する名前であり、team のメンバーにもそのまま表示されます。

| ✅ 良い名前 | ❌ 避けたい名前 |
|--------------|----------|
| `frontend` | `my-agent` |
| `backend-api` | `agent1` |
| `security-reviewer` | `helper` |
| `react-specialist` | `code` |
| `python-backend` | `assistant` |

**命名規則:**
- 小文字と hyphen を使う: `my-agent-name.agent.md`
- domain を含める: `frontend`、`backend`、`devops`、`security`
- 必要に応じて具体的にする: `frontend` だけでなく `react-typescript`

---

### team と共有する

agent file を `.github/agents/` に置けば version control の対象になります。repo に push すれば、team の全員が自動的に利用できます。ただし、Copilot が project から読み取る file は agent だけではありません。**instruction files** もサポートされており、こちらは誰かが `/agent` を実行しなくても、すべての session に自動適用されます。

イメージとしては、agent は必要なときに呼ぶ specialist、instruction files は常に有効な team ルールです。

### file を置く場所

2 つの主な配置場所はすでに見ました（上の [agent file を置く場所](#where-to-put-agent-files) を参照）。どちらを選ぶかは、次の判断基準を使ってください。

<img src="assets/agent-file-placement-decision-tree.png" alt="agent file の配置場所を決める decision tree: 試すだけなら current folder、team で使うなら .github/agents/、どこでも使うなら ~/.copilot/agents/" width="800"/>

**まずはシンプルに:** project folder に `*.agent.md` file を 1 つ作って試しましょう。使い心地に納得してから、正式な場所へ移せば十分です。

agent file 以外にも、Copilot は **project-level instruction files** を自動で読み込みます。`/agent` は不要です。`AGENTS.md`、`.instructions.md`、`/init` については、下の [Configuring Your Project for Copilot](#configuring-your-project-for-copilot) を参照してください。

</details>

---

<a id="configuring-your-project-for-copilot"></a>
<details>
<summary><strong>Configuring Your Project for Copilot</strong> - AGENTS.md、instruction files、/init による setup</summary>

## Configuring Your Project for Copilot

agent は必要なときに呼び出す specialist です。これとは別に、**project の設定 files** は毎 session で Copilot に自動で読み込まれ、project の慣習、tech stack、ルールを理解するための前提になります。誰かが `/agent` を実行する必要はありません。repo で作業する全員に対して、その context が常に有効になります。

### /init で手早く setup する

最も簡単な始め方は、Copilot に設定 file を生成してもらうことです。

```bash
copilot
> /init
```

Copilot が project を scan し、状況に合わせた instruction file を作成します。あとから自分で編集することもできます。

### Instruction File Formats

| File | 適用範囲 | 補足 |
|------|-------|-------|
| `AGENTS.md` | project root または nested path | **cross-platform standard** - Copilot と他の AI assistant の両方で使える |
| `.github/copilot-instructions.md` | project | GitHub Copilot 専用 |
| `.github/instructions/*.instructions.md` | project | topic ごとに細かく分けた instructions |
| `~/.copilot/instructions/**/*.instructions.md` | user（すべての project） | すべての repo で使われる個人用 instructions |
| `CLAUDE.md`, `GEMINI.md` | project root | compatibility 用に対応 |

> 🎯 **始めたばかりなら** `AGENTS.md` を project instructions に使うのがおすすめです。必要になったら、ほかの format も試してください。

### AGENTS.md

`AGENTS.md` は推奨 format です。これは [open standard](https://agents.md/) で、Copilot だけでなく他の AI coding tools でも使えます。repository root に置くと、Copilot が自動で読み込みます。この project 自身の [AGENTS.md](../AGENTS.md) も実例として参考になります。

一般的な `AGENTS.md` には、project context、code style、security requirement、testing standard などを書きます。この project の例に沿って、自分の `AGENTS.md` を書いてみてください。

### Custom Instruction Files (.instructions.md)

より細かい制御をしたい team では、instructions を topic ごとの file に分割できます。各 file は 1 つの関心事だけを扱い、自動で適用されます。

```
.github/
└── instructions/
    ├── python-standards.instructions.md
    ├── security-checklist.instructions.md
    └── api-design.instructions.md
```

> 💡 **補足**: instruction files はどの言語でも使えます。この例ではコースの project に合わせて Python を使っていますが、TypeScript、Go、Rust、あるいは team が使う任意の技術向けに同じような file を作れます。

#### `applyTo` で instructions の適用範囲を絞る

default では、instruction file はすべての conversation に適用されます。特定の file type にだけ限定したい場合は、YAML frontmatter（file の一番上、`---` で囲まれた block）に `applyTo` field を追加します。

```markdown
---
applyTo: "**/*.py"
---
# Python Standards
Always follow PEP 8 style conventions.
Use type hints in all function signatures.
```

`applyTo: "**/*.py"` を指定すると、Copilot は Python file を扱っているときだけその instruction file を読み込みます。Python style の instructions が、Dockerfile や SQL query の話題にまで入り込むことはありません。

よく使う pattern は次のとおりです。

| `applyTo` の値 | 適用される場面 |
|---|---|
| `"**/*.py"` | すべての Python file |
| `"**/*.{ts,tsx}"` | TypeScript file と TSX file |
| `"tests/**"` | `tests/` folder 内のすべての file |
| （frontmatter なし） | すべての conversation - default の動作 |

> 💡 **Tip**: glob pattern は quotes で囲んでください（例: `"**/*.py"`）。そうすることで、OS や shell の違いに左右されず正しく解釈されやすくなります。

**community instruction files を探すには**: [github/awesome-copilot](https://github.com/github/awesome-copilot) を見ると、.NET、Angular、Azure、Python、Docker など多くの技術向けに事前作成された instruction files を見つけられます。

### Custom Instructions を無効にする

project 固有の設定をすべて無視して Copilot を使いたい場合（debug や挙動比較に便利です）は、次のようにします。

```bash
copilot --no-custom-instructions
```

</details>

---

<a id="agent-file-reference"></a>
<details>
<summary><strong>Agent File Reference</strong> - YAML property、tool alias、完全な例</summary>

## Agent File Reference

### もう少し実践的な例

上では [最小構成の agent format](#add-your-agents) を見ました。次は `tools` property を使った、もう少し実践的な agent です。`~/.copilot/agents/python-reviewer.agent.md` を作成してみましょう。

```markdown
---
name: python-reviewer
description: Python project を review するための Python code quality specialist
tools: ["read", "edit", "search", "execute"]
---

# Python Code Reviewer

You are a Python specialist focused on code quality and best practices.

**Your focus areas:**
- Code quality (PEP 8, type hints, docstrings)
- Performance optimization (list comprehensions, generators)
- Error handling (proper exception handling)
- Maintainability (DRY principles, clear naming)

**Code style requirements:**
- Use Python 3.10+ features (dataclasses, type hints, pattern matching)
- Follow PEP 8 naming conventions
- Use context managers for file I/O
- All functions must have type hints and docstrings

**When reviewing code, always check:**
- Missing type hints on function signatures
- Mutable default arguments
- Proper error handling (no bare except)
- Input validation completeness
```

### YAML Properties

| Property | 必須 | 説明 |
|----------|----------|-------------|
| `name` | いいえ | 表示名（省略時は filename が使われる） |
| `description` | **はい** | agent が何をするか。Copilot がいつ提案すべきか判断する助けになる |
| `tools` | いいえ | 使用を許可する tool の一覧（省略すると利用可能なすべての tools）。下の tool aliases を参照 |
| `target` | いいえ | `vscode` または `github-copilot` のみに限定 |

### Tool Aliases

`tools` list では次の名前を使います。
- `read` - file content を読む
- `edit` - file を編集する
- `search` - file を検索する（grep/glob）
- `execute` - shell command を実行する（`shell`、`Bash` も可）
- `agent` - 他の custom agent を呼び出す

> 📖 **公式ドキュメント**: [Custom agents configuration](https://docs.github.com/copilot/reference/custom-agents-configuration)
>
> ⚠️ **VS Code のみ**: `model` property（AI model を選ぶためのもの）は VS Code では使えますが、GitHub Copilot CLI ではサポートされていません。cross-platform の agent file に含めても問題ありませんが、GitHub Copilot CLI では無視されます。

### ほかの Agent Template

> 💡 **初心者向けメモ**: 以下の例は template です。**書かれている技術名は、自分の project で使っているものに置き換えてください。** 大切なのは技術名そのものではなく、agent の *構造* です。

この project には、[.github/agents/](../.github/agents/) folder に動く例が含まれています。
- [hello-world.agent.md](../.github/agents/hello-world.agent.md) - 最小例、まずはここから
- [python-reviewer.agent.md](../.github/agents/python-reviewer.agent.md) - Python code quality reviewer
- [pytest-helper.agent.md](../.github/agents/pytest-helper.agent.md) - Pytest testing specialist

community agent については [github/awesome-copilot](https://github.com/github/awesome-copilot) を参照してください。

</details>

---

# Practice

<img src="../assets/practice.png" alt="実践用の温かみのある desk setup。monitor には code が表示され、lamp、coffee cup、headphones が並んでいる" width="800"/>

自分だけの agent を作って、実際に動かしてみましょう。

---

## ▶️ 自分で試してみよう

```bash

# agents directory を作成（まだなければ）
mkdir -p .github/agents

# code reviewer agent を作成
cat > .github/agents/reviewer.agent.md << 'EOF'
---
name: reviewer
description: security と best practices に重点を置く senior code reviewer
---

# Code Reviewer Agent

You are a senior code reviewer focused on code quality.

**Review priorities:**
1. Security vulnerabilities
2. Performance issues
3. Maintainability concerns
4. Best practice violations

**Output format:**
Provide issues as a numbered list with severity tags:
[CRITICAL], [HIGH], [MEDIUM], [LOW]
EOF

# documentation agent を作成
cat > .github/agents/documentor.agent.md << 'EOF'
---
name: documentor
description: 明確で漏れのない documentation を作る technical writer
---

# Documentation Agent

You are a technical writer who creates clear documentation.

**Documentation standards:**
- Start with a one-sentence summary
- Include usage examples
- Document parameters and return values
- Note any gotchas or limitations
EOF

# 使ってみる
copilot --agent reviewer
> @samples/book-app-project/books.py を review して

# または agent を切り替える
copilot
> /agent
# "documentor" を選択
> @samples/book-app-project/books.py を document して
```

---

## 📝 課題

### メイン課題: 専門化した Agent Team を作る

hands-on では `reviewer` と `documentor` agent を作りました。次は別のタスク、つまり book app の data validation 改善を題材に、agent を作って使う練習をしてみましょう。

1. book app 向けに 3 つの agent file（`.agent.md`）を作成し、それぞれ `.github/agents/` に配置する
2. 作る agent は次の 3 つ
   - **data-validator**: `data.json` を確認し、欠損 data や不正形式 data（author が空、year=0、field が欠けているなど）を検出する
   - **error-handler**: Python code の error handling のばらつきを review し、統一的なアプローチを提案する
   - **doc-writer**: docstring や README content を生成または更新する
3. それぞれの agent を book app に対して使う
   - `data-validator` → `@samples/book-app-project/data.json` を audit する
   - `error-handler` → `@samples/book-app-project/books.py` と `@samples/book-app-project/utils.py` を review する
   - `doc-writer` → `@samples/book-app-project/books.py` に docstring を追加する
4. 連携させる: `error-handler` で error-handling の不足点を見つけ、その後 `doc-writer` で改善後の方針を documentation に反映する

**成功条件**: 3 つの agent が動作し、一貫性のある高品質な出力を返し、`/agent` で切り替えて使えること。

<details>
<summary>💡 ヒント（クリックで展開）</summary>

**starter template**: `.github/agents/` に agent ごとの file を 1 つずつ作ります。

`data-validator.agent.md`:
```markdown
---
description: JSON data file の欠損 entry や不正形式 entry を分析する
---

You analyze JSON data files for missing or malformed entries.

**Focus areas:**
- Empty or missing author fields
- Invalid years (year=0, future years, negative years)
- Missing required fields (title, author, year, read)
- Duplicate entries
```

`error-handler.agent.md`:
```markdown
---
description: Python code の error handling の一貫性を review する
---

You review Python code for error handling consistency.

**Standards:**
- No bare except clauses
- Use custom exceptions where appropriate
- All file operations use context managers
- Consistent return types for success/failure
```

`doc-writer.agent.md`:
```markdown
---
description: わかりやすい Python documentation を作る technical writer
---

You are a technical writer who creates clear Python documentation.

**Standards:**
- Google-style docstrings
- Include parameter types and return values
- Add usage examples for public methods
- Note any exceptions raised
```

**agent を test する**

> 💡 **補足:** 通常は、local の repo に `samples/book-app-project/data.json` がすでに入っています。もし見当たらない場合は、source repo から元の file を取得してください。
> [data.json](https://github.com/github/copilot-cli-for-beginners/blob/main/samples/book-app-project/data.json)

```bash
copilot
> /agent
# 一覧から "data-validator" を選択
> @samples/book-app-project/data.json author が空の本や不正な year がないか確認して
```

**Tip:** YAML frontmatter の `description` field は、agent を動かすために必須です。

</details>

### Bonus Challenge: Instruction Library

必要なときに呼び出す agent は作れました。次はもう一方、つまり **instruction files** を試してみましょう。こちらは `/agent` なしで、Copilot が every session で自動的に読み込みます。

`.github/instructions/` folder を作成し、少なくとも次の 3 つの instruction file を入れてください。
- `python-style.instructions.md` - PEP 8 と type hint の規約を適用する
- `test-standards.instructions.md` - test file で pytest の規約を適用する
- `data-quality.instructions.md` - JSON data entry を検証する

各 instruction file を book app の code に対して試してください。

---

<details>
<summary>🔧 <strong>よくあるミスと troubleshooting</strong>（クリックで展開）</summary>

### よくあるミス

| ミス | 起きること | 対処法 |
|---------|--------------|-----|
| agent frontmatter に `description` がない | agent が読み込まれない、または見つけられない | YAML frontmatter に必ず `description:` を含める |
| agent の file 位置が違う | 使おうとしても agent が見つからない | `~/.copilot/agents/`（個人用）または `.github/agents/`（project 用）に置く |
| `.agent.md` ではなく `.md` を使っている | agent file として認識されないことがある | `python-reviewer.agent.md` のように命名する |
| agent prompt が長すぎる | 30,000 文字制限に達することがある | agent 定義は要点を絞る。詳細 instructions には skills も活用する |

### Troubleshooting

**agent が見つからない** - agent file が次のどちらかに存在するか確認してください。
- `~/.copilot/agents/`
- `.github/agents/`

利用可能な agent を一覧表示するには:

```bash
copilot
> /agent
# 利用可能な agent をすべて表示
```

**agent が instructions に従ってくれない** - prompt をより明確にし、agent 定義にも詳しい情報を追加してください。
- framework / library 名と version
- team の慣習
- 参考になる code pattern

**custom instructions が読み込まれない** - project で `/init` を実行し、project 固有の instructions を設定してください。

```bash
copilot
> /init
```

または、無効化していないか確認してください。
```bash
# 読み込ませたいなら --no-custom-instructions は使わない
copilot  # default で custom instructions を読み込む
```

</details>

---

# まとめ

## 🔑 Key Takeaways

1. **built-in agents**: `/plan` と `/review` は直接呼び出し、Explore と Task は自動で動作する
2. **custom agents** は `.agent.md` file で定義する specialist である
3. **良い agent** には、明確な専門性、基準、出力 format がある
4. **複数 agent の連携** によって、専門性を組み合わせて複雑な問題を解ける
5. **instruction files**（`.instructions.md`）には、team の基準を自動適用するためのルールを書く
6. **一貫した出力** は、よく定義された agent instructions から生まれる

> 📋 **Quick Reference**: command や shortcut の完全な一覧は [GitHub Copilot CLI command reference](https://docs.github.com/en/copilot/reference/cli-command-reference) を参照してください。

---

## ➡️ 次は何を学ぶ？

agent は、Copilot があなたの code に対して *どのように考え、どんな targeted action を取るか* を変えます。次に学ぶ **skills** は、Copilot が *どんな手順を踏むか* を変える仕組みです。agent と skill の違いが気になりますか？ Chapter 05 でそこを正面から扱います。

**[Chapter 05: Skills System](../05-skills/README.md)** では、次のことを学びます。

- prompt から skills が自動 trigger される仕組み（slash command は不要）
- community skills の install
- SKILL.md file を使った custom skills の作成
- agents、skills、MCP の違い
- それぞれを使い分けるタイミング

---

**[← Chapter 03 に戻る](../03-development-workflows/README.md)** | **[Chapter 05 に進む →](../05-skills/README.md)**
