<!--
---
id: CopilotCLI-05
title: !translate 繰り返し作業を自動化する
description: !translate Agent Skills を作成して使い、GitHub Copilot CLI がタスク固有の instructions や team の best practices を自動で適用できるようにします。
audience: Developers / Students / Terminal users
slug: automate-repetitive-tasks
weight: 6
---
-->

![Chapter 05: Skills System](assets/chapter-header.png)

> **毎回説明しなくても、Copilot が team の best practices を自動で適用してくれたらどうでしょうか？**

この章では Agent Skills について学びます。これは、あなたの task に関連するときに Copilot が自動で読み込む instructions の folder です。agents が Copilot の *考え方* を変えるのに対し、skills は *特定の task をどう完了するか* を教えます。security について質問したときに Copilot が適用する security audit skill を作り、安定した code quality を保つための team 標準 review 基準を作り、さらに skills が Copilot CLI、VS Code、GitHub Copilot cloud agent でどう動くかも学びます。

## 🎯 学習目標

この章を終えるころには、次のことができるようになります。

- Agent Skills の仕組みと使いどころを理解する
- SKILL.md file で custom skills を作成する
- 共有 repository の community skills を使う
- skills / agents / MCP の使い分けを理解する

> ⏱️ **想定時間**: 約 55 分（読む時間 20 分 + hands-on 35 分）

---

## 🧩 現実世界のたとえ: Power Tools

汎用的な drill だけでも便利ですが、用途に応じた attachment を付けることで、もっと強力になります。
<img src="assets/power-tools-analogy.png" alt="Power Tools - Skills が Copilot の capabilities を拡張する" width="800"/>

skills も同じです。作業に応じて drill bit を付け替えるように、Copilot にも task ごとの skills を追加できます。

| Skill Attachment | 用途 |
|------------|---------|
| `commit` | 一貫した commit message を生成する |
| `security-audit` | OWASP vulnerability を確認する |
| `generate-tests` | 包括的な pytest tests を作成する |
| `code-checklist` | team の code quality 基準を適用する |

*skills は、Copilot にできることを広げる専門的な attachment です*

---

# Skills の仕組み

<img src="assets/how-skills-work.png" alt="Copilot skills を表す、光る RPG 風 skill icon が星空の背景に光の軌跡でつながっている図" width="800"/>

skills とは何か、なぜ重要なのか、そして agents や MCP とどう違うのかを学びましょう。

---

## *Skills は初めてですか？* ここから始めましょう

1. **すでに使える skills を確認する**
   ```bash
   copilot
   > /skills list
   ```
   これで Copilot が見つけられるすべての skills が表示されます。CLI 自体に含まれている **built-in skills** に加え、project folder や personal folder にある skills も含まれます。

   > 💡 **Built-in skills**: Copilot CLI には、最初から使える skills が同梱されています。たとえば `customizing-copilot-cloud-agents-environment` skill は、Copilot cloud agent の environment を custom するための guide を提供します。これらを使うために自分で作成したり install したりする必要はありません。`/skills list` を実行して、何が使えるか確認してください。

2. **実際の skill file を見る**: 用意済みの [code-checklist SKILL.md](../.github/skills/code-checklist/SKILL.md) を確認してください。YAML frontmatter と markdown instructions だけのシンプルな構成です。

3. **中核となる考え方を理解する**: skills は task 固有の instructions で、prompt が skill の description と一致すると Copilot が *自動的に* 読み込みます。手動で有効化する必要はなく、自然に依頼するだけで動きます。

## Skills を理解する

Agent Skills は、instructions、scripts、resources をまとめた folder で、task に **関連するとき自動で読み込まれます**。Copilot は prompt を読み、skill が一致するかを確認し、関係する instructions を自動で適用します。

```bash
copilot

> books.py を quality checklist に照らして確認して
# Copilot はこれが "code-checklist" skill に一致すると判断し
# Python quality checklist を自動で適用する

> BookCollection class の tests を生成して
# Copilot は "pytest-gen" skill を読み込み
# 好みの test structure を適用する

> この file の code quality 上の問題は何？
# Copilot は "code-checklist" skill を読み込み
# team の standards に照らして確認する
```

> 💡 **Key Insight**: skills は、prompt が skill の description に一致すると **自動 trigger** されます。自然に依頼するだけで、Copilot が裏側で関連する skills を適用します。後で学ぶように、skills を直接呼び出すこともできます。

> 🧰 **すぐ使える template**: そのまま copy-paste して試せる簡単な skills は [.github/skills](../.github/skills/) folder を見てください。

### Slash Command で直接呼び出す

skills の基本は auto-trigger ですが、名前を slash command として使って **直接呼び出す** こともできます。

```bash
> /generate-tests user authentication module の tests を作成して

> /code-checklist books.py の code quality issues を確認して

> /security-audit API endpoints の vulnerability を確認して
```

これにより、特定の skill を確実に使いたいときに明示的に制御できます。

#### 1 つの message で複数の skills を組み合わせる

**1 つの message の中で複数の skills を呼び出す** こともできます。skill の slash command は prompt の先頭だけでなく、文の途中や末尾にも書けます。異なる 2 つの確認をまとめて行いたいときに便利です。

```bash
> Check @samples/book-app-project/book_app.py with /code-checklist and also run /generate-tests for it

> Review the auth module /security-audit then /code-checklist the result
```

Copilot は、指定された各 skill を同じ response の中で適用するので、message を分けて何度も送る必要がありません。

> 💡 **Tip**: skill の slash command は、文の中で自然に置ける場所に書いて構いません。先頭、中間、末尾のどこでも使えます。

> 📝 **Skills と Agents の呼び出しの違い**: skill の呼び出しと agent の呼び出しは混同しないでください。
> - **Skills**: `/skill-name <prompt>` 例: `/code-checklist Check this file`
> - **Agents**: `/agent`（一覧から選択）または `copilot --agent <name>`（command line）
>
> もし同じ名前の skill と agent（例: `code-reviewer`）が両方ある場合、`/code-reviewer` と入力すると呼ばれるのは **skill** であり、agent ではありません。

### Skill が使われたかどうかを知るには？

Copilot に直接たずねられます。

```bash
> What skills did you use for that response?

> What skills do you have available for security reviews?
```

### Skills vs Agents vs MCP

skills は、GitHub Copilot の拡張モデルの一部にすぎません。agents や MCP server とどう違うのかを見てみましょう。

> *MCP についてはまだ気にしなくて大丈夫です。[Chapter 06](../06-mcp-servers/) で詳しく扱います。ここでは、skills が全体像のどこに位置するのかを見せるためにだけ登場させています。*

<img src="assets/skills-agents-mcp-comparison.png" alt="Agents、Skills、MCP Servers の違いと、それらが workflow の中でどう組み合わさるかを示す比較 diagram" width="800"/>

| Feature | できること | 使う場面 |
|---------|--------------|-------------|
| **Agents** | AI の考え方を変える | 多くの task をまたいで専門性が必要なとき |
| **Skills** | task 固有の instructions を与える | 手順が明確で繰り返し発生する task |
| **MCP** | 外部 service と接続する | API から live data を取得したいとき |

幅広い専門性には agents、個別 task の instructions には skills、外部 data には MCP を使います。1 つの agent が conversation 中に 1 つ以上の skill を使うこともあります。たとえば code の確認を agent に頼むと、`security-audit` skill と `code-checklist` skill の両方が自動適用されることがあります。

> 📚 **Learn More**: skill format や best practices の完全な reference は、公式の [About Agent Skills](https://docs.github.com/copilot/concepts/agents/about-agent-skills) を参照してください。

---

## 手動 prompt から自動化された専門知識へ

skills の作り方に入る前に、まず *なぜ* 学ぶ価値があるのかを見ておきましょう。一貫性の向上が見えると、「どう作るか」も理解しやすくなります。

### Skills がない場合: review が安定しない

code review のたびに、何かを見落としてしまうかもしれません。

```bash
copilot

> この code の問題を review して
# generic な review なので、team 固有の観点を見逃すかもしれない
```

あるいは毎回、長い prompt を自分で書くことになります。

```bash
> bare except clauses、missing type hints、
> mutable default arguments、file I/O での missing context managers、
> 50 lines を超える functions、production code の print statements...
> を確認しながらこの code を review して
```

時間: **入力に 30+ 秒**。一貫性: **記憶頼みでばらつく**。

### Skills がある場合: best practices が自動適用される

`code-checklist` skill が install されていれば、自然にこう頼むだけです。

```bash
copilot

> book collection の code に quality issues がないか確認して
```

**裏側で起きていること**:
1. Copilot が prompt 内の "code quality" や "issues" を見る
2. skill の description を確認し、`code-checklist` skill が一致すると判断する
3. team の quality checklist を自動で読み込む
4. 自分で列挙しなくても、すべての確認項目を適用する

<img src="assets/skill-auto-discovery-flow.png" alt="Skills の auto-trigger の仕組み - Copilot が prompt を適切な skill に自動で対応付ける 4-step flow" width="800"/>

*自然に依頼するだけで大丈夫です。Copilot が prompt に合う skill を見つけて自動適用します。*

**出力例**:
```
## Code Checklist: books.py

### Code Quality
- [PASS] All functions have type hints
- [PASS] No bare except clauses
- [PASS] No mutable default arguments
- [PASS] Context managers used for file I/O
- [PASS] Functions are under 50 lines
- [PASS] Variable and function names follow PEP 8

### Input Validation
- [FAIL] User input is not validated - add_book() accepts any year value
- [FAIL] Edge cases not fully handled - empty strings accepted for title/author
- [PASS] Error messages are clear and helpful

### Testing
- [FAIL] No corresponding pytest tests found

### Summary
3 items need attention before merge
```

**違い**: team の standards が、毎回自動で、打ち込まなくても適用されます。

---

<details>
<summary>🎬 実際の動きを見る</summary>

![Skill Trigger Demo](assets/skill-trigger-demo.gif)

*demo の出力は環境によって変わります。使用する model、tools、response はここに示したものと異なる場合があります。*

</details>

---

## 大規模でも一貫性を保つ: Team PR Review Skill

team に 10 項目の PR checklist があると想像してください。skill がなければ、各 developer がその 10 項目を覚えておく必要があり、毎回だれかが 1 つくらい見落とします。`pr-review` skill があれば、team 全体で一貫した review を行えます。

```bash
copilot

> Can you review this PR?
```

Copilot は team の `pr-review` skill を自動で読み込み、10 項目すべてを確認します。

```
PR Review: feature/user-auth

## Security ✅
- No hardcoded secrets
- Input validation present
- No bare except clauses

## Code Quality ⚠️
- [WARN] print statement on line 45 - remove before merge
- [WARN] TODO on line 78 missing issue reference
- [WARN] Missing type hints on public functions

## Testing ✅
- New tests added
- Edge cases covered

## Documentation ❌
- [FAIL] Breaking change not documented in CHANGELOG
- [FAIL] API changes need OpenAPI spec update
```

**この仕組みの強み**: team の誰もが同じ standards を自動で適用できます。新しく参加した人も checklist を暗記する必要はなく、skill がそれを担ってくれます。

---

# Custom Skills を作る

<img src="assets/creating-managing-skills.png" alt="skill の作成と管理を表す、光る LEGO のような block の壁を一緒に組み立てる human と robotic hand" width="800"/>

SKILL.md files から、自分だけの skills を作ってみましょう。

---

## Skill の保存場所

skills は `.github/skills/`（project 固有）または `~/.copilot/skills/`（user level）に保存します。

### Copilot が Skill を見つける仕組み

Copilot は次の場所を自動で scan して skills を見つけます。

| 場所 | 適用範囲 |
|----------|-------|
| `.github/skills/` | project 固有（git 経由で team と共有） |
| `~/.copilot/skills/` | user 固有（個人用 skills） |

### Skill の構造

各 skill は専用の folder に置かれ、その中に `SKILL.md` file があります。必要に応じて scripts、examples、その他の resources を含めることもできます。

```
.github/skills/
└── my-skill/
    ├── SKILL.md           # Required: Skill 定義と instructions
    ├── examples/          # Optional: Copilot が参照できる example files
    │   └── sample.py
    └── scripts/           # Optional: skill が利用できる scripts
        └── validate.sh
```

> 💡 **Tip**: directory 名は、SKILL.md frontmatter 内の `name` と一致させるのが理想です（小文字 + hyphen）。

### SKILL.md Format

skills は、YAML frontmatter を持つシンプルな markdown format で定義します。

```markdown
---
name: code-checklist
description: security、performance、maintainability を確認する包括的な code quality checklist
license: MIT
---

# Code Checklist

When checking code, look for:

## Security
- SQL injection vulnerabilities
- XSS vulnerabilities
- Authentication/authorization issues
- Sensitive data exposure

## Performance
- N+1 query problems (running one query per item instead of one query for all items)
- Unnecessary loops or computations
- Memory leaks
- Blocking operations

## Maintainability
- Function length (flag functions > 50 lines)
- Code duplication
- Missing error handling
- Unclear naming

## Output Format
Provide issues as a numbered list with severity:
- [CRITICAL] - Must fix before merge
- [HIGH] - Should fix before merge
- [MEDIUM] - Should address soon
- [LOW] - Nice to have
```

**YAML Properties:**

| Property | 必須 | 説明 |
|----------|----------|-------------|
| `name` | **Yes** | 一意な identifier（小文字、space の代わりに hyphen） |
| `description` | **Yes** | skill が何をするか、そして Copilot がいつ使うべきか |
| `license` | No | この skill に適用される license |

> 📖 **公式ドキュメント**: [About Agent Skills](https://docs.github.com/copilot/concepts/agents/about-agent-skills)

### 最初の Skill を作る

OWASP Top 10 vulnerabilities を確認する security audit skill を作ってみましょう。

```bash
# skill directory を作成
mkdir -p .github/skills/security-audit

# SKILL.md file を作成
cat > .github/skills/security-audit/SKILL.md << 'EOF'
---
name: security-audit
description: OWASP (Open Web Application Security Project) Top 10 vulnerabilities を確認する security-focused code review
---

# Security Audit

Perform a security audit checking for:

## Injection Vulnerabilities
- SQL injection (string concatenation in queries)
- Command injection (unsanitized shell commands)
- LDAP injection
- XPath injection

## Authentication Issues
- Hardcoded credentials
- Weak password requirements
- Missing rate limiting
- Session management flaws

## Sensitive Data
- Plaintext passwords
- API keys in code
- Logging sensitive information
- Missing encryption

## Access Control
- Missing authorization checks
- Insecure direct object references
- Path traversal vulnerabilities

## Output
For each issue found, provide:
1. File and line number
2. Vulnerability type
3. Severity (CRITICAL/HIGH/MEDIUM/LOW)
4. Recommended fix
EOF

# skill を test する（skills は prompt に応じて自動で読み込まれる）
copilot

> @samples/book-app-project/ この code に security vulnerabilities がないか確認して
# Copilot は "security vulnerabilities" が skill に一致すると判断し
# OWASP checklist を自動で適用する
```

**想定される出力**（結果は環境によって異なります）:

```
Security Audit: book-app-project

[HIGH] Hardcoded file path (book_app.py, line 12)
  File path is hardcoded rather than configurable
  Fix: Use environment variable or config file

[MEDIUM] No input validation (book_app.py, line 34)
  User input passed directly to function without sanitization
  Fix: Add input validation before processing

✅ No SQL injection found
✅ No hardcoded credentials found
```

---

## 良い Skill Description の書き方

SKILL.md の `description` field はとても重要です。Copilot が skill を読み込むべきかどうかを判断する手がかりになるからです。

```markdown
---
name: security-audit
description: Use for security reviews, vulnerability scanning,
  checking for SQL injection, XSS, authentication issues,
  OWASP Top 10 vulnerabilities, and security best practices
---
```

> 💡 **Tip**: 自分が普段どう質問するかに合う keyword を含めてください。たとえば "security review" と言いがちなら、description にも "security review" を入れておくとよいです。

### Skills と Agents を組み合わせる

skills と agents は一緒に使えます。agent が専門性を与え、skill が具体的な instructions を与えます。

```bash
# code-reviewer agent から始める
copilot --agent code-reviewer

> book app の quality issues を確認して
# code-reviewer agent の専門性と
# code-checklist skill の checklist が組み合わさる
```

---

# Skills を管理・共有する

install 済み skills の確認、community skills の発見、自分の skill の共有方法を学びましょう。

<img src="assets/managing-sharing-skills.png" alt="CLI skills の discover、use、create、share の cycle を示す Managing and Sharing Skills の図" width="800" />

---

## `/skills` Command で Skills を管理する

install した skills の管理には `/skills` command を使います。

| Command | できること |
|---------|--------------|
| `/skills list` | install 済み skills をすべて表示する |
| `/skills info <name>` | 特定の skill の詳細を表示する |
| `/skills add <name>` | skill を有効化する（repository または marketplace から） |
| `/skills remove <name>` | skill を無効化または uninstall する |
| `/skills reload` | SKILL.md files を編集した後に skills を再読み込みする |

> 💡 **覚えておきたい点**: 各 prompt ごとに skills を「有効化」する必要はありません。install されていれば、prompt が description と一致したときに **自動 trigger** されます。これらの commands は、skills を使うためのものではなく、どの skills を利用可能にするかを管理するためのものです。

### 例: 自分の Skills を見る

```bash
copilot

> /skills list

Available skills:
- security-audit: Security-focused code review checking OWASP Top 10
- generate-tests: Generate comprehensive unit tests with edge cases
- code-checklist: Team code quality checklist
...

> /skills info security-audit

Skill: security-audit
Source: Project
Location: .github/skills/security-audit/SKILL.md
Description: Security-focused code review checking OWASP Top 10 vulnerabilities
```

---

<details>
<summary>実際の動きを見る</summary>

![List Skills Demo](assets/list-skills-demo.gif)

*demo の出力は環境によって変わります。使用する model、tools、response はここに示したものと異なる場合があります。*

</details>

---

### `/skills reload` を使うタイミング

skill の SKILL.md file を作成または編集した後は、Copilot を再起動しなくても変更を反映できるように `/skills reload` を実行します。

```bash
# skill file を編集
# その後 Copilot 内で:
> /skills reload
Skills reloaded successfully.
```

> 💡 **知っておくと便利**: conversation history を要約する `/compact` を使った後でも、skills は引き続き有効です。compact のたびに reload し直す必要はありません。

---

## Community Skills を見つけて使う

### Plugins を使って Skills を install する

> 💡 **plugins とは？** plugins は、skills、agents、MCP server configurations をまとめて配布できる install 可能 package です。Copilot CLI のための "app store" 拡張のようなものと考えてください。

`/plugin` command を使うと、こうした package を参照して install できます。

```bash
copilot

> /plugin list
# install 済み plugins を表示

> /plugin marketplace
# 利用可能な plugins を参照

> /plugin install <plugin-name>
# marketplace から plugin を install
```

local の plugin catalog を最新状態に保つには、次を実行します。

```bash
copilot plugin marketplace update
```

plugins は複数の capability をまとめて配布できます。1 つの plugin に、互いに連携する skills、agents、MCP server configurations が含まれることもあります。

### Community Skill Repositories

既製の skills は community repositories からも入手できます。

- **[Awesome Copilot](https://github.com/github/awesome-copilot)** - skills の documentation や examples を含む公式 GitHub Copilot resources

### GitHub CLI で Community Skill を install する

GitHub repository から skill を install する最も簡単な方法は、`gh skill install` command を使うことです（[GitHub CLI v2.90.0+](https://github.blog/changelog/2026-04-16-manage-agent-skills-with-github-cli/) が必要）。

```bash
# awesome-copilot から参照して対話的に skill を選ぶ
gh skill install github/awesome-copilot

# または特定の skill を直接 install する
gh skill install github/awesome-copilot ai-ready

# すべての project で使える個人用として install する（user scope）
gh skill install github/awesome-copilot ai-ready --scope user
```

> ⚠️ **install 前に確認する**: skill を install する前に、必ずその `SKILL.md` を読んでください。skills は Copilot の動きを制御するため、悪意ある skill であれば有害な command を実行させたり、想定外の code 変更を指示したりする可能性があります。

---

# Practice

<img src="../assets/practice.png" alt="monitor に code が表示され、lamp、coffee cup、headphones が並ぶ、hands-on practice 向けの温かみある desk setup" width="800"/>

学んだ内容を使って、自分の skills を作り、test してみましょう。

---

## ▶️ 自分で試してみよう

### さらに Skills を作る

次の 2 つは、異なる pattern を示す追加の skills です。上の「最初の Skill を作る」で紹介した `mkdir` + `cat` の workflow をそのまま使うか、適切な場所に copy-paste してください。ほかの example は [.github/skills](../.github/skills) にあります。

### pytest Test Generation Skill

codebase 全体で一貫した pytest structure を保つための skill です。

```bash
mkdir -p .github/skills/pytest-gen

cat > .github/skills/pytest-gen/SKILL.md << 'EOF'
---
name: pytest-gen
description: fixtures と edge cases を含む包括的な pytest tests を生成する
---

# pytest Test Generation

Generate pytest tests that include:

## Test Structure
- Use pytest conventions (test_ prefix)
- One assertion per test when possible
- Clear test names describing expected behavior
- Use fixtures for setup/teardown

## Coverage
- Happy path scenarios
- Edge cases: None, empty strings, empty lists
- Boundary values
- Error scenarios with pytest.raises()

## Fixtures
- Use @pytest.fixture for reusable test data
- Use tmpdir/tmp_path for file operations
- Mock external dependencies with pytest-mock

## Output
Provide complete, runnable test file with proper imports.
EOF
```

### Team PR Review Skill

team 全体で一貫した PR review standards を適用するための skill です。

```bash
mkdir -p .github/skills/pr-review

cat > .github/skills/pr-review/SKILL.md << 'EOF'
---
name: pr-review
description: Team-standard PR review checklist
---

# PR Review

Review code changes against team standards:

## Security Checklist
- [ ] No hardcoded secrets or API keys
- [ ] Input validation on all user data
- [ ] No bare except clauses
- [ ] No sensitive data in logs

## Code Quality
- [ ] Functions under 50 lines
- [ ] No print statements in production code
- [ ] Type hints on public functions
- [ ] Context managers for file I/O
- [ ] No TODOs without issue references

## Testing
- [ ] New code has tests
- [ ] Edge cases covered
- [ ] No skipped tests without explanation

## Documentation
- [ ] API changes documented
- [ ] Breaking changes noted
- [ ] README updated if needed

## Output Format
Provide results as:
- ✅ PASS: Items that look good
- ⚠️ WARN: Items that could be improved
- ❌ FAIL: Items that must be fixed before merge
EOF
```

### さらに進める

1. **Skill Creation Challenge**: 3 項目だけを見る `quick-review` skill を作ってみましょう。
   - Bare except clauses
   - Missing type hints
   - Unclear variable names

   次のように依頼して test します: `"Do a quick review of books.py"`

2. **Skill Comparison**: 詳細な security review prompt を手書きするのにかかる時間を測ってみてください。その後、`"Check for security issues in this file"` とだけ依頼し、security-audit skill を自動で読み込ませます。skill によってどれだけ時間を節約できたでしょうか。

3. **Team Skill Challenge**: 自分の team の code review checklist を考えてみましょう。skill として表現できそうですか？ 常に確認したい項目を 3 つ書き出してみてください。

**Self-Check**: `description` field がなぜ重要か説明できれば、skills を理解できています（Copilot が skill を読み込むかどうかを判断する材料だからです）。

---

## 📝 Assignment

### メイン課題: Book Summary Skill を作る

上の examples では `pytest-gen` と `pr-review` skills を作りました。次はまったく別の種類の skill を作ってみましょう。data から整形済み output を生成する skill です。

1. 現在の skills を一覧する: Copilot を起動して `/skills list` を実行します。project skills は `ls .github/skills/`、personal skills は `ls ~/.copilot/skills/` でも確認できます。
2. `.github/skills/book-summary/SKILL.md` に `book-summary` skill を作成し、book collection の整形済み markdown summary を生成できるようにする
3. skill に含める内容:
   - 明確な name と description（description は matching にとても重要）
   - 具体的な formatting rules（例: title、author、year、read status を含む markdown table）
   - output conventions（例: read status に ✅/❌ を使う、year で sort する）
4. skill を test する: `@samples/book-app-project/data.json Summarize the books in this collection`
5. `/skills list` を確認し、skill が auto-trigger される前提を確認する
6. `/book-summary Summarize the books in this collection` で直接呼び出してみる

**成功条件**: book collection について依頼したとき、Copilot が自動適用できる `book-summary` skill が動作していること。

<details>
<summary>💡 ヒント（クリックで展開）</summary>

**Starter template**: `.github/skills/book-summary/SKILL.md` を作成します。

```markdown
---
name: book-summary
description: Generate a formatted markdown summary of a book collection
---

# Book Summary Generator

Generate a summary of the book collection following these rules:

1. Output a markdown table with columns: Title, Author, Year, Status
2. Use ✅ for read books and ❌ for unread books
3. Sort by year (oldest first)
4. Include a total count at the bottom
5. Flag any data issues (missing authors, invalid years)

Example:
| Title | Author | Year | Status |
|-------|--------|------|--------|
| 1984 | George Orwell | 1949 | ✅ |
| Dune | Frank Herbert | 1965 | ❌ |

**Total: 2 books (1 read, 1 unread)**
```

**Test する**
```bash
copilot
> @samples/book-app-project/data.json Summarize the books in this collection
# description の match により skill が auto-trigger されるはず
```

**もし trigger されない場合:** `/skills reload` を実行してから、もう一度試してください。

</details>

### Bonus Challenge: Commit Message Skill

1. 一貫した format の conventional commit messages を生成する `commit-message` skill を作る
2. 変更を stage したうえで、`"Generate a commit message for my staged changes"` と依頼して test する
3. skill を documentation にまとめ、GitHub で `copilot-skill` topic を付けて共有する

---

<details>
<summary>🔧 <strong>よくあるミスと troubleshooting</strong>（クリックで展開）</summary>

### よくあるミス

| Mistake | 起きること | 対処法 |
|---------|--------------|-----|
| `SKILL.md` 以外の名前を file に付ける | skill が認識されない | file 名は必ず正確に `SKILL.md` にする |
| `description` field が曖昧 | skill が自動で読み込まれない | description は主要な discovery 手段。具体的な trigger word を使う |
| frontmatter に `name` または `description` がない | skill の読み込みに失敗する | YAML frontmatter に両方の field を追加する |
| folder の位置が違う | skill が見つからない | `.github/skills/skill-name/`（project）または `~/.copilot/skills/skill-name/`（personal）を使う |

### Troubleshooting

**skill が使われない** - 期待どおり Copilot が skill を使わないときは、次を確認してください。

1. **description を確認する**: 自分の頼み方と一致していますか？
   ```markdown
   # Bad: 曖昧すぎる
   description: Reviews code

   # Good: trigger word を含んでいる
   description: Use for code reviews, checking code quality,
     finding bugs, security issues, and best practice violations
   ```

2. **file の配置場所を確認する**:
   ```bash
   # Project skills
   ls .github/skills/

   # User skills
   ls ~/.copilot/skills/
   ```

3. **SKILL.md format を確認する**: frontmatter は必須です。
   ```markdown
   ---
   name: skill-name
   description: What the skill does and when to use it
   ---

   # Instructions here
   ```

**skill が表示されない** - folder structure が正しいか確認してください。
```
.github/skills/
└── my-skill/           # Folder name
    └── SKILL.md        # 必ず正確に SKILL.md（case-sensitive）
```

skill を作成または編集した後は、変更を反映するために `/skills reload` を実行してください。

**skill が読み込まれるか test する** - Copilot に直接聞くこともできます。
```bash
> What skills do you have available for checking code quality?
# Copilot は見つけた relevant skills を説明する
```

**自分の skill が本当に動いているか、どう確認する？**

1. **output format を確認する**: skill に `[CRITICAL]` tag などの output format を指定しているなら、response にそれが現れているか確認する
2. **直接たずねる**: response を受け取った後で `"Did you use any skills for that?"` と聞く
3. **あり / なしで比較する**: 同じ prompt を `--no-custom-instructions` 付きでも試して差分を見る
   ```bash
   # skills あり
   copilot --allow-all -p "Review @file.py for security issues"

   # skills なし（baseline 比較）
   copilot --allow-all -p "Review @file.py for security issues" --no-custom-instructions
   ```
4. **特定の確認項目が出ているかを見る**: たとえば "functions over 50 lines" のような具体的な確認項目を skill に含めたなら、それが output に現れているか確認する

</details>

---

# Summary

## 🔑 Key Takeaways

1. **skills は自動**: prompt が skill の description に一致すると Copilot が読み込む
2. **直接呼び出しも可能**: `/skill-name` という slash command で skills を直接呼び出せる
3. **SKILL.md format**: YAML frontmatter（name、description、optional な license）+ markdown instructions
4. **場所が重要**: `.github/skills/` は project / team 共有用、`~/.copilot/skills/` は personal 用
5. **description が鍵**: 自分が自然に質問する表現に合う description を書く

> 📋 **Quick Reference**: command と shortcut の完全な一覧は [GitHub Copilot CLI command reference](https://docs.github.com/en/copilot/reference/cli-command-reference) を参照してください。

---

## ➡️ What's Next

skills は、自動読み込みされる instructions によって Copilot にできることを広げます。では、外部 service と接続したい場合はどうするのでしょうか。そこで登場するのが MCP です。

**[Chapter 06: MCP Servers](../06-mcp-servers/README.md)** では、次のことを学びます。

- MCP (Model Context Protocol) とは何か
- GitHub、filesystem、documentation services への接続
- MCP servers の設定方法
- 複数 server を使った workflow

---

**[← Chapter 04 に戻る](../04-agents-custom-instructions/README.md)** | **[Chapter 06 に進む →](../06-mcp-servers/README.md)**
