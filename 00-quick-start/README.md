<!--
---
id: CopilotCLI-00
title: !translate クイックスタート
description: !translate GitHub Copilot CLI をインストールし、GitHub account でサインインして、正しく動作することを確認しましょう。
audience: Developers / Students / Terminal users
slug: quick-start
weight: 1
---
-->

![Chapter 00: Quick Start](assets/chapter-header.png)

ようこそ。この章では、GitHub Copilot CLI（Command Line Interface）をインストールし、GitHub account でサインインし、正しく動作することを確認します。ここは短いセットアップ用の章です。準備ができたら、本格的なデモは Chapter 01 から始まります。

## 🎯 学習目標

この章を終えるころには、次の状態になっています。

- GitHub Copilot CLI をインストールできている
- GitHub account でサインインできている
- 簡単なテストで動作確認ができている

> ⏱️ **想定時間**: 約 10 分（読む時間 5 分 + ハンズオン 5 分）

---

## ✅ 前提条件

- Copilot access のある **GitHub Account**。[subscription options](https://github.com/features/copilot/plans) を確認してください。Students / Teachers は [GitHub Education](https://education.github.com/pack) から無料で Copilot Pro を利用できます。
- **ターミナルの基本操作**: `cd` や `ls` のような command を無理なく使えること

### "Copilot Access" とは何か

GitHub Copilot CLI を使うには、有効な Copilot subscription が必要です。利用状況は [github.com/settings/copilot](https://github.com/settings/copilot) で確認できます。次のいずれかが表示されるはずです。

- **Copilot Individual** - 個人向け subscription
- **Copilot Business** - organization 経由で利用
- **Copilot Enterprise** - enterprise 経由で利用
- **GitHub Education** - 認証済みの学生 / 教員向け無料利用

もし "You don't have access to GitHub Copilot" と表示される場合は、無料枠を使うか、plan に加入するか、access を提供している organization に参加する必要があります。

---

## Installation

> ⏱️ **目安時間**: Installation は 2〜5 分程度です。Authentication にはさらに 1〜2 分ほどかかります。

### GitHub Codespaces（セットアップ不要）

前提ツールを自分でインストールしたくない場合は、GitHub Codespaces を使えます。GitHub Copilot CLI はすでに利用できる状態で用意されており（サインインは必要です）、Python と pytest も事前にインストールされています。

1. この repository を自分の GitHub account に [Fork](https://github.com/github/copilot-cli-for-beginners/fork) する
2. **Code** > **Codespaces** > **Create codespace on main** を選ぶ
3. container の build が終わるまで数分待つ
4. 準備完了です。terminal は Codespace environment で自動的に開きます

> 💡 **Codespace での確認**: `cd samples/book-app-project && python book_app.py help` を実行し、Python と sample app が動くことを確認してください。

### Local Installation

course sample と一緒にローカル環境で Copilot CLI を使いたい場合は、次の手順に従ってください。

1. course sample を手元に置くため、repo を clone します。

    ```bash
    git clone https://github.com/github/copilot-cli-for-beginners
    cd copilot-cli-for-beginners
    ```

2. 次のいずれかの方法で Copilot CLI を install します。

    > 💡 **どれを選べばよいかわからない場合**: Node.js が入っているなら `npm` が手軽です。そうでなければ、自分の system に合う方法を選んでください。

    ### All Platforms (npm)

    ```bash
    # Node.js が入っているなら、これが手早い方法です
    npm install -g @github/copilot
    ```

    ### macOS/Linux (Homebrew)

    ```bash
    brew install copilot-cli
    ```

    ### Windows (WinGet)

    ```bash
    winget install GitHub.Copilot
    ```

    ### macOS/Linux (Install Script)

    ```bash
    curl -fsSL https://gh.io/copilot-install | bash
    ```

<details>
<summary>Optional: shell の tab completion を有効にする</summary>

shell の tab completion を有効にすると、**Tab** キーで `copilot` の subcommand、command option、一部の option value を補完できます。必須ではありませんが、CLI に慣れてきたら便利です。

Copilot CLI は現在、Bash、Zsh、Fish の completion script をサポートしています。

```shell
# Bash, current session only
source <(copilot completion bash)

# Bash, persistent on Linux
copilot completion bash | sudo tee /etc/bash_completion.d/copilot

# Zsh
copilot completion zsh > "${fpath[1]}/_copilot"

# Fish
copilot completion fish > ~/.config/fish/completions/copilot.fish
```

persistent completion を追加したあとは、shell を再起動してください。Windows で Copilot CLI を実行するための PowerShell はサポートされていますが、`copilot completion` が現在対応しているのは Bash、Zsh、Fish のみです。

</details>

---

## Authentication

`copilot-cli-for-beginners` repository の root で terminal を開き、CLI を起動して folder への access を許可してください。

```bash
copilot
```

まだ許可していない場合は、repository を含む folder を信頼するかどうか確認されます。1 回だけ信頼することも、今後のすべての session で信頼することもできます。

<img src="assets/copilot-trust.png" alt="Copilot CLI で folder 内の file を信頼する画面" width="800"/>

folder を信頼したら、GitHub account でサインインできます。

```
> /login
```

**次に起こること:**

1. Copilot CLI に one-time code（例: `ABCD-1234`）が表示される
2. browser で GitHub の device authorization page が開く。まだサインインしていなければ GitHub にサインインする
3. 表示された code を入力する
4. "Authorize" を選び、GitHub Copilot CLI への access を許可する
5. terminal に戻ると、サインイン完了です

<img src="assets/auth-device-flow.png" alt="Device Authorization Flow - terminal での login から signed-in 確認までの 5 step を示した図" width="800"/>

*device authorization flow では、terminal で code が生成され、それを browser で確認することで Copilot CLI が認証されます。*

**Tip**: サインイン状態は session をまたいで保持されます。token の有効期限が切れるか、明示的に sign out しない限り、これを毎回行う必要はありません。

---

## 動作確認

### Step 1: Copilot CLI を試す

サインインできたので、次は Copilot CLI が正しく動くことを確認しましょう。まだ起動していない場合は、terminal で CLI を開始してください。

```bash
> Say hello and tell me what you can help with
```

応答を受け取ったら、CLI を終了できます。

```bash
> /exit
```

---

<details>
<summary>🎬 動作イメージを見る</summary>

![Hello Demo](assets/hello-demo.gif)

*デモ出力は毎回異なります。使用する model、tools、応答内容はここに表示されているものとは異なる場合があります。*

</details>

---

**想定される出力**: Copilot CLI が何を支援できるかを、親しみやすく紹介する応答が返ってきます。

### Step 2: Sample Book App を実行する

この course では、CLI を使って確認・改善していく sample app が用意されています（コードは `/samples/book-app-project` にあります）。作業を始める前に、*Python book collection terminal app* が動くことを確認してください。system に応じて `python` または `python3` を使ってください。

> **Note:** この course 全体で使う主要な例は Python（`samples/book-app-project`）です。そのため、ローカル環境を選んだ場合は [Python 3.10+](https://www.python.org/downloads/) が必要です（Codespace にはすでに入っています）。JavaScript（`samples/book-app-project-js`）と C#（`samples/book-app-project-cs`）の version も用意されています。どの sample にも、その言語で app を動かすための手順を説明した README があります。

```bash
cd samples/book-app-project
python book_app.py list
```

**想定される出力**: "The Hobbit"、"1984"、"Dune" を含む 5 冊の本の一覧が表示されます。

### Step 3: Book App に対して Copilot CLI を使ってみる

先に repository root に戻ってください（Step 2 を実行した場合）。

```bash
cd ../..   # 必要なら repository root に戻る
copilot 
> What does @samples/book-app-project/book_app.py do?
```

**想定される出力**: book app の主な function や command を要約した説明が返ってきます。

error が出た場合は、下の [troubleshooting section](#troubleshooting) を確認してください。

終わったら Copilot CLI を終了できます。

```bash
> /exit
```

---

## ✅ 準備完了

Installation はこれで完了です。本格的に面白くなるのは Chapter 01 からで、そこで次のことを行います。

- AI が book app をレビューし、コード品質上の問題をすぐに見つける様子を見る
- Copilot CLI の 3 つの使い方を学ぶ
- 平易な英語から動くコードを生成する

**[Chapter 01: First Steps に進む →](../01-setup-and-first-steps/README.md)**

---

## troubleshooting

### "copilot: command not found"

CLI が install されていません。別の installation method を試してください。

```bash
# brew がうまくいかなかった場合は npm を試す:
npm install -g @github/copilot

# または install script:
curl -fsSL https://gh.io/copilot-install | bash
```

### "You don't have access to GitHub Copilot"

1. [github.com/settings/copilot](https://github.com/settings/copilot) で Copilot subscription が有効か確認する
2. 仕事用 account を使っている場合は、organization が CLI access を許可しているか確認する

### "Authentication failed"

もう一度 authenticate してください。

```bash
copilot
> /login
```

### Browser doesn't open automatically

[github.com/login/device](https://github.com/login/device) に手動でアクセスし、terminal に表示された code を入力してください。

### Token expired

`/login` をもう一度実行するだけで大丈夫です。

```bash
copilot
> /login
```

### まだ解決しない場合

- [GitHub Copilot CLI documentation](https://docs.github.com/copilot/concepts/agents/about-copilot-cli) を確認する
- [GitHub Issues](https://github.com/github/copilot-cli/issues) を検索する

---

## 🔑 この章の要点

1. **GitHub Codespace は素早く始める方法** - Python、pytest、GitHub Copilot CLI が事前に install されているので、すぐにデモへ進めます
2. **複数の installation method がある** - Homebrew、WinGet、npm、install script から自分の system に合うものを選べます
3. **Authentication は基本 1 回だけ** - token の期限が切れるまで login 状態は保持されます
4. **book app は今後ずっと使う** - course 全体を通して `samples/book-app-project` を利用します

> 📚 **Official Documentation**: installation option と requirement については [Install Copilot CLI](https://docs.github.com/copilot/how-tos/copilot-cli/cli-getting-started) を参照してください。

> 📋 **Quick Reference**: command と shortcut の一覧は [GitHub Copilot CLI command reference](https://docs.github.com/en/copilot/reference/cli-command-reference) を参照してください。

---

**[Chapter 01: First Steps に進む →](../01-setup-and-first-steps/README.md)**
