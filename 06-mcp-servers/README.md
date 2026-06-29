<!--
---
id: CopilotCLI-06
title: !translate GitHub、Databases、API に接続する
description: !translate MCP server を設定して、GitHub Copilot CLI が GitHub、local files、documentation、databases、そのほかの live data sources に接続できるようにします。
audience: Developers / Students / Terminal users
slug: connect-to-github-databases-and-apis
weight: 7
---
-->

![Chapter 06: MCP Servers](assets/chapter-header.png)

> **もし Copilot が GitHub issues を読み、database を確認し、PR を作成できたら... しかも terminal から全部できたらどうでしょう？**

これまでの Copilot は、直接渡されたものだけを使って作業してきました。たとえば `@` で参照した file、conversation history、そして自分の training data です。では、Copilot 自身が GitHub repository を確認したり、project files を参照したり、library の最新 documentation を調べたりできたらどうでしょうか。

それを実現するのが MCP (Model Context Protocol) です。これは Copilot を外部 service に接続し、live で現実の data にアクセスできるようにする仕組みです。Copilot が接続する各 service は "MCP server" と呼ばれます。この章では、いくつかの接続を設定し、それによって Copilot がどれだけ便利になるかを見ていきます。

> 💡 **すでに MCP に慣れている方へ**: [quick start に進む](#-use-the-built-in-github-mcp) と、動作確認をしてすぐに server 設定に進めます。

## 🎯 学習目標

この章を終えるころには、次のことができるようになります。

- MCP とは何か、そしてなぜ重要なのかを理解する
- `/mcp` commands を使って MCP servers を管理する
- GitHub、filesystem、documentation 用の MCP servers を設定する
- book app project で MCP を使った workflow を実践する
- custom MCP server を作るべき場面と方法を理解する（任意）

> ⏱️ **想定時間**: 約 50 分（読む時間 15 分 + hands-on 35 分）

---

## 🧩 現実世界のたとえ: Browser Extensions

<img src="assets/browser-extensions-analogy.png" alt="MCP Servers are like Browser Extensions" width="800"/>

MCP server は browser extension のようなものだと考えてください。browser 単体でも web page は表示できますが、extension を入れると追加 service とつながります。

| Browser Extension | 接続先 | MCP での対応例 |
|-------------------|---------------------|----------------|
| Password manager | password vault | **GitHub MCP** → repos、issues、PRs |
| Grammarly | writing analysis service | **Context7 MCP** → library documentation |
| File manager | cloud storage | **Filesystem MCP** → local project files |

extension がなくても browser は使えますが、入れることで一気に強力になります。MCP servers も同じです。Copilot を現実の live data source につなぎ、GitHub issues を読んだり、file system を調べたり、最新 documentation を取得したりできるようにします。

***MCP servers は Copilot を外の世界につなぎます: GitHub、repositories、documentation、そのほかさまざまな場所へ***

> 💡 **Key insight**: MCP がないと、Copilot は `@` で明示的に共有された files しか見られません。MCP があれば、project を自発的に探索し、GitHub repo を確認し、documentation を調べることが自動でできます。

---

<img src="assets/quick-start-mcp.png" alt="Power cable connecting with bright electrical spark surrounded by floating tech icons representing MCP server connections" width="800"/>

# Quick Start: 30 秒でわかる MCP

<a id="-use-the-built-in-github-mcp"></a>
## built-in GitHub MCP server を使ってみる

設定を始める前に、まず MCP が動くところを見てみましょう。
GitHub MCP server は default で含まれています。次を試してください。

```bash
copilot
> List the recent commits in this repository
```

Copilot が実際の commit data を返したら、それが MCP の動作です。GitHub MCP server があなたの代わりに GitHub に問い合わせています。ただし GitHub は *1 つの server* にすぎません。この章では、filesystem access や最新 documentation 取得など、さらに server を追加して Copilot のできることを広げていきます。

---

## `/mcp show` Command

どの MCP servers が設定されていて、有効かどうかを見るには `/mcp show` を使います。

```bash
copilot

> /mcp show

MCP Servers:
✓ github (enabled) - GitHub integration
✓ filesystem (enabled) - File system access
```

> 💡 **GitHub server しか表示されなくても大丈夫？** はい、問題ありません。まだ追加の MCP server を設定していないなら、表示されるのは GitHub だけです。次の section で追加していきます。

> 📚 **MCP 管理 command を全部見たい場合**: chat 内では `/mcp` slash commands、terminal からは `copilot mcp` を使って server を管理できます。この章の最後にある [full command reference](#-additional-mcp-commands) を参照してください。

<details>
<summary>🎬 実際の動きを見る</summary>

![MCP Status Demo](assets/mcp-status-demo.gif)

*demo の出力は環境によって変わります。使用する model、tools、responses はここに示したものと異なる場合があります。*

</details>

---

## MCP があると何が変わるのか？

実際の違いは次のとおりです。

**MCP なし:**
```bash
> What's in GitHub issue #42?

"I don't have access to GitHub. You'll need to copy and paste the issue content."
```

**MCP あり:**
```bash
> What's in GitHub issue #42 of this repository?

Issue #42: Login fails with special characters
Status: Open
Labels: bug, priority-high
Description: Users report that passwords containing...
```

MCP によって、Copilot はあなたの実際の development environment を前提に動けるようになります。

> 📚 **公式ドキュメント**: GitHub Copilot で MCP がどう動くかをより深く知りたい場合は [About MCP](https://docs.github.com/copilot/concepts/context/mcp) を参照してください。

---

# MCP Servers を設定する

<img src="assets/configuring-mcp-servers.png" alt="Hands adjusting knobs and sliders on a professional audio mixing board representing MCP server configuration" width="800"/>

MCP がどう動くかを見たところで、次は追加 server を設定していきましょう。server の追加方法は 2 つあります。**built-in registry から追加する方法**（もっとも簡単。CLI 内で案内付きで設定できる）と、**config file を手動で編集する方法**（より柔軟）です。迷うなら、まず registry から始めるのがおすすめです。

---

## Registry から MCP Servers を install する

CLI には built-in の MCP server registry があり、人気の server を見つけて案内付きで install できます。JSON を自分で編集する必要はありません。

```bash
copilot

> /mcp search
```

Copilot が interactive picker を開き、利用可能な server を表示します。1 つ選ぶと、必要な設定（API keys、paths など）を CLI が案内し、自動で config に追加してくれます。

> 💡 **なぜ registry を使うのか？** もっとも始めやすいからです。npm package 名、command arguments、JSON structure を覚える必要がありません。CLI がそのあたりを全部処理してくれます。

---

## MCP Configuration File

MCP servers は user level では `~/.copilot/mcp-config.json` に設定でき、これは project をまたいで適用されます。project level では `.mcp.json`、または workspace config file の `.github/mcp.json` にも設定できます。`.github/mcp.json` は `.mcp.json` とあわせて自動読み込みされます。`/mcp search` を使った場合、CLI は user level の `~/.copilot/mcp-config.json` を作成または更新しますが、project level で custom したり共有したりしたいときには JSON format を理解しておくと便利です。

> ⚠️ **Note**: `.vscode/mcp.json` は、現在は MCP config source としてサポートされていません。既存の `.vscode/mcp.json` がある場合は、project root の `.mcp.json` に移行してください。古い config file を検出すると、CLI が migration hint を表示します。

```json
{
  "mcpServers": {
    "server-name": {
      "type": "local",
      "command": "npx",
      "args": ["@package/server-name"],
      "tools": ["*"]
    }
  }
}
```

*多くの MCP server は npm package として配布され、`npx` command で実行されます。*

<details>
<summary>💡 <strong>JSON が初めての方へ</strong> 各 field の意味を見る</summary>

| Field | 意味 |
|-------|---------------|
| `"mcpServers"` | すべての MCP server 設定をまとめる container |
| `"server-name"` | 自分で付ける名前（例: `github`, `filesystem`） |
| `"type": "local"` | その server が自分の machine 上で動くことを示す |
| `"command": "npx"` | 実行する program（npx は npm packages を実行する） |
| `"args": [...]` | command に渡す arguments |
| `"tools": ["*"]` | その server から使えるすべての tools を許可する |

**JSON で重要なルール:**
- 文字列は double quotes `"` を使う（single quotes ではない）
- 最後の item の後ろに trailing comma を付けない
- file 全体が正しい JSON である必要がある（不安なら [JSON validator](https://jsonlint.com/) を使う）

</details>

---

## MCP Servers を追加する

GitHub MCP server は built-in なので setup は不要です。以下では、追加で設定できる servers を紹介します。**興味のあるものから試してもよいですし、順番に進めても構いません。**

| やりたいこと | ジャンプ先 |
|---|---|
| Copilot に project files を見せたい | [Filesystem Server](#filesystem-server) |
| 最新の library documentation を参照したい | [Context7 Server](#context7-server-documentation) |
| optional な拡張（custom servers、web_fetch）を試したい | [Beyond the Basics](#beyond-the-basics) |

<details>
<summary><strong>Filesystem Server</strong> - Copilot に project files を探索させる</summary>
<a id="filesystem-server"></a>

### Filesystem Server

```json
{
  "mcpServers": {
    "filesystem": {
      "type": "local",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "."],
      "tools": ["*"]
    }
  }
}
```

> 💡 **`.` path の意味**: `.` は「current directory」を意味します。Copilot は起動した場所からの相対 path で files にアクセスできます。Codespace では workspace root が基準になります。必要なら `/workspaces/copilot-cli-for-beginners` のような absolute path も使えます。

これを `~/.copilot/mcp-config.json` に追加して、Copilot を再起動してください。

</details>

<details>
<summary><strong>Context7 Server</strong> - 最新の library docs を取得する</summary>
<a id="context7-server-documentation"></a>

### Context7 Server (Documentation)

Context7 を使うと、Copilot は人気 framework や library の最新 documentation にアクセスできます。古くなっているかもしれない training data に頼る代わりに、実際の current documentation を取得して使えます。

```json
{
  "mcpServers": {
    "context7": {
      "type": "local",
      "command": "npx",
      "args": ["-y", "@upstash/context7-mcp"],
      "tools": ["*"]
    }
  }
}
```

- ✅ **API key 不要**
- ✅ **account 不要**
- ✅ **code は local のまま**

これを `~/.copilot/mcp-config.json` に追加して、Copilot を再起動してください。

</details>

<details>
<summary><strong>Beyond the Basics</strong> - Custom servers と web access（任意）</summary>
<a id="beyond-the-basics"></a>

ここから先は optional な内容です。上の core servers に慣れてから試してください。

<a id="microsoft-learn-mcp-server"></a>
### Microsoft Learn MCP Server

ここまでに見てきた MCP servers（filesystem、Context7）は、いずれも local で動きます。ですが MCP server は remote でも動かせます。つまり、Copilot CLI に URL を指定するだけで利用でき、あとは CLI が処理してくれます。`npx` も `python` も不要で、local process を起動したり dependencies を install したりする必要もありません。

[Microsoft Learn MCP Server](https://github.com/microsoftdocs/mcp) はそのよい例です。これを使うと Copilot CLI は Microsoft の公式 documentation（Azure、Microsoft Foundry やそのほかの AI topics、.NET、Microsoft 365 など）に直接アクセスでき、model の training data に頼らず docs を検索したり、全文を取得したり、公式 code samples を見つけたりできます。

- ✅ **API key 不要**
- ✅ **account 不要**
- ✅ **local install 不要**

**`/plugin install` による quick install:**

JSON config file を手で編集する代わりに、1 command で install できます。

```bash
copilot

> /plugin install microsoftdocs/mcp
```

これにより server と関連する agent skills が自動で追加されます。install される skills には次のようなものがあります。

- **microsoft-docs**: concepts、tutorials、事実確認向けの lookup
- **microsoft-code-reference**: API lookup、code samples、troubleshooting
- **microsoft-skill-creator**: Microsoft technologies 向けの custom skills を生成する meta-skill

**使い方:**
```bash
copilot

> What's the recommended way to deploy a Python app to Azure App Service? Search Microsoft Learn.
```

📚 詳しくは: [Microsoft Learn MCP Server overview](https://learn.microsoft.com/training/support/mcp-get-started)

### `web_fetch` による Web Access

Copilot CLI には、任意の URL から content を取得できる built-in の `web_fetch` tool が含まれています。terminal から離れずに README、API docs、release notes を取り込むのに便利です。MCP server は不要です。

どの URL にアクセスできるかは `~/.copilot/config.json`（Copilot 全体の一般設定）で制御できます。これは `~/.copilot/mcp-config.json`（MCP server 定義）とは別の file です。

```json
{
  "permissions": {
    "allowedUrls": [
      "https://api.github.com/**",
      "https://docs.github.com/**",
      "https://*.npmjs.org/**"
    ],
    "blockedUrls": [
      "http://**"
    ]
  }
}
```

**使い方:**
```bash
copilot

> Fetch and summarize the README from https://github.com/facebook/react
```

### Custom MCP Server を作る

自分の APIs、databases、internal tools に Copilot をつなぎたいですか？ Python で custom MCP server を作れます。これは完全に任意です。というのも、既製の servers（GitHub、filesystem、Context7）だけで大半の use case は十分カバーできるからです。

📖 具体例として book app を使った手順は [Custom MCP Server Guide](mcp-custom-server.md) を参照してください。

📚 背景知識としては [MCP for Beginners course](https://github.com/microsoft/mcp-for-beginners) も参考になります。

</details>

<a id="complete-configuration-file"></a>

### Complete Configuration File

filesystem server と Context7 server を含む完全な `mcp-config.json` の例です。

> 💡 **Note:** GitHub MCP は built-in です。config file に追加する必要はありません。

```json
{
  "mcpServers": {
    "filesystem": {
      "type": "local",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "."],
      "tools": ["*"]
    },
    "context7": {
      "type": "local",
      "command": "npx",
      "args": ["-y", "@upstash/context7-mcp"],
      "tools": ["*"]
    }
  }
}
```

これを global に使いたいなら `~/.copilot/mcp-config.json` として保存し、project 固有にしたいなら project root の `.mcp.json` として保存します。

---

# MCP Servers を使う

MCP servers を設定できたので、次はそれで何ができるかを見てみましょう。

<img src="assets/using-mcp-servers.png" alt="Using MCP Servers - Hub-and-spoke diagram showing a Developer CLI connected to GitHub, Filesystem, Context7, and Custom/Web Fetch servers" width="800" />

---

## Server Usage Examples

**試したい server から選んでもよいですし、順番に進めても構いません。**

| 試したいもの | ジャンプ先 |
|---|---|
| GitHub repos、issues、PRs | [GitHub Server](#github-server-built-in) |
| project files の参照 | [Filesystem Server Usage](#filesystem-server-usage) |
| library documentation の lookup | [Context7 Server Usage](#context7-server-usage) |
| custom server、Microsoft Learn MCP、web_fetch の使い方 | [Beyond the Basics Usage](#beyond-the-basics-usage) |

<details>
<summary><strong>GitHub Server (Built-in)</strong> - repos、issues、PRs などにアクセスする</summary>
<a id="github-server-built-in"></a>

### GitHub Server (Built-in)

GitHub MCP server は **built-in** です。Copilot に login していれば（初期 setup で行ったはずです）、すでに動いています。設定は不要です。

> 💡 **動かない場合は？** `/login` を実行して GitHub で再認証してください。

<details>
<summary><strong>Dev Containers での認証</strong></summary>

- **GitHub Codespaces**（推奨）: 認証は自動です。`gh` CLI は Codespace token を引き継ぎます。追加作業は不要です。
- **local dev container（Docker）**: container 起動後に `gh auth login` を実行し、その後 Copilot を再起動してください。

**認証の troubleshooting:**
```bash
# 認証されているか確認
gh auth status

# まだなら login
gh auth login

# GitHub MCP が接続されているか確認
copilot
> /mcp show
```

</details>

| Feature | 例 |
|---------|----------|
| **Repository info** | commits、branches、contributors を見る |
| **Issues** | issue の一覧、作成、検索、comment 追加 |
| **Pull requests** | PR の閲覧、diff の確認、PR の作成、status 確認 |
| **Code search** | repositories を横断して code search |
| **Actions** | workflow runs や status の確認 |

```bash
copilot

# この repo の最近の activity を見る
> List the last 5 commits in this repository

Recent commits:
1. abc1234 - Update chapter 05 skills examples (2 days ago)
2. def5678 - Add book app test fixtures (3 days ago)
3. ghi9012 - Fix typo in chapter 03 README (4 days ago)
...

# repo structure を確認する
> What branches exist in this repository?

Branches:
- main (default)
- chapter6 (current)

# repo 全体で code pattern を検索する
> Search this repository for files that import pytest

Found 1 file:
- samples/book-app-project/tests/test_books.py
```

> 💡 **自分の fork で作業している場合**: この course repo を fork しているなら、issue や pull request の作成といった write operations も試せます。後半の exercises で練習します。

> ⚠️ **結果が出ない場合**: GitHub MCP は local files だけでなく、repository の remote（github.com 上）を対象に動きます。repo に remote が設定されているか `git remote -v` で確認してください。

</details>

<details>
<summary><strong>Filesystem Server</strong> - project files を参照・分析する</summary>
<a id="filesystem-server-usage"></a>

### Filesystem Server

設定すると、filesystem MCP は Copilot が自動で使える tools を提供します。

```bash
copilot

> How many Python files are in the book-app-project directory?

Found 3 Python files in samples/book-app-project/:
- book_app.py
- books.py
- utils.py

> What's the total size of the data.json file?

samples/book-app-project/data.json: 2.4 KB

> Find all functions that don't have type hints in the book app

Found 2 functions without type hints:
- samples/book-app-project/utils.py:10 - get_user_choice()
- samples/book-app-project/utils.py:14 - get_book_details()
```

</details>

<details>
<summary><strong>Context7 Server</strong> - library documentation を調べる</summary>
<a id="context7-server-usage"></a>

### Context7 Server

```bash
copilot

> What are the best practices for using pytest fixtures?

From pytest Documentation:

Fixtures - Use fixtures to provide a fixed baseline for tests:

    import pytest

    @pytest.fixture
    def sample_books():
        return [
            {"title": "1984", "author": "George Orwell", "year": 1949},
            {"title": "Dune", "author": "Frank Herbert", "year": 1965},
        ]

    def test_find_by_author(sample_books):
        # fixture is automatically passed as argument
        results = [b for b in sample_books if "Orwell" in b["author"]]
        assert len(results) == 1

Best practices:
- Use fixtures instead of setup/teardown methods
- Use tmp_path fixture for temporary files
- Use monkeypatch for modifying environment
- Scope fixtures appropriately (function, class, module, session)

> How can I apply this to the book app's test file?

# Copilot now knows the official pytest patterns
# and can apply them to samples/book-app-project/tests/test_books.py
```

</details>

<details>
<summary><strong>Beyond the Basics</strong> - Custom server と web_fetch の使い方</summary>
<a id="beyond-the-basics-usage"></a>

### Beyond the Basics

**Custom MCP Server**: [Custom MCP Server Guide](mcp-custom-server.md) を使って book-lookup server を作成していれば、book collection を直接 query できます。

```bash
copilot

> Look up information about "1984" using the book lookup server. Search for books by George Orwell
```

**Microsoft Learn MCP**: [Microsoft Learn MCP server](#microsoft-learn-mcp-server) を install していれば、Microsoft の公式 documentation を直接参照できます。

```bash
copilot

> How do I configure managed identity for an Azure Function? Search Microsoft Learn.
```

**Web Fetch**: built-in の `web_fetch` tool を使って、任意の URL から content を取得できます。

```bash
copilot

> Fetch and summarize the README from https://github.com/facebook/react
```

</details>

---

## Multi-Server Workflows

こうした workflows を使うと、「もうこれなしでは作業したくない」と感じる developer が多い理由がわかります。以下の例では、それぞれ 1 つの session の中で複数の MCP server を組み合わせています。

<img src="assets/issue-to-pr-workflow.png" alt="Issue to PR Workflow using MCP - Shows the complete flow from getting a GitHub issue through creating a pull request" width="800"/>

*完全な MCP workflow: GitHub MCP が repo data を取得し、Filesystem MCP が code を見つけ、Context7 MCP が best practices を提供し、Copilot が分析をまとめる*

以下の example はどれも独立しています。**気になるものだけ試してもよいですし、全部読んでも構いません。**

| 見たいもの | ジャンプ先 |
|---|---|
| 複数 server が連携する様子 | [Multi-Server Exploration](#multi-server-exploration) |
| 1 session で issue から PR まで進める流れ | [Issue-to-PR Workflow](#issue-to-pr-workflow) |
| 手早い project health check | [Health Dashboard](#health-dashboard) |

<details>
<summary><strong>Multi-Server Exploration</strong> - filesystem、GitHub、Context7 を 1 session で組み合わせる</summary>
<a id="multi-server-exploration"></a>

#### 複数の MCP Servers を使って Book App を探索する

```bash
copilot

# Step 1: filesystem MCP で book app を探索する
> List all Python files in samples/book-app-project/ and summarize
> what each file does

Found 3 Python files:
- book_app.py: CLI entry point with command routing (list, add, remove, find)
- books.py: BookCollection class with data persistence via JSON
- utils.py: Helper functions for user input and display

# Step 2: GitHub MCP で最近の変更を確認する
> What were the last 3 commits that touched files in samples/book-app-project/?

Recent commits affecting book app:
1. abc1234 - Add test fixtures for BookCollection (2 days ago)
2. def5678 - Add find_by_author method (5 days ago)
3. ghi9012 - Initial book app setup (1 week ago)

# Step 3: Context7 MCP で best practices を調べる
> What are Python best practices for JSON data persistence?

From Python Documentation:
- Use context managers (with statements) for file I/O
- Handle JSONDecodeError for corrupted files
- Use dataclasses for structured data
- Consider atomic writes to prevent data corruption

# Step 4: recommendation にまとめる
> Based on the book app code and these best practices,
> what improvements would you suggest?

Suggestions:
1. Add input validation in add_book() for empty strings and invalid years
2. Consider atomic writes in save_books() to prevent data corruption
3. Add type hints to utils.py functions (get_user_choice, get_book_details)
```

<details>
<summary>🎬 MCP workflow の実際の動きを見る</summary>

![MCP Workflow Demo](assets/mcp-workflow-demo.gif)

*demo の出力は環境によって変わります。使用する model、tools、responses はここに示したものと異なる場合があります。*

</details>

**結果**: code exploration → history review → best practices lookup → improvement plan。**1 つの terminal session の中で、3 つの MCP server を組み合わせて完結できます。**

</details>

<details>
<summary><strong>Issue-to-PR Workflow</strong> - terminal を離れずに GitHub issue から pull request まで進める</summary>
<a id="issue-to-pr-workflow"></a>

#### Issue-to-PR Workflow（自分の Repo で）

これは、自分の fork や write access のある repository で試すのが最適です。

> 💡 **今すぐ試せなくても大丈夫です。** read-only clone で作業している場合は、assignment で練習できます。ここではまず流れを理解してください。

```bash
copilot

> Get the details of GitHub issue #1

Issue #1: Add input validation for book year
Status: Open
Description: The add_book function accepts any year value...

> @samples/book-app-project/books.py Fix the issue described in issue #1

[Copilot implements year validation in add_book()]

> Run the tests to make sure the fix works

All 8 tests passed ✓

> Create a pull request titled "Add year validation to book app"

✓ Created PR #2: Add year validation to book app
```

**copy-paste なし。context switch なし。1 つの terminal session だけで完結します。**

</details>

<details>
<summary><strong>Health Dashboard</strong> - 複数 server を使って project の状態をすばやく確認する</summary>
<a id="health-dashboard"></a>

#### Book App Health Dashboard

```bash
copilot

> Give me a health report for the book app project:
> 1. List all functions across the Python files in samples/book-app-project/
> 2. Check which functions have type hints and which don't
> 3. Show what tests exist in samples/book-app-project/tests/
> 4. Check the recent commit history for this directory

Book App Health Report
======================

📊 Functions Found:
- books.py: 8 methods in BookCollection (all have type hints ✓)
- book_app.py: 6 functions (4 have type hints, 2 missing)
- utils.py: 3 functions (1 has type hints, 2 missing)

🧪 Test Coverage:
- test_books.py: 8 test functions covering BookCollection
- Missing: no tests for book_app.py CLI functions
- Missing: no tests for utils.py helper functions

📝 Recent Activity:
- 3 commits in the last week
- Most recent: added test fixtures

Recommendations:
- Add type hints to utils.py functions
- Add tests for book_app.py CLI handlers
- All files well-sized (<100 lines) - good structure!
```

**結果**: 複数 data source を数秒で集約できます。手作業なら、grep を実行し、line 数を数え、git log を確認し、test files を目で追う必要があります。簡単に 15 分以上かかる作業です。

</details>

---

# Practice

<img src="../assets/practice.png" alt="Warm desk setup with monitor showing code, lamp, coffee cup, and headphones ready for hands-on practice" width="800"/>

**🎉 ここまでで基礎は押さえました。** MCP の考え方、server の設定方法、そして実際の workflow を確認できました。次は自分で試してみましょう。

---

## ▶️ 自分で試してみよう

では実践です。以下の exercises を通して、book app project で MCP servers を使う練習をしてみましょう。

### Exercise 1: MCP Status を確認する

まずは、どの MCP servers が使えるか確認します。

```bash
copilot

> /mcp show
```

GitHub server が enabled として表示されるはずです。表示されない場合は `/login` で認証してください。

---

### Exercise 2: Filesystem MCP で Book App を探索する

filesystem server を設定しているなら、それを使って book app を探索してみましょう。

```bash
copilot

> How many Python files are in samples/book-app-project/?
> What functions are defined in each file?
```

**期待される結果**: Copilot が `book_app.py`、`books.py`、`utils.py` と、それぞれに含まれる functions を一覧します。

> 💡 **まだ filesystem MCP を設定していない場合**: 上の [Complete Configuration](#complete-configuration-file) section の config file を作成し、その後 Copilot を再起動してください。

---

### Exercise 3: GitHub MCP で Repository History を調べる

built-in の GitHub MCP を使って、この course repository を調べてみましょう。

```bash
copilot

> List the last 5 commits in this repository

> What branches exist in this repository?
```

**期待される結果**: Copilot が GitHub remote から最近の commit message と branch 名を表示します。

> ⚠️ **Codespace 内ですか？** その場合は自動で動きます。認証情報は引き継がれます。local clone の場合は、`gh auth status` で login 済みか確認してください。

---

### Exercise 4: 複数の MCP Servers を組み合わせる

次は filesystem MCP と GitHub MCP を 1 つの session の中で組み合わせます。

```bash
copilot

> Read samples/book-app-project/data.json and tell me what books are
> in the collection. Then check the recent commits to see when this
> file was last modified.
```

**期待される結果**: Copilot が JSON file を読み取り（filesystem MCP）、`"The Hobbit"`、`"1984"`、`"Dune"`、`"To Kill a Mockingbird"`、`"Mysterious Book"` を含む 5 冊を一覧し、その後 GitHub に問い合わせて commit history を確認します。

**Self-Check**: `"Check my repo's commit history"` が、手で `git log` を実行して出力を prompt に貼るよりも優れている理由を説明できれば、MCP の価値を理解できています。

---

## 📝 Assignment

### メイン課題: Book App MCP Exploration

book app project で MCP servers を組み合わせて使う練習をします。1 つの Copilot session の中で次の手順をこなしてください。

1. **MCP が動いていることを確認する**: `/mcp show` を実行し、少なくとも GitHub server が enabled であることを確認する
2. **filesystem MCP を設定する**（まだなら）: filesystem server の設定を入れた `~/.copilot/mcp-config.json` を作成する
3. **code を探索する**: Copilot に filesystem server を使わせて次を行う
   - `samples/book-app-project/books.py` にあるすべての functions を一覧する
   - `samples/book-app-project/utils.py` で type hints が欠けている functions を確認する
   - `samples/book-app-project/data.json` を読み、data quality issues を見つける（ヒント: 最後の entry に注目）
4. **repository activity を確認する**: Copilot に GitHub MCP を使わせて次を行う
   - `samples/book-app-project/` 配下の files に触れている最近の commits を一覧する
   - open な issues や pull requests があるか確認する
5. **servers を組み合わせる**: 1 つの prompt で Copilot に次を依頼する
   - `samples/book-app-project/tests/test_books.py` の test file を読む
   - そこで test されている functions と `books.py` 内の全 functions を比較する
   - どの test coverage が不足しているかを要約する

**成功条件**: filesystem MCP と GitHub MCP の data を 1 つの Copilot session の中で自然に組み合わせて使え、それぞれの MCP server が response に何を提供したか説明できること。

<details>
<summary>💡 ヒント（クリックで展開）</summary>

**Step 1: MCP を確認する**
```bash
copilot
> /mcp show
# "github" が enabled と表示されるはず
# そうでなければ: /login
```

**Step 2: config file を作る**

上の [Complete Configuration](#complete-configuration-file) section にある JSON を使い、`~/.copilot/mcp-config.json` として保存してください。

**Step 3: 注目すべき data quality issue**

`data.json` の最後の本は次のようになっています。
```json
{
  "title": "Mysterious Book",
  "author": "",
  "year": 0,
  "read": false
}
```
author が空で、year が 0 です。これが data quality issue です。

**Step 5: test coverage の比較**

`test_books.py` が cover しているのは `add_book`、`mark_as_read`、`remove_book`、`get_unread_books`、`find_book_by_title` です。`load_books`、`save_books`、`list_books` には直接の test がありません。さらに `book_app.py` の CLI functions と `utils.py` の helper functions には test がありません。

**MCP が動かない場合:** config file を編集した後で Copilot を再起動してください。

</details>

### Bonus Challenge: Custom MCP Server を作る

さらに深く学びたい場合は、[Custom MCP Server Guide](mcp-custom-server.md) に沿って、任意の API に接続する自分専用の MCP server を Python で作成してみてください。

---

<details>
<summary>🔧 <strong>よくあるミスと troubleshooting</strong>（クリックで展開）</summary>

### よくあるミス

| Mistake | 起きること | 対処法 |
|---------|--------------|-----|
| GitHub MCP が built-in だと知らない | 手動で install / 設定しようとしてしまう | GitHub MCP は default で含まれているので、まず `"List the recent commits in this repo"` を試す |
| config の場所を探し間違える | MCP settings を見つけられない / 編集できない | user level の config は `~/.copilot/mcp-config.json`、project level は project root の `.mcp.json` |
| config file の JSON が不正 | MCP servers が読み込まれない | `/mcp show` で設定を確認し、JSON syntax を見直す |
| MCP server の認証を忘れる | `"Authentication failed"` error が出る | MCP によっては個別認証が必要。各 server の要件を確認する |

### Troubleshooting

**"MCP server not found"** - 次を確認してください。
1. npm package が存在する: `npm view @modelcontextprotocol/server-github`
2. configuration が正しい JSON である
3. server 名が config と一致している

現在の設定は `/mcp show` で確認できます。

**"GitHub authentication failed"** - built-in の GitHub MCP は `/login` の credentials を使います。次を試してください。

```bash
copilot
> /login
```

これで GitHub で再認証できます。問題が続く場合は、アクセス対象 repository に対して必要な権限を GitHub account が持っているか確認してください。

**"MCP server failed to start"** - server logs を確認します。
```bash
# server command を手で実行して error を確認
npx -y @modelcontextprotocol/server-github
```

**MCP tools が使えない** - server が enabled か確認してください。
```bash
copilot

> /mcp show
# server が listed され enabled か確認
```

server が disabled なら、再度有効化する方法として下の [additional `/mcp` commands](#-additional-mcp-commands) を参照してください。

</details>

---

<details>
<summary>📚 <strong>Additional MCP Commands</strong>（クリックで展開）</summary>
<a id="-additional-mcp-commands"></a>

MCP servers の管理方法は 2 つあります。**chat session 内の slash commands** を使う方法と、**terminal から直接 `copilot mcp` command を使う方法** です（chat session を始める必要はありません）。

### Option 1: Slash commands（chat session 内）

これらは `copilot` の中で使います。

| Command | できること |
|---------|--------------|
| `/mcp show` | 設定済み MCP servers とその status を表示する |
| `/mcp add` | 新しい server を interactive に追加する |
| `/mcp edit <server-name>` | 既存 server の設定を編集する |
| `/mcp enable <server-name>` | disabled の server を有効にする（session をまたいで保持される） |
| `/mcp disable <server-name>` | server を無効にする（session をまたいで保持される） |
| `/mcp delete <server-name>` | server を完全に削除する |
| `/mcp auth <server-name>` | OAuth を使う MCP server を再認証する（例: account を切り替えた後） |

### Option 2: `copilot mcp` command（terminal から）

chat session を始める前に、terminal から直接 MCP servers を管理することもできます。

```bash
# 設定済み MCP servers を一覧
copilot mcp list

# server を有効化
copilot mcp enable filesystem

# server を無効化
copilot mcp disable context7
```

> 💡 **どちらを使い分ける？** すでに chat session 内にいるなら `/mcp` slash commands を使うのが自然です。session を始める前に server settings をすばやく確認・変更したいなら、terminal から `copilot mcp` を使うのが便利です。

この course の大半では `/mcp show` だけで十分です。ほかの commands は、時間がたって server 数が増えてきたときに役立ちます。

</details>

---

# Summary

## 🔑 Key Takeaways

1. **MCP** は Copilot を外部 service（GitHub、filesystem、documentation）につなぐ
2. **GitHub MCP は built-in** - 設定不要で、必要なのは `/login` だけ
3. **Filesystem と Context7** は `~/.copilot/mcp-config.json` で設定する
4. **multi-server workflows** では、複数 source の data を 1 session の中で組み合わせられる
5. **server 管理は 2 通り**: chat 内の `/mcp` slash commands、または terminal からの `copilot mcp`
6. **custom servers** を使えば任意の API に接続できる（任意、appendix guide で扱う）

> 📋 **Quick Reference**: command と shortcut の完全な一覧は [GitHub Copilot CLI command reference](https://docs.github.com/en/copilot/reference/cli-command-reference) を参照してください。

---

## ➡️ What's Next

modes、context、workflows、agents、skills、MCP と、ここまでで必要な building blocks はそろいました。次はいよいよ、それらをまとめて使います。

**[Chapter 07: Putting It All Together](../07-putting-it-together/README.md)** では、次のことを学びます。

- agents、skills、MCP を組み合わせた統合 workflow
- idea から merged PR までの complete feature development
- hooks を使った automation
- team environment での best practices

---

**[← Chapter 05 に戻る](../05-skills/README.md)** | **[Chapter 07 に進む →](../07-putting-it-together/README.md)**
